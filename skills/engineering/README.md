# Engineering

## User-invoked

- **[ask-matt](./ask-matt/SKILL.md)**: Recommend a skill or workflow and explain which step to take next.
- **[diagnose](./diagnose/SKILL.md)**: Establish a bug's cause from runtime evidence without authorizing a production fix.
- **[grill-with-docs](./grill-with-docs/SKILL.md)**: Interview the user about a design, record domain decisions, and recommend a next step with the plan.
- **[implement](./implement/SKILL.md)**: Implement a piece of work based on a spec or set of tickets.
- **[implement-spec](./implement-spec/SKILL.md)**: Implement the result of /to-spec and /to-tickets in code.
- **[implement-tickets](./implement-tickets/SKILL.md)**: Implement and close tickets in the supplied order, resuming unfinished work from a durable checkpoint.
- **[improve-codebase-architecture](./improve-codebase-architecture/SKILL.md)**: Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.
- **[retro](./retro/SKILL.md)**: Conduct a retrospective on a coding session.
- **[setup-matt-pocock-skills](./setup-matt-pocock-skills/SKILL.md)**: Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills.
- **[to-spec](./to-spec/SKILL.md)**: Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed.
- **[to-tickets](./to-tickets/SKILL.md)**: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
- **[triage](./triage/SKILL.md)**: Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.
- **[wayfinder](./wayfinder/SKILL.md)**: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.

## Model-invoked

- **[architecture-evidence](./architecture-evidence/SKILL.md)**: Measure Git repository architecture, rank evidence, or resume a saved scan. Use for reproducible metrics and coverage reports.
- **[behavior-test](./behavior-test/SKILL.md)**: Write and run one focused public-boundary test in RED or COVERAGE mode. Leave verdicts to test-evidence.
- **[close-spec](./close-spec/SKILL.md)**: Check ticket or spec completion against tracker and implementation evidence. Close only authorized targets and confirm the result.
- **[code-review](./code-review/SKILL.md)**: Review branch, PR or work in progress from a fixed point for standards, requirements and affected contracts. Report findings and evidence gaps separately.
- **[codebase-design](./codebase-design/SKILL.md)**: Find deepening opportunities, design module interfaces and test seams. Use for architecture vocabulary, responsibilities, testability and interface alternatives.
- **[diagnosing-bugs](./diagnosing-bugs/SKILL.md)**: Diagnose a reported failure, flake or slowdown using runtime evidence. Repair only when requested.
- **[domain-modeling](./domain-modeling/SKILL.md)**: Resolve conflicting domain terms, refine a project glossary or CONTEXT.md, or record architectural decisions. Exclude passive lookups.
- **[e2e-coverage](./e2e-coverage/SKILL.md)**: Write and run target-app E2E scenarios for UI acceptance or existing behavior, using project fixtures and session rules.
- **[git-commit](./git-commit/SKILL.md)**: Commit scoped, reviewed changes using existing verification. Use when only Git finalization remains. Push only on explicit request.
- **[library-docs](./library-docs/SKILL.md)**: Verify versioned API or lifecycle contracts against a project’s copied library documentation and resolved dependency.
- **[pr](./pr/SKILL.md)**: Write or revise a pull request body with evidence and merge risk. Excludes publication and PR review.
- **[prototype](./prototype/SKILL.md)**: Compare throwaway UI, logic or state model variants to settle a design question before production implementation.
- **[research](./research/SKILL.md)**: Verify facts, compare options or investigate delegated questions using primary sources and return concise, cited Markdown.
- **[sync-user-manual](./sync-user-manual/SKILL.md)**: Update the canonical user guide for changed UI behavior, acceptance or E2E mappings, or on explicit request.
- **[tdd](./tdd/SKILL.md)**: Build or repair non-UI behavior test-first at agreed public seams. Use for RED/GREEN and red-green-refactor requests and behavior-driven integration tests.
- **[test-evidence](./test-evidence/SKILL.md)**: Classify a focused test run as RED, GREEN or COVERAGE using assertion, exit, skip and retry evidence.
- **[ui-tdd](./ui-tdd/SKILL.md)**: Test-drive UI and mixed changes in web, Electron, native desktop and terminal apps. Verify layout, interaction, accessibility, IPC, persistence or restore with inspected live captures.
- **[wizard](./wizard/SKILL.md)**: Generate an interactive Bash wizard for human-only provisioning, credential setup, migration or cutover steps.
- **[write-a-skill](./write-a-skill/SKILL.md)**: Create or revise a reusable agent skill, including triggers, invocation policy, bundled resources and validation.
- **[zoom-out](./zoom-out/SKILL.md)**: Explain ownership, callers and dependencies in an unfamiliar code area. Use for read-only orientation.
