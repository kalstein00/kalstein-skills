# Kalstein Skills

Personal engineering workflows based on [mattpocock/skills](https://github.com/mattpocock/skills), updated with portable local extensions and evidence-based UI completion. The fork ships 40 promoted skills as one Codex-compatible plugin. Upstream attribution and the MIT license are preserved.

## Install on any PC

Install a compatible Codex CLI and sign in first. Run these commands in PowerShell, bash, or your terminal:

```powershell
codex plugin marketplace add kalstein00/kalstein-skills --ref main
codex plugin add kalstein-skills@kalstein
```

Start a **new chat/session** so the installed skills are loaded. Verify the plugin identity and version:

```powershell
codex plugin list --json
```

Expected plugin: `kalstein-skills@kalstein`, version `1.4.19` for this release. No manual copy into a project or plugin cache is needed. Repository `kalstein00/kalstein-skills`, marketplace `kalstein`, and plugin `kalstein-skills` are distinct names.

### Update another PC

```powershell
codex plugin marketplace upgrade kalstein
codex plugin add kalstein-skills@kalstein
```

Restart the app or begin a new session, then check the installed version. A release bumps the manifest version; editing the plugin cache is not the customization workflow. For exact reproducibility, replace `--ref main` with a published version tag, such as `--ref v1.4.8` after the tag exists. A pinned tag does not follow future main updates.

### Uninstall kalstein-skills

```powershell
codex plugin remove kalstein-skills@kalstein
```

Restart the app or start a new session after removal.

### Claude Code

```bash
claude plugin marketplace add kalstein00/kalstein-skills
claude plugin install kalstein-skills@kalstein
```

## What changes for UI tickets

- Ticket/spec acceptance includes prerequisites, the actual user action sequence, expected visible results, relevant alternate states, and key capture states.
- `implement` selects `ui-tdd` for UI/mixed behavior. Regression work reproduces the symptom live and proves E2E RED/GREEN; feature coverage follows the accepted interaction boundary.
- Operate the **actual changed app** through its [runtime](skills/engineering/ui-tdd/RUNTIME.md). Use Agent Browser for web and Electron, native input for desktop windows and interactive sessions for terminal apps. Internal state injection is diagnostic only.
- The agent **opens and inspects screenshots**, fixes in-scope defects and verifies the final candidate. A terminal task fully observable in screen cells may use an inspected rendered grid when project rules allow it.
- Completion reports include performed actions, observed results, automated checks, inspected captures with screenshots displayed inline when supported, documentation, and unverified gaps. Workers propagate those artifacts through batch/spec orchestration.
- Missing required live evidence leaves the task incomplete. Screenshots supplement tests; they do not alone prove persistence, IPC, or interaction correctness.

The canonical rules live in [ui-tdd](skills/engineering/ui-tdd/SKILL.md), its [evidence protocol](skills/engineering/ui-tdd/EVIDENCE.md), and [the execution contract](skills/engineering/implement/EXECUTION.md).

## Sequential ticket completion

Explicitly invoking `implement-tickets` with an ordered ticket list authorizes closure of those implementation tickets. The current session implements each ticket, runs independent reviews using the checkpointed reviewer settings, and checkpoints the verified commit and confirmed tracker closure before advancing. Repeat the same list in the original checkout and branch to resume an unfinished batch. The parent PRD/spec remains open. Acceptance checks run before the corresponding closure, and broad batch gates run on the final candidate. See [the close-out contract](skills/engineering/implement-tickets/CLOSEOUT.md).

## Project setup and prerequisites

Use `setup-matt-pocock-skills` when a project needs tracker, label, domain, or UI runtime routing. The command name is retained for upstream compatibility. Existing setup and `CONTEXT.md`/`GLOSSARY.md` conventions are respected.

Agent Browser is a separate CLI/runtime. Web and Electron work uses the project-pinned wrapper when provided, otherwise an existing CLI. If neither exists, the agent installs the official CLI on first browser use with Node.js and npm, and prepares its browser binary if needed. The app URL/CDP target, build, fixtures, E2E/session conventions, product decisions, and user-guide/QA owners remain project-specific. Global skill installation does not launch an app or install all project tools.

The optional architecture scanner requires Node 24+, Git, npm, and its own pinned preparation. `library-docs` requires a project-provided copied corpus and CLI. Impeccable remains a separately installed design tool. See [source integration and local-skill migration](docs/customization.md) before deleting old adapters.

## Skills

Explicit-only skills run when requested. Other skills can be selected automatically when their description matches. In Codex, use the skill picker or `$skill-name`; names may appear under the `kalstein-skills` namespace. `ask-matt` remains the upstream-compatible router.

### User-invoked

- **[ask-matt](skills/engineering/ask-matt/SKILL.md)**: Recommend a skill or workflow and explain which step to take next.
- **[diagnose](skills/engineering/diagnose/SKILL.md)**: Establish a bug's cause from runtime evidence without authorizing a production fix.
- **[grill-me](skills/productivity/grill-me/SKILL.md)**: A relentless interview to sharpen a plan or design.
- **[grill-with-docs](skills/engineering/grill-with-docs/SKILL.md)**: Interview the user about a design, record domain decisions, and recommend a next step with the plan.
- **[handoff](skills/productivity/handoff/SKILL.md)**: Compact the current conversation into a handoff document for another agent to pick up.
- **[implement](skills/engineering/implement/SKILL.md)**: Implement a piece of work based on a spec or set of tickets.
- **[implement-spec](skills/engineering/implement-spec/SKILL.md)**: Implement the result of /to-spec and /to-tickets in code.
- **[implement-tickets](skills/engineering/implement-tickets/SKILL.md)**: Implement and close tickets in the supplied order, resuming unfinished work from a durable checkpoint.
- **[improve-codebase-architecture](skills/engineering/improve-codebase-architecture/SKILL.md)**: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
- **[retro](skills/engineering/retro/SKILL.md)**: Conduct a retrospective on a coding session.
- **[setup-matt-pocock-skills](skills/engineering/setup-matt-pocock-skills/SKILL.md)**: Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills.
- **[teach](skills/productivity/teach/SKILL.md)**: Teach the user a new skill or concept, within this workspace.
- **[to-questionnaire](skills/productivity/to-questionnaire/SKILL.md)**: Turn a decision you can't fully answer into a questionnaire for someone else to fill in.
- **[to-spec](skills/engineering/to-spec/SKILL.md)**: Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed.
- **[to-tickets](skills/engineering/to-tickets/SKILL.md)**: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
- **[triage](skills/engineering/triage/SKILL.md)**: Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.
- **[wait-what](skills/productivity/wait-what/SKILL.md)**: Stop. That last message did not land: re-pitch it.
- **[wayfinder](skills/engineering/wayfinder/SKILL.md)**: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.

### Model-invoked

- **[architecture-evidence](skills/engineering/architecture-evidence/SKILL.md)**: Measure Git repository architecture, rank evidence, or resume a saved scan. Use for reproducible metrics and coverage reports.
- **[behavior-test](skills/engineering/behavior-test/SKILL.md)**: Write and run one focused public-boundary test in RED or COVERAGE mode. Leave verdicts to test-evidence.
- **[close-spec](skills/engineering/close-spec/SKILL.md)**: Check ticket or spec completion against tracker and implementation evidence. Close only authorized targets and confirm the result.
- **[code-review](skills/engineering/code-review/SKILL.md)**: Review branch, PR or work in progress from a fixed point for standards, requirements and affected contracts. Report findings and evidence gaps separately.
- **[codebase-design](skills/engineering/codebase-design/SKILL.md)**: Find deepening opportunities, design module interfaces and test seams. Use for architecture vocabulary, responsibilities, testability and interface alternatives.
- **[diagnosing-bugs](skills/engineering/diagnosing-bugs/SKILL.md)**: Diagnose a reported failure, flake or slowdown using runtime evidence. Repair only when requested.
- **[domain-modeling](skills/engineering/domain-modeling/SKILL.md)**: Resolve conflicting domain terms, refine a project glossary or CONTEXT.md, or record architectural decisions. Exclude passive lookups.
- **[e2e-coverage](skills/engineering/e2e-coverage/SKILL.md)**: Write and run target-app E2E scenarios for UI acceptance or existing behavior, using project fixtures and session rules.
- **[git-commit](skills/engineering/git-commit/SKILL.md)**: Commit scoped, reviewed changes using existing verification. Use when only Git finalization remains. Push only on explicit request.
- **[grilling](skills/productivity/grilling/SKILL.md)**: Interview the user in rounds to stress-test a plan, idea or decision. Use for grill requests and design interviews.
- **[library-docs](skills/engineering/library-docs/SKILL.md)**: Verify versioned API or lifecycle contracts against a project’s copied library documentation and resolved dependency.
- **[pr](skills/engineering/pr/SKILL.md)**: Write or revise a pull request body with evidence and merge risk. Excludes publication and PR review.
- **[prototype](skills/engineering/prototype/SKILL.md)**: Compare throwaway UI, logic or state model variants to settle a design question before production implementation.
- **[research](skills/engineering/research/SKILL.md)**: Verify facts, compare options or investigate delegated questions using primary sources and return concise, cited Markdown.
- **[sync-user-manual](skills/engineering/sync-user-manual/SKILL.md)**: Update the canonical user guide for changed UI behavior, acceptance or E2E mappings, or on explicit request.
- **[tdd](skills/engineering/tdd/SKILL.md)**: Build or repair non-UI behavior test-first at agreed public seams. Use for RED/GREEN and red-green-refactor requests and behavior-driven integration tests.
- **[test-evidence](skills/engineering/test-evidence/SKILL.md)**: Classify a focused test run as RED, GREEN or COVERAGE using assertion, exit, skip and retry evidence.
- **[ui-tdd](skills/engineering/ui-tdd/SKILL.md)**: Test-drive UI and mixed changes in web, Electron, native desktop and terminal apps. Verify layout, interaction, accessibility, IPC, persistence or restore with inspected live captures.
- **[wizard](skills/engineering/wizard/SKILL.md)**: Generate an interactive Bash wizard for human-only provisioning, credential setup, migration or cutover steps.
- **[write-a-skill](skills/engineering/write-a-skill/SKILL.md)**: Create or revise a reusable agent skill, including triggers, invocation policy, bundled resources and validation.
- **[writing-for-agents](skills/productivity/writing-for-agents/SKILL.md)**: Guide wording and context structure for agent-facing instructions, including AGENTS.md, CLAUDE.md and skill prose.
- **[zoom-out](skills/engineering/zoom-out/SKILL.md)**: Explain ownership, callers and dependencies in an unfamiliar code area. Use for read-only orientation.

## Maintain this fork

Edit the source repository, commit reviewed changes, and bump the release version. Keep an `upstream` remote for selected mattpocock updates and integrate them with the local adaptations. See [customization and source revisions](docs/customization.md), [verification and limits](docs/verification.md), and the [canonical install wording](.agents/install-block.md).

Upstream attribution: [Matt Pocock and contributors](https://github.com/mattpocock/skills). This fork is maintained independently and is not an official upstream release. See [LICENSE](LICENSE).
