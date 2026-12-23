## What it does

Use `ui-tdd` to change one visible outcome. You get a test that detects the missing behavior and evidence from operating the final app. The runtime determines how the agent interacts with the app and captures the result.

You can reopen the selected captures after the test session ends. If later edits affect the visible result, the agent inspects a fresh capture from the final app.

## When to reach for it

Type `/ui-tdd` or let the agent select it for UI or mixed changes, including interaction, layout, accessibility, responsiveness, IPC, persistence and restore.

- For a pure algorithm change inside a UI project, use [tdd](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/tdd.md).
- For existing behavior that only needs a new end-to-end test, use [e2e-coverage](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/e2e-coverage.md).
- Check literal copy directly, including any risk of truncation.

## Prerequisites

The project supplies the build, test data and session conventions. The agent verifies that it can operate the actual app and inspect captures before editing UI behavior. A missing required capability blocks those edits.

## How the app is checked

The [runtime guide](https://github.com/kalstein00/kalstein-skills/blob/main/skills/engineering/ui-tdd/RUNTIME.md) applies to each surface in the journey. An Electron file picker can involve both a renderer and a native dialog.

| Surface | What you should see |
| --- | --- |
| Web or Electron | Agent Browser on the verified app, Electron CDP preflight when applicable, and inspected screenshots |
| Native desktop | Input through the app driver or OS on the required build, with inspected window screenshots |
| Interactive terminal | Input in a real terminal session and inspection of the rendered screen. A saved cell grid suffices only if it preserves every required detail and the project allows it. Visual issues such as clipped glyphs need screenshots. |

## Common questions

**How can I tell whether the click produced the result on screen?**

Give the previous and current actions visibly different results.

- **Reuse the E2E RED** if the current test already failed because the screen showed the previous result.
- **Probe after GREEN** if a wait or fixture change leaves that distinction in doubt. The agent can temporarily serve the previous result and check for the predicted failure at the visible-result assertion. It then loads the restored app and confirms the same E2E passes before collecting final live evidence.

**Can I use this on a desktop app without CDP?**

Yes. A driver that accepts input but lacks screenshots can work alongside OS window capture. If the project requires a release build, a debug-only driver cannot establish release behavior. The agent can use OS input on the release build and retain the matching screenshot.

**Does the plugin install Agent Browser?**

Plugin installation leaves Agent Browser setup to the first web or Electron task. At first use the agent follows the project wrapper and pin. Without a configured route it uses an installed CLI or prepares one under project policy. A broken required wrapper blocks the task even if a global CLI works.

**Is saving a screenshot enough?**

No. The agent operates the actual changed app, opens the screenshot, checks its pixels in context and includes the observations and image in the report. A drag also needs evidence that dragging changed the intended content.

## It's working if

- The final response shows the inspected result and names the performed actions.
- Automated results and the final app/candidate are explicit; missing required evidence remains incomplete.

## Where it fits

[Implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) uses this workflow for UI changes. You can also use it on its own. [Ask Matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) maps the full workflow.
