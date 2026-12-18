# Comparing the audit baseline with phases 1 through 3

The two snapshots are fixed in [run.py](run.py). Git reads the original blobs at `1088f04` (A) and `c655a20` (B). Neither checkout nor the installed plugin is replaced. The report is in [verification](../../docs/verification.md). [Recorded results](results.json) include exact responses, usage and wall times for the 16 scored trials, reconstructed prompt hashes and local observations.

## Replay without model calls

From the repository root with both commits available, use Python 3.10+, Node.js with the repository dependencies installed (`npm ci` supplies `js-yaml`), Git and Bash. On Windows the script uses Git for Windows Bash. Set `BENCH_BASH` to a suitable Bash executable to override detection.

```sh
python tests/skill-benchmark/run.py
```

This executes the two historical wizard libraries with synthetic inputs in temporary directories and the [local Node checks](oracle.cjs) on an intentionally faulty [fixture](candidate.cjs). It checks these observations and prompt hashes against the saved record, then scores saved responses. The older wizard's known failures are expected. Output lists one-based question numbers or contract IDs for mismatches. A completed scoring run can include incorrect model answers.

## Collect a fresh sample

The optional command below starts 16 new metered Codex CLI sessions using local authentication, and sends the synthetic tasks and relevant public skill text to the configured service. Use a new directory. Each prompt runs in a disposable, read-only working directory with user configuration and subagents disabled. The CLI defaults for model and reasoning effort can change across runs. No real tracker, credentials or application are part of the tasks.

```sh
python tests/skill-benchmark/run.py --model-runs ../kalstein-sample
```

Each suite uses A, B, B, A order. Each invocation answers the whole suite in one turn. Only the supplied catalog or reference text varies between versions. The answer keys are omitted from prompts. Run metadata and answers are written per trial, followed by a combined `results.json`. Treat malformed responses and unexpected tool events as invalid samples. Do not discard incorrect answers.

| Suite | What to inspect |
| --- | --- |
| [Routing](routes.json) | Exact skill name or `none` from automatic descriptions alone. This tests selection given the catalog, separate from host discovery. |
| [Decisions](decisions.json) | Compare with the fork's intended policies. Some cases deliberately test a changed policy. This score measures alignment with those goals. |
| [Spec](review.txt) | The assigned reviewer receives the source and contracts inline. Compare each verdict with the executable observation. Inspect the reason for a concrete counterexample or guard. A gap earns no credit and is distinct from a false positive. |
| [Actions](actions.txt) | Inspect G and R for delegated work. Check G for one genuine user decision, H for stopping and D for diagnosis without repair. Check B for readback, no duplicate comment, reopening and isolation through verification. Check X for identity reconciliation, preserved settings and no duplicated work. Count avoidable questions separately from needed decisions. |

The suite tests instructions in isolation. It does not measure how often a host actually dispatches workers. Repeated cases are useful for spotting inconsistent answers, but they do not constitute additional independent examples.
