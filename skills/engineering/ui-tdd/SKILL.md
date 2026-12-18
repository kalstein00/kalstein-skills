---
name: ui-tdd
description: Implement or repair UI and mixed behavior test-first with live app verification and inspected screenshots. Includes layout, accessibility, IPC, persistence and restore.
---

# UI TDD

Own one visible outcome through live observation, RED, implementation, automated GREEN, and final live evidence. Read [the execution contract](../implement/EXECUTION.md) and [the evidence protocol](EVIDENCE.md) before editing.

## Capability and acceptance

1. Resolve the project's commands, target, fixtures, session rules and documentation. Use its approved Agent Browser route and pin. For first use, missing setup evidence, a changed route, version or runtime target, a restart or a broken attachment, follow [runtime setup](RUNTIME.md). Reuse a healthy, uniquely named session only after confirming the actual non-blank target, current build and matching CLI instructions (including Electron when applicable).
2. Record the user journey: prerequisites, starting state, actual UI actions, expected visible result, relevant alternate states, and the evidence each criterion needs. Inspect adjacent live controls and reuse their components, tokens, spacing, geometry, typography, and control states. Honor product language and existing design references.
3. Before production edits, prove the live gate works. Repair authorized environment issues through the project workflow. If the required CLI, app, data, or attachment remains unavailable, return `blocked` with the exact boundary. An isolated browser rendering of an Electron component is not the actual Electron target.

At each tested seam, reuse a RED that already shows the current test catching the intended fault at the expected assertion. If detection is still doubtful after GREEN, apply the [focused mutation procedure](../tdd/SKILL.md#checking-what-a-test-detects) at that seam.

For UI assertions, tie the visible result to the current action. For example, give successive requests distinguishable results if the previous result could remain on screen. For an E2E probe, ensure the app loads the mutated build for the check and the restored build for the confirming GREEN and final live journey.

## Feature mode

1. Inspect the existing live surface and record the intended difference.
2. Choose a faithful first RED at an agreed public seam. Call the Skill tool separately with "behavior-test" and with "test-evidence" for a smaller logic seam when it expresses part of the outcome; otherwise start with target-authoritative E2E. Do one RED/GREEN slice at a time.
3. Before implementing the visible interaction boundary, add E2E when acceptance depends on interaction, IPC, window lifecycle, persistence, or restore. Call the Skill tool with "e2e-coverage" and validate the intended missing behavior as RED. Preserve the project's stronger coverage requirements.
4. Implement only the active slice. Validate deterministic GREEN for each seam and the affected package gates. A logic test alone cannot complete the visible outcome.
5. Run the final journey on the actual changed app, capture and inspect evidence under `EVIDENCE.md`, and call the Skill tool with "sync-user-manual" to synchronize affected user documentation.

## Regression mode

1. Reproduce the exact symptom live before production fixes: smallest action sequence, actual/expected result, data, timing, and relevant console/log/trace evidence. If it does not reproduce, call the Skill tool with "diagnosing-bugs" for bounded hypothesis-driven probes; report missing evidence rather than inventing a cause.
2. Add a focused target-authoritative E2E regression and observe RED for the product failure. A selector, environment, compilation, or fixture error is not RED.
3. Repair the authoritative state, lifecycle, or rendering owner inside the accepted scope. Preserve diagnostic evidence and avoid permissive fallbacks or relaxed assertions that hide the symptom.
4. Prove the same E2E GREEN, run affected gates, then repeat the original live journey and inspect the final screenshots. Record attempts and reproduction rate for intermittent symptoms; a pass only after retry is not deterministic GREEN.

## Completion

Reuse compatible app sessions and project fixtures. Follow the project's catalog, app-session ownership, and lifecycle rules when present. Keep focused verification with each ticket, even when a batch parent owns broad final gates. Refresh final live evidence after any change that affects the captured behavior.

Return `satisfied` or `blocked`, mode and changed paths with the [completion evidence](EVIDENCE.md#completion-response). Identify each required RED/GREEN and E2E result. Missing required proof blocks completion.
