## What it does

Deliver one visible outcome through live observation, test-first implementation, and final real-app evidence. Completion includes screenshots opened for pixel inspection and the actual user journey.

Selected screenshots are kept with the task artifacts so you can reopen them after the app or test session closes. If a later change affects the captured result, the report uses an inspected replacement from the final app.

## When to reach for it

Type this skill or let the agent select it for UI behavior, rendering/layout, accessibility, IPC, persistence, or restore changes. Literal copy-only changes use proportionate direct verification.

## Prerequisites

The project supplies the app, test data and session conventions. A healthy session can be reused after checking the actual target, current build and matching CLI instructions. [Runtime setup](https://github.com/kalstein00/kalstein-skills/blob/main/skills/engineering/ui-tdd/RUNTIME.md) covers first use, missing evidence, changed routes, versions or targets, restarts and broken connections. An unavailable live target blocks production UI edits.

## Common questions

**How can I tell whether the click produced the result on screen?**

Give the previous and current actions visibly different results.

- **Reuse the E2E RED** if the current test already failed because the screen showed the previous result.
- **Probe after GREEN** if a wait or fixture change leaves that distinction in doubt. The agent can temporarily serve the previous result and check for the predicted failure at the visible-result assertion. It then loads the restored app and confirms the same E2E passes before collecting final live evidence.

**Does the plugin install Agent Browser?**

The plugin does not install it at plugin installation time. On the first UI task, the agent uses the project route or an existing CLI; if neither exists, it attempts to install the official CLI. A failed project route retains its pin. Missing prerequisites or failed installation leave UI work blocked.

**Is saving a screenshot enough?**

No. The agent operates the actual changed app, opens the selected image, checks the result in context, and includes observations and images in the completion report.

## It's working if

- The final response shows the inspected result and names the performed actions.
- Automated results and the final app/candidate are explicit; missing required evidence remains incomplete.

## Where it fits

This is a reusable capability or focused standalone workflow. It works with [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) for the neighboring responsibility. [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) maps the full workflow.
