---
name: test-evidence
description: Classify a focused test run as RED, GREEN or COVERAGE using assertion, exit, skip and retry evidence.
---

# Test Evidence

Classify an actual focused test run without weakening its signal.

## Modes

- `RED`: the test must fail because the intended behavior is missing or incorrect. An immediate pass, compile error, environment failure, missing fixture, or unrelated assertion failure is not RED.
- `GREEN`: the intended test and required nearby gate must pass deterministically. Skip, `fixme`, quarantine, flaky output, or success only after retry is not GREEN.
- `COVERAGE`: the test records behavior that already exists. An immediate deterministic pass is valid. Reject skips, quarantine and retry-only passes. Keep production behavior unchanged.

## Workflow

1. Read the exact command, exit code, test title, assertion output, and any retry or skip metadata.
2. Match the observed result to the requested mode.
3. When evidence is ambiguous, rerun the narrow command once only if that distinguishes deterministic behavior from tooling noise.
4. Return `blocked` with the mismatched signal and required correction instead of relabeling the result.

## Result

Append the `test-evidence` verdict to the supplied run. Identify the mode and status (`satisfied`, `blocked` or `not-applicable`), cite the decisive observation and include any correction needed. Reference the exact run instead of repeating it. If the caller cannot access it, include the command, exit code, title, assertion and skip/retry data. Change no files.
