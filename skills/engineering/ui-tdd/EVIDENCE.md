# Live UI evidence

## Define the journey in the ticket

Record the following for each changed UI outcome.

- starting screen, [runtime](RUNTIME.md), required build, necessary data and prerequisites
- required input and capture methods for each affected surface, including Agent Browser for web and Electron
- a short ordered sequence of normal user actions
- expected visible result and an observable pass condition
- relevant enabled/disabled, help, empty/error, keyboard/focus, or size states
- save/reopen/restart checks only when persistence or restore belongs to acceptance
- automatic test seam and the key state(s) to capture

Cover relevant states, not a universal device/theme matrix. Reuse acceptance decisions from the spec. Leave incidental details such as ports or capture filenames to implementation.

## Operate the actual final candidate

Follow the selected [runtime guide](RUNTIME.md) and project instructions. Build or reload as needed and confirm the intended candidate, target (URL, window or terminal session) and dimensions. Honor any release or installed-artifact requirement.

Navigate, click, type, scroll, and use keyboard controls through the visible UI. Use the project's public data/import path for setup. Internal state injection, direct IPC calls, DOM edits, or mocked component pages may help diagnosis, but cannot stand in for the accepted user journey. Read-only state or DOM inspection may supplement visible evidence. Test automation and live operation have separate results; reuse one run only when it actually fulfills both contracts.

## Capture and inspect

Capture the key result state after the real actions. Web, Electron and native windows require screenshots. Only [terminal outcomes fully represented by cells](runtimes/terminal.md) may use an inspected rendered grid when the project allows it.

Use before/after captures for a visual correction or when comparison explains the change. Otherwise one or a few meaningful captures are enough. Include surrounding controls so the result can be judged in context. For an ephemeral transition that a still image cannot demonstrate, pair the capture with observable timing/event evidence or a short recording when available.

Immediately open each selected image with the available image-viewing tool and judge its pixels. Accessibility snapshots and file existence are supplementary. Check the acceptance result, wrapping/truncation, overlap, alignment, contrast, focus/disabled/help states when relevant, and consistency with neighboring controls. Record a defect, fix it inside scope, and refresh affected tests/live evidence before selecting a replacement capture. Stop repeated cosmetic tuning when the agreed outcome is satisfied; unresolved defects remain explicit.

Prefer synthetic or redacted input before capture. Exclude secrets, private paths, personal data, and unrelated windows from shareable evidence. Do not upload evidence to a tracker or public host unless the task's delivery authority covers that destination. Keep captures as task artifacts. Commit them only when the project owns visual goldens or expressly requires committed evidence.

## Connect evidence to acceptance

Record the candidate commit or working-tree state, app/build identity, target, size, journey, observed result, capture path, and inspection outcome in the existing task/QA record. Use a compact mapping:

| Criterion | Actions | Observed result | Evidence | Result |
| --- | --- | --- | --- | --- |
| Expected visible behavior | Ordered UI actions | Actual visible outcome | Inspected capture and test reference | Pass / Fail / Unverified |

Use the project's durable QA owner when it exists. Keep each selected capture in the task's retained artifact location, where it can be reopened after app and test cleanup. If the capture starts in a disposable directory, copy the inspected capture to the retained artifact location before cleanup. State any retention or access limits. Reuse evidence while the candidate, state, and environment remain relevant. If review or a later change affects the captured UI result, reopen the affected state in the final app, inspect the new capture and retain it.

## Completion response

Carry the following evidence through worker, batch, PR and final chat reports.

1. Explain what the user can now do.
2. Identify the verified target and candidate, the actions performed and the observed result.
3. Give focused test results, applicable final gates and any deferred parent-owned checks.
4. Name the visible state and provide a reopenable link to the **inspected screenshot or qualifying terminal grid**. Display screenshots inline when supported, using the absolute local image path for a local artifact. A worker passes the retained capture paths to its parent.
5. List updated documents or a concrete reason for no change. Report failed, skipped, blocked or unverified acceptance criteria.

Never label required-but-unverified work complete. A capture proves only the visible state it preserves. Persistence, interaction, accessibility and IPC claims need the corresponding observations and tests. If the chat cannot render a screenshot, still capture it, inspect its pixels and provide a link.
