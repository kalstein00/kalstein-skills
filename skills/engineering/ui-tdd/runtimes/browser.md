# Web and Electron

Run every Agent Browser command through the resolved route. Use the project's preflight, endpoint discovery, session ownership and cleanup rules.

1. Use the project's wrapper and pinned CLI. Follow project preparation instructions. If a configured route fails, keep its pin and report the failed boundary. Never replace that route with a global CLI.
2. Only when the project defines no route, use the installed CLI or, if absent, install the official CLI with `npm install -g agent-browser@latest` under the project's installation policy. If npm blocks package scripts, consult npm help and allow the required package script only when authorized, then repeat installation.
3. Verify `agent-browser --version` through the resolved route. Load its version-matched `skills get core --full` instructions, plus `electron` for Electron targets. If the CLI reports a missing browser binary, run `agent-browser install` through that route and retry.
4. Use a unique named session. For web, check the actual non-blank app URL and build. For Electron, run the required CDP preflight, confirm Electron identity and select the expected non-blank page or webview by URL and title. Reject ordinary browsers, blank endpoints and standalone component previews as Electron evidence.
5. Once attached, pass the session on every browser command and the explicit CDP endpoint on every Electron command, including capture and close. Refresh the snapshot after material UI changes. Repeat preflight and attachment after restart, disconnect or target change. Use a project-authorized input workaround only within its documented limits, then return to the same verified session for observation and screenshots.
6. Report missing Node/npm, failed installation, unavailable browser dependencies or an unverified target as `blocked` before production edits.
