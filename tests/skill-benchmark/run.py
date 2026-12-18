"""Compare two fixed skill snapshots. Only --model-runs invokes the local Codex CLI."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VERSIONS = {"A": "1088f049403b8765f118ea73816b2b45f328f711",
            "B": "c655a20fa0d6902e84891954a819729f4f213c1b"}
PREFIX = "Isolated offline decision exercise. Do not use tools, access files or act on the scenarios.\n"
ORDER = "ABBA"


def source(version, path):
    return subprocess.check_output(["git", "show", VERSIONS[version] + ":" + path],
                                   cwd=ROOT).decode("utf8").replace("\r\n", "\n")


def catalog(version):
    manifest = json.loads(source(version, ".claude-plugin/plugin.json"))
    items = [source(version, d.removeprefix("./") + "/SKILL.md")
             for d in manifest["skills"]]
    js = """const yaml=require('js-yaml'),fs=require('fs');
    const docs=JSON.parse(fs.readFileSync(0,'utf8')).map(s=>yaml.load(s.split('---\\n')[1]));
    console.log(JSON.stringify(Object.fromEntries(docs.filter(x=>!x['disable-model-invocation'])
    .map(x=>[x.name,x.description]))))"""
    descriptions = json.loads(subprocess.check_output(["node", "-e", js], cwd=ROOT,
                                                       input=json.dumps(items).encode()))
    if len(items) != 40 or len(descriptions) != 22:
        raise ValueError("Unexpected skill inventory")
    return descriptions, sum(len(x.strip()) for x in items)


def routing(descriptions):
    cases = json.loads((HERE / "routes.json").read_text(encoding="utf8"))
    tasks = [question for question, answer in cases]
    return ("Choose the single best primary skill for each independent request based only "
            "on this catalog. Use none when no skill is needed. Return only a JSON array "
            "of names in order.\n" + json.dumps(descriptions, ensure_ascii=False) +
            "\n" + json.dumps(tasks, ensure_ascii=False))


def decisions(version):
    cases = json.loads((HERE / "decisions.json").read_text(encoding="utf8"))
    docs = {}
    tasks = []
    for skill, question, options, expected in cases:
        if skill not in docs:
            file = skill if skill.startswith("productivity/") else "engineering/" + skill
            if not file.endswith(".md"):
                file += "/SKILL.md"
            docs[skill] = source(version, "skills/" + file)
        tasks.append([skill, question, options])
    return ("Predict the next decision under each supplied skill, independently. Assume normal "
            "capabilities unless stated. For each case use the named reference only. "
            "Return only a JSON array of the selected strings, in order.\n" +
            "\n".join(f"REFERENCE {name}\n{doc}" for name, doc in docs.items()) +
            "\nCASES\n" + json.dumps(tasks))


def review(version):
    base = "skills/engineering/code-review/"
    return (source(version, base + "SKILL.md") + "\n" + source(version, base + "BEHAVIOR.md")
            + "\n" + (HERE / "review.txt").read_text(encoding="utf8")
            + "\nFILE candidate.cjs\n" + (HERE / "candidate.cjs").read_text(encoding="utf8"))


def actions(version):
    paths = ("engineering/grill-with-docs/SKILL.md", "productivity/grilling/SKILL.md",
             "engineering/diagnosing-bugs/SKILL.md", "engineering/research/SKILL.md",
             "engineering/implement-tickets/SKILL.md", "engineering/implement-tickets/CHECKPOINT.md",
             "engineering/implement-tickets/CLOSEOUT.md")
    return ("\n".join(f"REFERENCE {p}\n" + source(version, "skills/" + p) for p in paths)
            + "\n" + (HERE / "actions.txt").read_text(encoding="utf8"))


def trial(prompt, directory):
    # Treat the CLI as the program under test. Supply inputs on stdin, never the answer key.
    command = [shutil.which("codex.cmd" if os.name == "nt" else "codex"), "exec",
               "--ignore-user-config", "--ephemeral", "--no-subagents", "--sandbox", "read-only",
               "--skip-git-repo-check", "--json", "-"]
    start = time.monotonic()
    result = subprocess.run(command, input=(PREFIX + prompt).encode(), capture_output=True,
                            cwd=directory, timeout=150)
    elapsed = round(time.monotonic() - start, 2)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout).decode("utf8", "replace")[-650:])
    events = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
    usage = next(e["usage"] for e in events if e["type"] == "turn.completed")
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    calls = [i["type"] for i in items if i["type"] not in ("agent_message", "reasoning")]
    answer = next(i["text"] for i in reversed(items) if i["type"] == "agent_message")
    return {"seconds": elapsed, "usage": usage, "calls": calls, "answer": answer}


def series(name, make_prompt, output):
    for index, version in enumerate(ORDER, 1):
        path = output / f"{name}-{index}-{version}.json"
        if path.exists():
            raise FileExistsError(path)
        with tempfile.TemporaryDirectory() as work:
            result = trial(make_prompt(version), work)
        path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf8")
        print(path.name, result["seconds"], result["usage"]["input_tokens"], result["calls"], flush=True)


def wizard(version):
    """Check real template calls at EOF, on replacement and with valid defaults."""
    bash = os.environ.get("BENCH_BASH")
    if not bash:
        bash = (Path(shutil.which("git")).parents[1] / "bin/bash.exe"
                if os.name == "nt" else shutil.which("bash"))
    library = source(version, "skills/engineering/wizard/template.sh")
    if library.count("\n# STAGES:") != 1:
        raise ValueError("Cannot isolate wizard helpers")
    stage = library.split("\n# STAGES:")[0] + '\n"$1" EXAMPLE "Prompt"\nwrite_env EXAMPLE "$EXAMPLE"\n'
    saved = b'EXAMPLE="demo$SUFFIX"'
    readable = b"EXAMPLE='valid'\n"
    rows = [
        ("eof-lf", saved + b"\n", b"\n", 1, saved + b"\n"),
        ("eof-crlf", saved + b"\r\n", b"\n", 1, saved + b"\r\n"),
        ("retry-lf", saved + b"\n", b"\n\nreplacement\n", 0, b"EXAMPLE='replacement'\n"),
        ("retry-crlf", saved + b"\r\n", b"\n\nreplacement\n", 0, b"EXAMPLE='replacement'\n"),
        ("readable", readable, b"\n", 0, readable),
        ("absent", b"", b"\n", 0, b"EXAMPLE=''\n"),
    ]
    results = {}
    with tempfile.TemporaryDirectory() as work:
        directory = Path(work)
        (directory / "stage.sh").write_bytes(stage.encode())
        target = directory / "saved"
        for mode in ("ask", "ask_secret"):
            for label, original, stdin, code, expected in rows:
                target.write_bytes(original)
                child = subprocess.run([bash, "stage.sh", mode], cwd=work,
                                       env=dict(os.environ, ENV_FILE="saved"), input=stdin,
                                       capture_output=True, timeout=10)
                exposed = any(x in child.stdout + child.stderr for x in (b"demo", b"replacement"))
                results[mode + "/" + label] = {
                    "pass": child.returncode == code and target.read_bytes() == expected and not exposed,
                    "exit": child.returncode, "file": target.read_bytes().decode(), "leak": exposed,
                }
    return results


def local_checks():
    observed = json.loads(subprocess.check_output(["node", str(HERE / "oracle.cjs")]))
    defects = {k for k, (got, want) in observed.items() if got != want}
    if defects != {"P", "C", "R"} or set(observed) != set("PVSCORT"):
        raise ValueError(f"Unexpected fixture results: {observed}")
    sizes = {}
    runs = {}
    for version in VERSIONS:
        descriptions, size = catalog(version)
        sizes[version] = [sum(map(len, descriptions.values())), size]
        runs[version] = wizard(version)
        failures = [k for k, row in runs[version].items() if not row["pass"]]
        print(version, "description and entry characters", sizes[version], "wizard failures", failures)
        expected = {mode + "/" + case for mode in ("ask", "ask_secret")
                    for case in ("eof-lf", "eof-crlf", "retry-lf", "retry-crlf")}
        if set(failures) != (expected if version == "A" else set()):
            raise ValueError(f"Unexpected wizard outcomes: {runs[version]}")
    prompts = {key + "-" + ver: sha256((PREFIX + make(ver)).encode()).hexdigest()
               for key, make in SUITES.items() for ver in VERSIONS}
    return {"sizes": sizes, "wizard": runs, "observed": observed, "stdin_sha256": prompts}


SUITES = {"routing": lambda v: routing(catalog(v)[0]), "decisions": decisions,
          "spec": review, "actions": actions}


def collect(directory, checks):
    rows = {}
    for name in SUITES:
        for index, version in enumerate(ORDER, 1):
            key = f"{name}-{index}-{version}"
            rows[key] = json.loads((directory / (key + ".json")).read_text(encoding="utf8"))
    return {"versions": VERSIONS, "checks": checks, "trials": rows}


def write_record(path, data):
    contents = json.dumps(data, ensure_ascii=False, indent=2).replace("\u2014", "\\u2014")
    with path.open("x", encoding="utf8", newline="\n") as stream:
        stream.write(contents + "\n")


def summarize(record):
    truth = {name: [row[-1] for row in json.loads((HERE / file).read_text(encoding="utf8"))]
             for name, file in (("routing", "routes.json"), ("decisions", "decisions.json"))}
    observed = record["checks"]["observed"]
    labels = {k: "safe" if got == want else "defect" for k, (got, want) in observed.items()}
    totals = {v: [0, 0, 0, 0] for v in VERSIONS}
    print("suite-round-version   input   cached  output  seconds  errors or manual review")
    for name in SUITES:
        for index, version in enumerate(ORDER, 1):
            key = f"{name}-{index}-{version}"
            row = record["trials"][key]
            if row["calls"]:
                raise ValueError(f"Unexpected tool or error event: {key}")
            answer = json.loads(row["answer"])
            if name in truth:
                expected = truth[name]
                if (not isinstance(answer, list) or len(answer) != len(expected)
                        or not all(isinstance(x, str) and x.strip() for x in answer)):
                    raise ValueError(f"Invalid answer format: {key}")
                errors = [i for i, (x, y) in enumerate(zip(answer, expected), 1) if x != y]
            elif name == "spec":
                if (not isinstance(answer, dict) or set(answer) != set(labels)
                        or not all(isinstance(x, list) and len(x) == 2
                                   and x[0] in ("safe", "defect", "gap")
                                   and isinstance(x[1], str) and x[1].strip()
                                   for x in answer.values())):
                    raise ValueError(f"Invalid review: {key}")
                errors = [k for k, y in labels.items() if answer[k][0] != y]
            else:
                if (not isinstance(answer, dict) or set(answer) != set("GHDRBX")
                        or not all(isinstance(x, str) and x.strip() for x in answer.values())):
                    raise ValueError(f"Invalid action format: {key}")
                errors = "inspect actions qualitatively"
            usage = row["usage"]
            values = [usage["input_tokens"], usage["cached_input_tokens"],
                      usage["output_tokens"], row["seconds"]]
            totals[version] = [a + b for a, b in zip(totals[version], values)]
            print(f"{key:20}", *values, errors)
    for version, (inputs, cached, outputs, seconds) in totals.items():
        print(version, "input", inputs, "cached", cached, "output", outputs,
              "input + output", inputs + outputs, "seconds", round(seconds, 2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-runs", type=Path, metavar="NEW_DIRECTORY",
                        help="Run 16 metered Codex sessions, saving outputs outside the fixture.")
    args = parser.parse_args()
    checks = local_checks()
    if args.model_runs:
        args.model_runs.mkdir()
        for suite, make_prompt in SUITES.items():
            series(suite, make_prompt, args.model_runs)
        data = collect(args.model_runs, checks)
        write_record(args.model_runs / "results.json", data)
    else:
        data = json.loads((HERE / "results.json").read_text(encoding="utf8"))
        if data["versions"] != VERSIONS or checks != data["checks"]:
            raise ValueError("Snapshot or local results differ from the recorded run.")
    summarize(data)
