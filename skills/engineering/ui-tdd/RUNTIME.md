# Select the live UI runtime

Identify the surface the user operates from project instructions, launch configuration and acceptance criteria. Resolve the required build, fixtures, test harness, input, observation, capture and session rules for each affected surface. A repository can contain several runtimes.

| Surface | Read before operating it |
| --- | --- |
| Web or Electron renderer | [Agent Browser](runtimes/browser.md), including Electron CDP |
| Native desktop app or OS dialog | [Native desktop](runtimes/native.md) |
| Interactive terminal application | [Terminal](runtimes/terminal.md) |

For a journey crossing surfaces, verify the handoff and return on the same candidate. Opening a native dialog from Electron adds native verification and keeps the Electron route. An embedded terminal also retains the host checks when its integration or rendering is in scope. For other runtimes use the project's actual target, equivalent input and inspected screenshots under the [evidence protocol](EVIDENCE.md).

Follow project-required tools, pins and stronger checks. Combine authorized tools when one lacks a capability. Never bypass a failed required route, substitute a different target or install browser tooling just because a native or terminal driver is absent.

Before UI production edits, demonstrate the required live input and inspectable capture on the current app with a safe action. Reuse healthy setup evidence only after checking the same session, target, build and tool versions. Repeat affected setup on first use, missing evidence, changed route, version or target, restart or lost attachment. After implementation, verify the final candidate is loaded before repeating the journey. Respect ownership when closing sessions.
