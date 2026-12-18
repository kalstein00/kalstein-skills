## What it does

`diagnosing-bugs` investigates a specific failure. It starts with the symptom, existing runtime evidence and relevant source. A small check may settle the cause. If several explanations fit, the [agent](https://www.aihero.dev/ai-coding-dictionary/agent) predicts where they differ and checks that boundary.

A request for diagnosis ends with evidence and remaining uncertainty. A repair request also needs a failing test that catches the symptom, a passing result after the fix and a recheck of the original scenario.

## When to reach for it

Type `/diagnosing-bugs` or describe a concrete failure you want investigated. General questions about how code works and broad performance surveys belong outside this workflow.

| Situation | What the agent does |
| --- | --- |
| A parser rejects a valid boundary value | Compare the failure with a nearby working value and inspect the branch that decides the result. |
| Two causes fit the same error | Check where their predictions first differ. Simplify the input only when that helps isolate the cause. |
| An old result sometimes wins after a new request | Trace request identity and ordering. Report failures and attempts under each condition. |
| The same query has become slower | Compare equivalent workloads, measure variation and inspect the profile or query plan before changing code. |

## Common questions

**Does a quick question need a reproduction harness?**

No. [Issue #578](https://github.com/mattpocock/skills/issues/578) describes the cost of applying a full debugging procedure to a quick question. A matching trace or failing test can already contain the observation needed to confirm or reject a proposed cause. Source alone can suggest a cause. The report distinguishes that inference from an observed failure.

**Does a diagnosis authorize a fix?**

No. [Diagnose](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/diagnose.md) preserves the diagnosis-only boundary. When you request a repair, the agent uses the agreed test boundary and reports any missing proof that blocks it. A UI regression requires live reproduction, focused E2E RED/GREEN, a final live journey and inspected screenshots.

**I already ran triage. Will the agent repeat that work?**

It reuses observations that match the current scenario and version. If it cannot reproduce the failure locally, it identifies what a supplied trace establishes, what remains unknown and which observation would settle it.

**What happens to sensitive output?**

The agent keeps credentials in the environment, shares only redacted evidence and checks that its temporary probes are gone. [Issue #674](https://github.com/mattpocock/skills/issues/674) describes the risk of copying raw captures into reports.

## It's working if

- The distinguishing observation concerns your exact symptom.
- A failed prediction changes the investigation. Missing evidence remains visible.
- Intermittent results include attempt counts. Performance claims use comparable measurements.
- Diagnosis alone leaves production code unchanged. Repairs show the original outcome after the fix.

## Where it fits

[Triage](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/triage.md) checks incoming reports. [TDD](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/tdd.md) and [UI TDD](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ui-tdd.md) own authorized repairs. [Ask Matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) maps the surrounding workflow.
