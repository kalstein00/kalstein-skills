# Agent Browser runtime setup

1. Use the project's wrapper and pinned CLI. Follow project preparation instructions. If a configured route fails, keep its pin and report the failed boundary. Never replace that route with a global CLI.
2. Only when the project defines no route, use the installed CLI or, if absent, install the official CLI with `npm install -g agent-browser@latest` under the project's installation policy. If npm blocks package scripts, consult npm help and allow the required package script only when authorized, then repeat installation.
3. Verify `agent-browser --version` through the resolved route. Load its version-matched `skills get core --full` instructions, plus `electron` for Electron targets. If the CLI reports a missing browser binary, run `agent-browser install` through that route and retry.
4. Use a unique named session. Attach to the real non-blank target, including the configured CDP target for Electron. Verify runtime identity and loaded source or build. Refresh the attachment after restart, disconnect or target change.
5. Report missing Node/npm, failed installation, unavailable browser dependencies or an unverified target as `blocked` before production edits.
