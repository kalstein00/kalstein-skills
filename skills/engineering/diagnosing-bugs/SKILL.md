---
name: diagnosing-bugs
description: Investigate a specific failure, intermittent bug or performance regression. Use for diagnosis, debugging or repair of a reported symptom. General explanations and proactive audits are outside this workflow.
---

# Diagnosing Bugs

Establish the requested outcome first. A general explanation can be answered directly. For a concrete symptom, investigate only as far as the evidence and requested outcome require. Diagnosis alone, including `diagnose`, authorizes no production fix. When called by another workflow, return observations to that owner without starting a nested repair cycle.

## Locate the failure

Record expected and observed behavior, input, environment and version. Reuse relevant triage results, traces, tests and agreed acceptance criteria. Read project instructions, the relevant domain vocabulary and ADRs. Inspect source, callers and recent changes early to locate a useful observation. Treat a plausible source explanation as a hypothesis until runtime evidence distinguishes it.

Keep credentials in the environment. Redact secrets, tokens, personal data and headers before sharing any command, output or artifact. Capture only necessary data. Use isolated, bounded probes. Avoid side effects on shared systems and obtain explicit authority before any production instrumentation.

## Choose a distinguishing observation

Prefer a focused test, CLI fixture, local request, browser journey or sanitized replay that exercises the reported path. Assert the exact symptom. Preserve the original scenario. Use [the interactive template](scripts/hitl-loop.template.sh) when an essential action needs a human.

| Situation | Next step |
| --- | --- |
| Clear, reproducible failure | State the suspected cause and what would refute it. Check a contrasting input or inspect the failing boundary. Stop investigating once the observation explains the symptom and rules out material alternatives. |
| Competing causes or contradictory evidence | Rank plausible explanations by evidence, predict where their outcomes diverge, then vary one factor at a time. Shrink inputs only while it improves discrimination and preserves the failure. Compare known versions or bisect when useful. |
| Intermittent failure | Pin seed, time and starting state where possible. Bound attempts by cost and risk. Capture ordering and identity across the suspected boundary. Report failures per attempt under each condition and residual uncertainty. A quiet run cannot establish a repair. |
| Performance regression | Establish a comparable baseline before editing. Hold workload, configuration and warm-up consistent. Measure variation and use profiles, query plans or version comparisons to identify the cause. Repeat the same measurements after repair. |

Combine branches as needed. Escalate a failed prediction to competing explanations. Prefer a debugger or a targeted probe tied to a prediction. Tag each temporary log with a unique prefix such as `[DEBUG-a4f2]`.

If reproduction fails, distinguish a failure observed in a supplied trace from a local reproduction. Report attempts, supported inferences and the smallest missing observation or access. Leave unconfirmed causes tentative. Ask only for evidence you cannot safely obtain yourself.

## Repair only when requested

Apply [the execution contract](../implement/EXECUTION.md) once. For UI or mixed work call the Skill tool with "ui-tdd" in regression mode. For non-UI behavior call it with "tdd". Reuse a qualifying failing test at the accepted public seam. Otherwise establish RED for this symptom before production edits. If no faithful seam or required reproduction is available, identify the gap and leave the repair blocked. If a temporary mutation is needed to check detection, verify the edit against the original and follow the selected route’s focused mutation procedure.

Prove deterministic GREEN and recheck the original scenario. UI regressions retain `ui-tdd` live reproduction, focused target E2E RED/GREEN, final live journey and inspected screenshots. Carry valid observations forward.

## Finish every exit

Remove only your temporary probes and harnesses, verify tagged logs are gone and retain needed redacted evidence. Report observed cause or uncertainty, distinguishing evidence, commands and results, rejected alternatives, cleanup and remaining limits. For authorized repairs include the change and verification status. Carry a confirmed cause into any requested commit or PR description.
