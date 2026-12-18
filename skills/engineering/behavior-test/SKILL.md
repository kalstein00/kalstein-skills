---
name: behavior-test
description: Write and run one focused public-boundary test in RED or COVERAGE mode. Leave verdicts to test-evidence.
---

# Behavior Test

Express one observable behavior with the smallest test that can fail for a useful product reason.

## Inputs

Require the parent workflow to provide:

- the behavior and expected outcome;
- mode: `RED` for missing or incorrect behavior, or `COVERAGE` for behavior that already exists;
- the public seam and focused test command;
- relevant domain, ADR, fixture, and safety constraints.

If the seam or expected outcome is materially ambiguous, return `blocked` before editing.

## Workflow

1. Inspect the nearest behavior tests and select the narrowest real public seam.
2. Derive expected values from a specification, literal, worked example, or fixture independent of the implementation algorithm.
3. Add one focused test named for observable behavior. Mock only unsafe or nondeterministic external boundaries.
4. Run the focused command once and preserve its exit code and failure or pass evidence.
5. Return the run once for classification. Leave production code unchanged. Avoid private assertions, internal call counts and tautological expectations.

## Result

Return `behavior-test`, mode, changed paths, status (`satisfied`, `blocked` or `not-applicable`), and the exact command, exit code, test title, assertion output and skip/retry metadata when run. Include a blocker and next step when needed. `satisfied` means the focused test and run are available. Only `test-evidence` judges the requested mode.
