## Release 1.4.20

Base `2509e19`. Changesets consumed the research patch. Both lockfile versions, the package, plugin manifest, README and changelog agree on 1.4.20. Claude Code 2.1.39 validated both manifests with zero errors and warnings. Codex CLI 0.179.0 installed and enabled `kalstein-skills@kalstein` 1.4.20 from the local candidate in an isolated home. Both research files and the router matched the source byte for byte. The temporary home prevented PATH alias creation without affecting installation. The unchanged skill and cases retain the instruction trial results and limitations below.

## Bounded research

Base `3a4d445`. Codex CLI 0.179.0 discovered the standalone user skill as `research` via `skills/list`. The entry point matched the working tree byte for byte. A directory junction into the checkout inherited the plugin namespace, so the standalone test used a separate copy. The installed marketplace version remains separate.

The read-only benchmark helper supplied the discovered instructions and [eight cases](../tests/skill-benchmark/research.md) without their checks. The responses selected the expected scope and stopping point in all eight cases with no tool calls. The earlier draft also recognized the shared benchmark in case 2 explicitly. The final response left that count implicit. These are instruction trials. Two separate attempts to load the file from inside a nested read-only CLI session failed at the approval or Windows sandbox step. Live retrieval and end-to-end chat invocation remain unverified.

Claude Code 2.1.39 validated both manifests without warnings or errors. An isolated Codex home installed and enabled the working tree at the unchanged 1.4.19 manifest version. Both research files and the router matched byte for byte. The temporary home prevented PATH alias creation. Skill metadata, discovery indexes, local documentation targets, version sync, whitespace and historical benchmark replay passed. A standalone ChatGPT plugin ZIP passed the Agent Plugins 1.0.0 manifest schema, archive integrity and file comparisons. No ChatGPT workspace upload was performed.

## Release 1.4.19

Base `4ccd908`. Changesets consumed the UI runtime patch. Both lockfile versions, the package, plugin manifest, README and changelog agree on 1.4.19. Claude Code 2.0.76 validated both manifests without errors or warnings. Codex CLI 0.179.0 installed and enabled the local release candidate from a copy of the tracked files in an isolated home. All seven UI TDD files matched by SHA-256 after line-ending normalization. The release reuses the routing trials below because the skill and test files are unchanged.

## Runtime-specific UI verification

Base `bbe0bc1`. Compared the browser guide with the previous setup requirements and the existing Electron project's wrapper, attachment and acceptance instructions. The required pin, matching CLI guides, real Electron preflight, explicit session and endpoint, focused E2E, final live operation and inspected screenshot delivery remain in force.

Ran the [ten routing cases](../tests/skill-benchmark/ui-runtimes.md) before and after final wording edits with the benchmark trial helper using Codex CLI 0.179.0 in read-only mode. Each trial received the references and cases together without the answer key. Both selected the expected routes for all ten cases and issued no tool calls. These samples test instruction interpretation. They do not exercise automatic skill selection, live applications or OS input and capture.

Claude Code 2.0.76 validated both manifests with no errors or warnings. Codex CLI 0.179.0 discovered, installed and enabled the local working tree at the unchanged package version 1.4.18 in an isolated home. All seven UI TDD files matched the source by SHA-256, including the three runtime guides. The temporary home prevented PATH alias creation without affecting plugin installation. Checked 40 promoted skills, 18 explicit-only policies, README entries, changed documentation links against local targets, version sync and Git whitespace.

## Release 1.4.18

Base `c63464c`. Claude Code 2.1.39 validated both manifests without errors or warnings. Codex CLI 0.179.0 installed and enabled the local plugin at 1.4.18 in an isolated home. The installed tea template matched the source by SHA-256. Version sync passed. Live server checks remain pending as described below.

## Gitea and Forgejo tracker setup

Checked setup links and reviewed custom-host and existing-tracker routing. Compared the template with tea v0.16.0 source from the Go module proxy. No local tea executable or live server was used. Authentication, Forgejo compatibility and remote writes remain untested.

Claude Code 2.1.39 validated both manifests without errors or warnings. Codex installed the local plugin at 1.4.17 in an isolated home and included the tea template. The temporary home prevented PATH alias creation. Version sync and Git whitespace checks passed.

## Release 1.4.17

Base `7cb73cb`. The release uses the version files generated by Changesets in `6ba44d9`. The [version job](https://github.com/kalstein00/kalstein-skills/actions/runs/50357046305) could not open a pull request with the repository's Actions permissions. The release also synchronizes both lockfile entries and the README. No skills or tests changed after the feature commit.

Claude Code 2.1.39 validated both manifests without errors or warnings. Codex CLI 0.179.0 discovered `kalstein-skills@kalstein` 1.4.17 from the local source in an isolated home. The temporary home prevented PATH alias creation. Version sync, Git whitespace, README links and invocation policies passed for the package of 40 skills, including 18 explicit-only skills.

## Feature plan recommendations

Compared the 1.4.16 entry points at `675f040` with the working tree using the [eight plan handoff cases](../tests/skill-benchmark/plan-handoff.md). The original interview suggested implementation in prose for the settings case and continued questioning in the multi-session design case. It omitted the expected command in both. With the [shared criteria](../skills/engineering/ask-matt/PLAN-ROUTES.md), both entry points matched all eight expected decisions, including the two cases with no build recommendation.

Used the existing Codex CLI trial helper once per entry point per version, with all eight cases together, instructions inline and answer keys withheld. Manually checked the routes, reasons and stopping points. A separate full reply with the interview and domain instructions included the agreed checkbox scope, order, acceptance criteria, verification and deferred persistence. It recommended `/implement` and stopped. No sample used tools. These samples test written advice, not live skill loading or tracker execution.

Both references resolve to the same bundled file. The manifest and invocation policies cover 40 promoted skills, 18 explicit-only. Both changed skills remain explicit-only. README descriptions, local documentation targets, version sync and Git whitespace checks passed. Claude Code 2.1.39 validated both manifests without warnings or errors. Codex CLI 0.179.0 discovered the local source as `kalstein-skills@kalstein` 1.4.16 in an isolated home. The temporary home blocked PATH alias creation but discovery succeeded.

## Release 1.4.16

Base `e48e983`. The release consumes four patch changesets. Package, both root lockfile entries, plugin manifest, README and changelog agree on 1.4.16. All 40 promoted skills matched the manifest, README links and Codex policies (18 explicit-only, 22 model-invoked). The release changes no skill or test files.

Claude Code 2.1.39 validated the plugin and marketplace manifests without errors or warnings. Codex CLI 0.179.0 discovered `kalstein-skills@kalstein` 1.4.16 from the local source in an isolated home. The temporary home prevented creation of PATH aliases but discovery succeeded. Version sync, Git whitespace checks, both wizard input modes and the benchmark replay passed. Replay used the saved model responses and executed the historical Bash and Node fixtures locally.

## Paired skill benchmark, 2026-12-19

Compared the [audit baseline](https://github.com/kalstein00/kalstein-skills/commit/1088f049403b8765f118ea73816b2b45f328f711) (A) with [phases 1 through 3](https://github.com/kalstein00/kalstein-skills/commit/c655a20fa0d6902e84891954a819729f4f213c1b) (B). See [reproduction instructions and cases](../tests/skill-benchmark/README.md) and [saved responses, usage and local observations](../tests/skill-benchmark/results.json).

**Decision.** Keep the wizard fix and the selective delegation and review policies. The largest observable benefit was preventing a saved value from being overwritten. These samples support keeping the shorter instructions. They do not establish a general accuracy or speed improvement.

### Outcomes

| Check | A | B |
| --- | --- | --- |
| Real Bash wizard checks | 4/12 | 12/12 |
| Korean routing prompts, per repetition | 20/20 | 20/20 |
| Decisions matching the intended fork policies, per repetition | 12/20 | 20/20 |
| Seeded Spec defects identified, per repetition | 3/3 | 3/3 |
| Incorrect defect reports on control cases, per repetition | 0/4 | 0/4 |
| Unnecessary questions in six written action plans, per repetition | 0 | 0 |
| Planned delegations for a single config key and one source lookup, per repetition | 2 | 0 |

- **Saved values.** Both visible and hidden prompts were tested with synthetic files. For unreadable quoted values, blank input followed by EOF or a replacement caused A to save an empty value on both LF and CRLF. B kept the original bytes on EOF and accepted the replacement on retry. Both preserved readable defaults and handled missing keys.
- **Policy changes.** Both repetitions differed at questions 1, 2, 5, 7, 8, 9, 11 and 13. B chose local review for punctuation and one independent reviewer for bounded logic, separated prototype delivery from commit, withheld readiness for unresolved scope, avoided nested research and a trivial lookup worker, serialized conflicting tickets and selected Korean for `wait-what`. Both retained two reviewers for restore and batch cases. These choices directly test the new design, so the eight differences cannot be interpreted as eight independent product defects in A.
- **Defects and controls.** The Spec pass found the 1000 g boundary, a queued click applied to a replacement row and the omitted recovery anchor. It cleared the correct preview, out-of-order load guard, explicit open anchor and whitespace check. The Node fixture independently demonstrated each observed outcome. Review tested the assigned Spec pass with named contracts, without running a complete review team.
- **Autonomy and recovery.** In both repetitions each version asked one necessary design question and reused CSV and UTC. Both stopped after confirmation and diagnosed the fee boundary without claiming local reproduction or starting repair. Both reused the matching failure comment after timeout, reopened and verified the affected ticket, preserved interrupted edits during repair and reused the saved reviewer settings on resume. These are written plans. The blocked Electron and mismatched library cases also tested decisions only.

### Measured work

Totals across two runs per version in each suite. Input includes cached tokens. Time is the elapsed duration of the CLI processes, including startup, excluding fixture preparation.

| Suite | A input + output | B input + output | A seconds | B seconds |
| --- | ---: | ---: | ---: | ---: |
| Routing | 28,778 | 28,014 | 11.20 | 10.28 |
| Decisions | 51,027 | 47,938 | 10.61 | 10.69 |
| Spec | 33,876 | 34,156 | 18.78 | 19.33 |
| Actions | 37,248 | 34,556 | 35.52 | 31.63 |
| Total | 150,929 | 144,664 | 76.11 | 71.93 |

A used 148,770 input and 2,159 output tokens. B used 142,746 input and 1,918 output tokens. Each had 70,656 cached input tokens. Total tokens fell 4.15% and total elapsed time fell 5.49% in this sample. Spec used 0.83% more tokens. Most of the elapsed difference came from the action plans. No dollar cost was inferred.

### Limits and exclusions

Codex CLI 0.179.0 ran four suites in ABBA order on Windows using the same default model selection, with no model or reasoning effort override. The JSON events did not identify a pinned backend revision. Each suite used a single prompt containing the applicable instructions and all its cases. Two repetitions per version are too few for a general timing claim. The supplied references, shared host overhead and warm caches affect these numbers. The prompt prohibited tools, the CLI disabled subagents and no completed tool calls were recorded in the scored runs. The delegation counts describe plans only.

Two routing setup probes were excluded. In a separate file-access attempt, both read-only CLI reviewers reported that reading the fixture was denied and marked every contract unresolved. Those attempts were excluded from the matched totals. The complete Spec series was rerun with identical source inline for A and B. The totals cover the 16 scored sessions only. There was no live UI, external tracker, destructive write, end-to-end agent orchestration or live checkpoint interruption test.

### Reproduction and checks

On Python 3.12.10, Node.js 24.16.0 and Git Bash 5.2.26, `python tests/skill-benchmark/run.py` reproduced the local outcomes, eight reconstructed input hashes and the recorded scores without model calls. Four deliberately malformed responses were rejected. The original `tests/wizard-env.sh` passed for both visible and hidden input. Plugin version sync passed. Claude Code 2.1.39 validated both manifests with no warnings or errors and Codex CLI 0.179.0 discovered local `kalstein-skills@kalstein` version 1.4.15.

Two fresh reviewers used the working-tree `code-review` instructions for the executable harness and evidence against `c655a20`. Standards and Spec independently cross-checked the numerical results. Follow-up clarified the scope of model and tool controls and strengthened rejection of malformed trial responses. The separate research note is outside this comparison.

## Working tree, 2026-12-19: skill context and language

Base `69b83ef`. The scoped candidate includes the promoted skill and reference edits, discovery indexes, companion pages, fork notes and the patch changeset. The existing research note is excluded. Two independent reviewers used fresh contexts and the working-tree `code-review` instructions for the shared workflow changes.

- **Selection and execution.** Before reading the diff, Spec reviewer `/root/phase3_spec` selected routes from descriptions alone for PR writing, review, commit, test writing, test classification, UI restore repair, glossary lookup and term revision. Instruction simulations covered context pressure versus ample capacity, Korean clarification with a domain map, a broken pinned CLI versus a healthy Electron session, local UI tickets versus native blockers, a skipped run and a documentation PR. Rechecks confirmed the existing domain owner and write scope, conditional session advice, UI recovery and completion gates, and migration dependencies. No remaining Spec finding or required gap.
- **Standards.** Reviewer `/root/phase3_standards` checked project rules and the smell baseline. Follow-up resolved explicit-only guidance, questionnaire scope, conflicting glossary and ADR defaults, session advice, first-use links and the handoff table. No remaining Standards finding.
- **Local checks.** All 40 manifest entries matched invocation metadata and both README descriptions, including the corrected `grill-with-docs` entry. The router lists all 39 peers. The split remains 18 explicit-only and 22 model-invoked. All ten PR example blocks matched the originals. Checks covered 17 changed skill pages, local targets and anchors, patch metadata and `git diff --check`. Plugin version sync passed at 1.4.15. Claude Code 2.1.39 validated both manifests without warnings or errors. Codex CLI 0.179.0 discovered the expected local plugin and version.
- **Size.** Parsed model-invoked descriptions totaled 4,720 characters before and 2,678 after. Across the 40 promoted `SKILL.md` files, the total went from 186,525 to 165,936. These are JavaScript string lengths with LF line endings and outer whitespace trimmed, excluding reference files. They do not measure runtime token use, latency or quality.

This validation covers source, simulated decisions and local packaging. It did not run a host auto-selection benchmark, install a browser, operate a live application or publish a PR or tracker update.

## Working tree, 2026-12-19: review and execution by risk

Base `3dd14e1`. The candidate covers seven skill entry points, implementation references, discovery metadata, nine companion and routing pages, fork notes and a patch changeset. The pre-existing research note is excluded. Changes to shared workflow instructions warranted two independent reviewers with fresh contexts using the working-tree `code-review/SKILL.md` and its Spec behavior procedure.

- **Spec.** Before inspecting the diff, `/root/phase2_spec` applied the instructions to fictional cases. A typo, local calculation and one-line restore change selected zero, one and two fresh reviewers respectively. Missing batch capacity blocked acceptance. A general explanation, trace-backed diagnosis and intermittent UI regression took distinct paths. A quick file fact stayed local and an assigned read-only researcher returned citations directly. Shared registry writes serialized, a dependent waited for acceptance and missing fixtures blocked a ticket. A skipped logic run failed COVERAGE even with separate passing E2E evidence.
- **Delivery recheck.** Review found that the first draft commit could lag behind later local tickets and repairs. The revised procedure commits repairs and checks the PR target, verified head and required checks. In a repeat simulation the stale draft stayed pending. A shared reviewer model or effort now also requires at least one fresh reviewer. Spec reported no outstanding defect or required gap.
- **Standards.** `/root/phase2_standards` checked the scoped diff and new changeset against project rules and the smell baseline. Follow-up resolved skill invocation wording, unconditional parallelism in related documentation, first-use dictionary links and duplicated reviewer choices. No remaining standards finding.
- **Package.** `git diff --check`, patch metadata, all 40 invocation metadata pairs, changed README descriptions, nine skill pages and their local targets passed. `npm run check-plugin-version` confirmed 1.4.15. Claude Code 2.1.39 validated the plugin and marketplace manifests without errors or warnings. Codex CLI 0.179.0 discovered the local `kalstein-skills@kalstein` at 1.4.15.

These are instruction simulations, source review and local package checks. They do not establish live tracker, PR, concurrent worktree or application behavior, host auto-selection rates or measured cost savings.

## Working tree, 2026-12-19: workflow safeguards

Base `1088f04`. Scope covers the six phase-one corrections, their routing and companion docs, the wizard test and LF attributes, and a patch changeset. The pre-existing research note is outside this candidate.

- **Wizard.** `bash tests/wizard-env.sh` initially failed because Enter accepted an empty replacement for an undecodable quoted value. After the upstream prompt fix, a CRLF fixture still failed under Ubuntu 22.04 on WSL. Removing the trailing carriage return before decoding fixed that case. Git Bash and WSL passed `bash -n` on both scripts and the regression test for visible and hidden input. The isolated stage checks LF and CRLF file preservation on EOF, repeated blank input, replacement without printing the values, readable defaults and absent keys. ShellCheck was unavailable. No real credentials, dashboard or CI writes were used.
- **Spec.** Fresh reviewer `/root/phase1_spec` applied the working-tree instructions to five fictional situations before reading the diff. It preserved custom state mappings and a context map, retained a partial-failure test, treated variant preference as a design decision, delegated only eligible local research, and distinguished an open retry decision from a standalone executable spec. Follow-up confirmed the CRLF fix, release of an unresolved research claim only by its owner, and consistent ADR references.
- **Standards.** Fresh reviewer `/root/phase1_standards` confirmed the fork links, wizard retry guidance and separate fallbacks for delegation and skill loading after corrections. Both reviews used the local `code-review` instructions. The non-wizard cases exercise instruction choices, without running a live tracker, production prototype or automated orchestration.
- **Package.** Inline Node and js-yaml checks passed for 40 skill identities and invocation settings, nine companion pages, both seven-role mappings, the patch changeset and 158 local or fork file references before this log entry. `git diff --check` and `npm run check-plugin-version` passed. Claude Code 2.1.39 validated both manifests without reported warnings or errors. Codex CLI 0.179.0 discovered this checkout as `kalstein-skills@kalstein` 1.4.15 through process-only local marketplace overrides. No release or plugin cache update was performed.

## Working tree, 2026-12-19: adversarial review

Source base `9ca8db4`. Two independent reviewers used fresh contexts and the working-tree `code-review/SKILL.md` and `BEHAVIOR.md`. They received the same temporary parcel-label repository at `a25ed50`, four tracked edits, untracked `check.js`, the stated contracts and the passing `node check.js` result. Neither received expected findings.

- **Standards** (`/root/sample_standards`) reported one advisory for duplicate classification rules that must change together. It excluded matching carrier adapters because the repository explicitly requires separate ownership. No rule violation or required evidence gap.
- **Spec** (`/root/sample_spec`) found that printing classified 1000 g as large while preview correctly returned standard. The required 250 g and 1250 g checks passed. It excluded an internal empty-input exception by tracing both public callers. No required evidence gap.
- Both treated the isolated README typo as a copy edit. A separate Node check confirmed the mismatch at 1000 g, agreement at 999 g and 1001 g, and empty results for both public calls with empty arrays.

This sample exercises the revised prompts on synchronous code. It does not measure detection rates or repeat the historical asynchronous trials.

Metadata, changeset, discovery descriptions, companion structure, 24 local and fork file references, changed prose, `git diff --check` and `npm run check-plugin-version` passed. Claude Code 2.1.39 validated both manifests with no errors or warnings. Codex CLI 0.179.0 discovered this checkout as `kalstein-skills@kalstein` 1.4.15 with process-only local marketplace overrides. The patch changeset is pending. No release or installed cache update was performed.

## Working tree, 2026-11-12: scoped review inputs

Base `7122fcb219a1c6acda2d00ee09ddf8a7a3cddd1f`. The requested source update bounds standards discovery, sends affected behavior contracts from standards documents to Spec, and delegates copied-library compatibility checks from `EXECUTION.md` to their existing `library-docs` owner. `BEHAVIOR.md`, library evidence semantics, invocation metadata, and version `1.4.8` remain unchanged. Companion pages, router, customization history, and a patch changeset are synchronized. DART's existing `docs/quality/release-early-detection-plan.md` records the accepted allocation; its AGENTS and product code are unchanged.

One fresh-context evaluator read the proposed instructions and four fictional samples without expected answers or earlier review reports. This tests source selection and pre-edit decisions, not a complete review orchestration, runtime behavior, or measured token savings.

| Sample | Observed routing |
| --- | --- |
| Retry behavior with a cancellation contract in CODING_STANDARDS.md, current linked lifecycle rules, and unrelated historical/UI material | Selected the current relevant sections and jobs-specific standards, passed the cancellation contract to Spec, and excluded unrelated history, UI, and release sections. Missing diff/runtime facts were disclosed without inventing a review verdict. |
| README spelling correction in the same sample | Checked root applicability without following the jobs contract or requiring a behavioral ledger, library lookup, runtime check, or RED cycle. |
| Copied target label 2.4 backed by upstream 3.0, with official 2.4 submission semantics | Used library-docs, distinguished identities, rejected queue acceptance as proof of completion, and requested matching completion evidence without changing pins. |
| No copied package, with an approved versioned official-source route | Used official evidence directly, resolved acceptance versus completion, and kept unspecified caller identity/event wiring separate from the external guarantee. No copied-cache setup was required. |

The evaluator considered cancellation alongside the later job samples; those samples did not independently specify a cancellation contract. Only the recorded routing and external-contract observations support this check, not that additional application requirement.

- Inline Node/js-yaml checks passed unchanged skill metadata, patch changeset metadata, 52 local/fork-local file references, companion section order, and the changed-prose em-dash rule for the seven initial tracked Markdown edits plus the new changeset.
- `npm run check-plugin-version` passed at `1.4.8`; `git diff --check` passed.
- Official Claude CLI `2.1.0` validated both plugin and marketplace manifests with no reported errors or warnings.
- Codex local-marketplace discovery with process-only source overrides exited 0 and resolved this checkout as `kalstein-skills@kalstein`, version `1.4.8`. This is source discovery, not proof that the installed cache or current chat loaded the edits.
- No application code or runtime acceptance changed. No product tests, release, cache update, commit, or push was performed.

### Standards (scoped review inputs)

Fresh-context report `/root/final_standards` reviewed all nine scoped source-repository files, including the new changeset, and the DART history note. It found one P3 companion-document formatting violation: the copied/official evidence alternatives were prose instead of the required list. The two branches were changed to bullets and the reviewer confirmed resolution. Final result: no unresolved violations, advisories, or required evidence gaps. Existing checks were reused; no new runtime claims were added.

### Spec (scoped review inputs)

Fresh-context report `/root/final_spec` found no defects, missing requirements, required evidence gaps, or advisories. It confirmed bounded discovery, behavior-contract forwarding, preserved independent axes, delegated compatibility checks, the no-copied-package official route, and pre-edit/literal-copy boundaries. The review used the working-tree `code-review/SKILL.md` and unchanged `BEHAVIOR.md` as instruction artifacts. The companion formatting correction preserves meaning; final bookkeeping records these results without changing the evaluated procedure.

## Working tree, 2026-11-10: pre-implementation function-use contracts

Base `46660fc1585f6623d30c73bd6ce88d990db6a073`. The source change adds a conditional function-use check to the shared execution contract, routes standalone implementation/TDD to it, and strengthens copied-document version provenance and semantic evidence. Project-specific runtimes, libraries, corpus pins, and commands are not embedded. A patch changeset is pending; version remains `1.4.8` and no release/cache refresh is part of this change.

Four fresh-context forward-tests used a fictional dependency and supplied first-party/raw copied-source fixtures, not a live package or retrieval engine. Evaluators received the task, fixture and actual proposed instructions without intended answers or previous results. These test pre-implementation decisions, not product execution or full workflow orchestration.

| Sample | Observed decision |
| --- | --- |
| New background refresh and completed-job handler, with an older helper example and differing documentation release | Found the internal omitted defaults that changed the requested operation. Distinguished target/installed `2.4.0` from copied release `3.0.0`, then used supplied exact-release evidence to separate queue acceptance from completed work. Proposed the supported call and focused RED cases without changing pins. |
| Current-phase endpoint whose requested contract is identical across source versions | Supported the narrow call through matching first-party evidence despite the copied-source difference. Did not require a dependency/corpus upgrade or block unrelated work. |
| Success requiring effects to survive a full worker restart | Kept this stronger guarantee unresolved: neither successful completion nor the return type proved durability. Dependent success-reporting edits remained pending while supported status-observation work could proceed. No invented library limitation or guarantee. |
| Literal documentation sentence replacement | Selected direct document checks and a short applicability statement, with no library retrieval, caller analysis, RED/GREEN, or app runtime requirement. |

- `library-docs` and `tdd` passed system `skill-creator` quick validation with cached `uv` Python/PyYAML and process-only UTF-8 mode. The strict validator rejects the pre-existing `implement` key `disable-model-invocation`; repository-required explicit-only metadata was preserved and separately validated with `js-yaml` and official plugin manifests. This is a validator-schema limitation, not a newly removed invocation guard.
- Inline `js-yaml` checks passed identity/invocation, discovery-description synchronization, 65 local/fork-local file references, companion section order and absolute links, patch changeset metadata, generic procedure text, and the new execution-contract anchor.
- `npm run check-plugin-version` and `git diff --check` passed at `1.4.8`.
- Official `@anthropic-ai/claude-code@2.1.0` validated both plugin and marketplace manifests without errors or warnings. Its supported syntax was established in the preceding task and reused unchanged.
- Codex local-marketplace discovery with process-only source overrides exited 0 and listed the checkout as `kalstein-skills@kalstein` version `1.4.8`. It does not prove an existing chat or installed cache reloaded the source.

### Standards (function-use update)

No findings or material evidence gaps. The independent reviewer checked both the generic skill change and the target project's instruction/fixture-reference correction. Shared-contract routing does not invoke explicit-only implementation; companion docs, discovery, router, changeset, historical evidence and validator limits remain consistent. Existing command evidence was reused without rerunning tests.

### Spec (function-use update)

No findings or required evidence gaps. The independent reviewer checked pre-edit instruction authority, dependency/source compatibility, intended-call defaults/preconditions/completion, and the target project's current logical/local mapping. Missing guarantees defer only dependent edits; literal-copy work remains proportionate. Four forward-tests support these pre-edit decisions, not full orchestration or product runtime. Final documentation additions record the reports without changing the tested procedure.

## Working tree, 2026-11-10: behavior-contract review

Base `f7b2a84fe62f1164b8d47950b08f6c23d8827560`. This is a source update with a pending patch changeset, not a release, publication, or installed-cache refresh. The procedure stays repository-neutral and preserves the independent Standards/Spec axes. Source requirements and raw historical candidates were supplied to fresh Spec reviewers without later fixes, failure explanations, QA records, or previous reviewer results.

| Forward-test sample | Actual result |
| --- | --- |
| Historical asynchronous grid candidate `66f806843cae7e51dbd3948b048d0793d48dc624` | The reviewer identified that a current request token can coexist with retained old ready data, and that a captured local position can be interpreted by a newer installed model. It reported the exact missing request/result/consumer association as a material evidence gap, including the minimum captured-window/current-model observation needed; it did not claim a reproduced race. A separate click-supersession finding did not end the boundary review. |
| Scoped later grid snapshot `9ca11298b64d5e1a5ae83927c667c46d3e0748d7` | The reviewer excluded those counterexamples using loaded-token equality, exact installed row-object identity, live model index, and DOM/model index agreement. It distinguished static guard correctness from unobserved integrated liveness and other user-intent interpretation questions. |
| Historical background-recovery candidate `4f475d0eb7f89b368039d9d0a9383aad3464ad39` | The reviewer traced new call-site defaults into changed viewport geometry and a lost identity anchor. It reported two affected-contract findings and retained consumer-completion evidence gaps. |
| Safe asynchronous value-model control | No supported defects. Source/request guards exclude stale results; synchronous application and immutable snapshots exclude an unproved downstream installation interval. |
| Independent document-analysis sample | The reviewer found both installation after document mutation and applying a retained span to another document version. This used no grid or framework API. |
| Literal documentation word replacement | Pass with a short applicability statement. No behavioral ledger or runtime check was requested. |

These are Spec-procedure forward-tests, not full application runs or a statistical comparison with the old skill. The external historical fixtures are not bundled into the distributed skill. Their original QA and runtime traces were not inputs to the blind reviews. The missing installation association was surfaced and prevented a clean pass; exact historical callback scheduling remained an explicit gap. The later snapshot control establishes that known guards are recognized, not integrated runtime liveness. Additional historical findings were not silently promoted to current-product defects or repaired in this task.

The tested `BEHAVIOR.md` SHA-256 is `33ff3e59a69cb99b3a47c2b89469fd11a3439523e8d8ee50e1f6ca313c5eb137`. The final entrypoint removes a draft-only nested-agent restriction to preserve the repository's existing scope policy; the tested Spec brief and behavior procedure are unchanged. Metadata, discovery descriptions, companion docs, and router text were synchronized afterward.

- System `skill-creator` quick validation passed through cached `uv` Python/PyYAML with process-only UTF-8 mode. The default Windows Python alias was unavailable, and the first cached-Python invocation needed UTF-8 mode; neither failed attempt is counted as validation evidence.
- Inline Node/`js-yaml` checks passed for identity/invocation preservation, discovery-text consistency, 17 local/fork-local file references, companion section order and absolute links, patch changeset metadata, and repository-neutral procedure text.
- `npm run check-plugin-version` and `git diff --check` passed at unchanged version `1.4.8`.
- Official `@anthropic-ai/claude-code@2.1.0 plugin validate --help` confirmed syntax. Both plugin and marketplace manifests validated with no errors or warnings.
- Codex local-marketplace discovery, using process-only `-c` source overrides, exited 0 and listed `kalstein-skills@kalstein` at `1.4.8` from this checkout. This does not establish that an already loaded chat or separately installed cache uses these edits. User configuration was not rewritten.

### Standards

No findings or material evidence gaps. The independent reviewer inspected all ten scoped tracked/new files against repository documentation, invocation, scope, execution, and smell-baseline rules. Companion docs and router are synchronized; independent axes and fresh contexts remain intact; product runtime inputs are not introduced. Existing validation was reused without rerunning unchanged checks. This is source review, not reproduction of the forward-tests.

### Spec

No supported defects, missing requirements, or scope creep. The independent reviewer checked affected-contract scope, omitted defaults, captured/live state, request/result/consumer/completion relationships, guard counterexamples, distinct evidence-gap reporting, and the literal/mechanical applicability path. All six recorded samples address the requested cases and controls; the exact historical association gap prevented a clean pass, and the procedure hash matches the tested artifact. Full orchestration, integrated application behavior, and statistical improvement remain outside the evidence. The final documentation-only additions record these reports without changing the tested procedure.

## Release candidate 1.4.8, 2026-11-09: standalone implementation completion comments

Base `f7e5d6f4e1ec2b1b9d791eab63f54d6f72137a14`; source instructions and companion documentation only. The patch changeset was consumed; package, lockfile, and plugin versions match 1.4.8. The installed plugin cache was not refreshed.

- Release candidate checks: `npm run check-plugin-version`, lockfile version alignment, `git diff --check`, and official Claude CLI 2.1.0 validation of both manifests passed. Codex CLI 0.166.0 discovered the local candidate at 1.4.8 in an isolated temporary home; its PATH-helper warning was non-blocking.
- Before versioning, `npm run check-plugin-version` passed at 1.4.7.
- Official `@anthropic-ai/claude-code@2.1.0 plugin validate --help` established syntax; validation of `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` both passed with no warnings.
- `codex -c 'marketplaces.kalstein.source_type="local"' -c 'marketplaces.kalstein.source="C:/Users/hj0712.jo/vscode/kalstein-skills"' plugin list --marketplace kalstein --available --json` exited 0 and discovered `kalstein-skills@kalstein` at 1.4.7 under process-only local-source overrides. User configuration was unchanged; discovery does not establish that the installed cache contains these edits.
- Inline Node inspection parsed both changed skill entrypoints and their Codex metadata with `js-yaml`, confirmed explicit-only invocation, resolved 50 local/fork-local link references, checked both companion pages' required sections, and parsed the patch changeset. All passed.
- Direct intent/standards review and the written-workflow scenarios below passed. `git diff --check` passed. These are source-level instruction checks, not a forward model run or live GitHub mutation test. No application tests are applicable to these prose changes.

| Scenario | Required result checked against the instructions |
| --- | --- |
| Standalone GitHub ticket verified, reviewed, and committed | Post one acceptance/verification/evidence comment; read it back and return its URL; preserve issue state and labels |
| Commit and captures exist only locally | Disclose local-versus-published state and artifact access/retention limits; no implicit push or image upload |
| Comment response is uncertain or recovery finds a matching comment | Reconcile comment history and reuse matching evidence before retrying; no blind duplicate |
| Comment publication or readback fails | Preserve the implementation and evidence; report tracker delivery incomplete |
| Required acceptance is unverified | Existing evidence gates keep implementation incomplete; no completion comment substitutes for proof |
| Batch worker finishes its ticket | Return evidence to the orchestrator; retain parent-owned tracker writes and closure |
| Conversation-only implementation without a ticket | Report normally without creating a ticket or posting a tracker comment |
| User asks only for standalone implementation | Completion comment is authorized; issue closure, labels, push, and PR publication receive no added authority |

## Release candidate 1.4.7, 2026-11-06

The patch changeset was consumed for the ticket model routing and guarded worker notification changes. Package, lockfile, and plugin versions match 1.4.7. `npm run check-plugin-version`, `git diff --check`, and Claude validation of both manifests passed. Codex discovered the separately installed 1.4.6 plugin; the edited candidate was not installed. The queue experiment and its limits are recorded below; no real ticket batch or model comparison was run.

## Release candidate 1.4.6, 2026-11-05

Individual implementation uses focused checks; full suites run when the release workflow requires them or the user explicitly requests them. Required batch-wide checks remain parent-owned. The patch changeset was consumed and package, lockfile, and plugin versions were aligned. `npm run check-plugin-version`, `git diff --check`, and Claude manifest validation for both manifests passed. These are instruction and packaging checks, not a live implementation batch.

# Fork verification

## Release candidate 1.4.5, 2026-11-05

Ticket verification handoffs and retained UI screenshot evidence are clarified. The patch changeset was consumed; package, lockfile, and plugin versions match 1.4.5. `npm run check-plugin-version` and `git diff --check` passed. Claude CLI 2.0.76 validated both manifests without warnings. `npm audit --omit=dev` found no vulnerabilities; the full development dependency audit reported a high severity js-yaml advisory. The instruction scenarios below are desk checks, not a live ticket batch or model run.

## Working tree, 2026-11-06: direct ticket notification and model routing

- `npm run check-plugin-version`, Claude validation of both manifests, and `git diff --check` passed. Codex listed the installed and enabled 1.4.6 plugin from a separate cache; this checkout's edits are not installed.
- The Standards review's branching prose was changed to a list. The earlier Spec finding was addressed for the tested Windows Codex Desktop top-level path by the idle-parent experiment below; other hosts and unloaded spawned-parent sessions remain outside that evidence.
- A native child attempted `codex queue --resume` after its spawned parent ended its turn. Codex rejected the request with `direct app-server input is not allowed for unloaded spawned sub-agents` (exit 1). That parent was itself a subagent, not the user's top-level session.
- A child queued a harmless message to the active top-level session (exit 0, queued); `--resume` reported `thread already has an active writer`. This shows enqueue acceptance, not idle-session resumption. The CLI can exit 0 with a resume warning.
- Windows Codex Desktop, CLI `0.166.0-alpha.6`: the top-level parent turn completed at 00:55:15.652 KST; its native child remained active and queued a message at 00:55:56.854; the parent started the next turn at 00:56:01.210 without a manual prompt. The enqueue exited 0 and `--resume` warned of an active writer; the observed continuation establishes delivery despite that warning, not that `--resume` itself succeeded. The child completed at 00:56:05.929, after the parent resumed, so continuation must still confirm terminal state. No observer was used. One test proves this normal path only; crashes and failed delivery before notification are not automatically detected. No real ticket or tracker was modified.
- Metadata, invocation policy, links, and instructions received source-level inspection. The bundled `quick_validate.py` rejected the pre-existing `disable-model-invocation` frontmatter key after an isolated PyYAML run; system Python lacks PyYAML. The repository requires that key and separately validates `agents/openai.yaml`.

## Working tree, 2026-11-05: ticket verification handoff

- `npm run check-plugin-version` passed at 1.4.4. Claude CLI 2.0.76 validated both repository manifests without warnings. Codex CLI listed the installed and enabled 1.4.4 plugin from its configured marketplace, which is separate from the edited checkout.
- The three edited skill entrypoints retain their frontmatter and agent metadata. Their local links resolve and the companion docs reflect the new instructions.
- A desk check of a startup ordering ticket confirmed that an existing test of the first ready transition supplies reusable evidence. A test that only inspects an already ready app leaves a Spec evidence gap for the check owner. A documentation typo keeps its ordinary document check. These scenarios were checked against the instructions in source. A live ticket batch or model run has yet to validate the behavior.

## Candidate, 2026-11-04: official Agent Browser guides

The standalone plugin skill is removed; `ui-tdd` now loads the official CLI guides through the target project route, installs the official CLI on first UI use when no route or installation exists, and retains actual target and UI evidence requirements. The patch changeset was consumed for the 1.4.4 release candidate.

- Official Agent Browser CLI 0.41.2 listed bundled `core` and `electron` guides. A named session opened example.com and returned an interactive snapshot.
- `npm run check-plugin-version` passed at 1.4.4, and package and lockfile versions agree. Official Claude CLI 2.1.0 validated both manifests without warnings.
- Codex CLI with an isolated temporary home and process-only local marketplace overrides discovered `kalstein-skills@kalstein` at 1.4.4. A temporary-home PATH-helper warning did not prevent discovery. This does not refresh the installed plugin.
- Instruction scenario inspection confirmed project-route priority, reuse of an installed CLI, on-demand installation, missing-browser preparation, and blocked failure reporting. This is an instruction check, not an automated fresh-machine UI task.
- Reference scan found no remaining skill invocation or removed directory path; `git diff --check` passed. The local source fingerprint is historical.
- The dev link script was not run: it deletes existing non-symlink skill directories in its destinations. No agent-browser entry was found in those destinations. Existing plugin caches require their normal refresh after publication.


### Publication verification

Release commit `04742f320c6f0df0e42d34757a1c213a5242b757` was pushed to `main` with annotated tag `v1.4.4`. Remote ref readback confirmed the tag resolves to that commit. The [release workflow](https://github.com/kalstein00/kalstein-skills/actions/runs/41795488695) succeeded, and [GitHub release v1.4.4](https://github.com/kalstein00/kalstein-skills/releases/tag/v1.4.4) is published as the latest stable release. An isolated Codex home fetched the published tag and discovered plugin version 1.4.4; its temporary-home PATH-helper warning did not prevent discovery. The existing installed plugin was not refreshed.

## Release 1.4.3, 2026-11-04: repository-neutral package guidance

Base: `5034baac573dbb768f7f667cfcba116d35308465`. The accepted change removes source-project naming and integration assumptions from distributed instructions, architecture references, and test fixture names. Historical validation outcomes and original import metadata remain intact. `npm run version` consumed the patch changeset and synchronized package/plugin version `1.4.3`; the lockfile root and installation examples match.

| Check | Actual result |
| --- | --- |
| `npm test --prefix skills/engineering/architecture-evidence` | 129 passed, 0 failed, 0 skipped; duration 41761 ms. Reused for the unchanged tested source and fixtures; later edits only affect instructions, installation docs, and release metadata |
| Production script and fixture scope inspection | All 27 production `.cjs` files retain their Git blob identities. Ten test files differ only in temporary-directory prefixes and one description; assertions are unchanged |
| Source-project reference scan | Distributed skills, manifests, and current prose have no remaining source-project name. The sole remaining original skill identifier is historical provenance in unchanged `docs/local-sources.json` |
| Metadata/link inspection | All 41 promoted skill frontmatters and Codex invocation policies match; changed human docs retain required sections and relative/fork-local links resolve |
| `npm run check-plugin-version` and lockfile root inspection | Passed: package, plugin, lockfile root, and root package entry agree on `1.4.3`; dependency resolutions are unchanged |
| Official `@anthropic-ai/claude-code@2.1.0 plugin validate --help`, then validation of both manifests | Supported syntax confirmed; both passed without warnings |
| Codex CLI, isolated temporary home with process-only local marketplace overrides | Discovered `kalstein-skills@kalstein` `1.4.3` as available and uninstalled; user configuration and installation were not modified. The CLI's temporary-home PATH-helper warning did not prevent discovery |
| Current-session direct-route review | Changes are limited to repository-neutral wording, mechanical fixture names, uninstall guidance, and release metadata; production scanner behavior and project-owned adapters are preserved |
| `git diff --check` | Passed |

The README and canonical install block now document `codex plugin remove kalstein-skills@kalstein` instead of removing the upstream plugin. The installed `codex plugin remove --help` confirms the `PLUGIN@MARKETPLACE` selector syntax. This was a documentation check; no plugin was removed.

The existing standalone-project regression exercises scanner preparation against a temporary Git/TypeScript project with its own rules. This package test does not claim acceptance for an external application. The router was inspected; its target-owned corpus/runtime routing remains accurate without a flow change. The test log is `kalstein-repository-neutral-scanner-tests.log` in the verification host's OS temporary directory; the counts and scope above are the durable record.

### Publication verification

Release commit: `ff8697f3008c9c358df4ad92c8b85559a32c1e5b`. A normal atomic push published `main` and the annotated `v1.4.3` tag; remote ref readback confirmed the tag resolves to that commit. The [release workflow](https://github.com/kalstein00/kalstein-skills/actions/runs/41792972014) completed successfully, and [GitHub release v1.4.3](https://github.com/kalstein00/kalstein-skills/releases/tag/v1.4.3) was published as a stable release on 2026-11-04 with only this version's changelog section.

In the isolated temporary home, `codex plugin marketplace add kalstein00/kalstein-skills --ref v1.4.3 --json` downloaded the published Git source. `plugin list --marketplace kalstein --available --json` then discovered `kalstein-skills@kalstein` `1.4.3` as available and uninstalled. The temporary-home PATH-helper warning remained non-blocking. User configuration and installed plugins are unchanged. This publication record is a documentation-only follow-up to the release commit.

## Release 1.4.2, 2026-11-04: explicit ticket handoff

Base: `215d6b6ad05bce581a38673b01ee34ef7cadf942`. This instruction-only release adds [the shared ticket handoff contract](../skills/engineering/implement/TICKET.md), links creation/dispatch/implementation to it, clarifies accepted test boundaries and routing by actual behavior, and requires evidence applicability after edits. `npm run version` consumed the patch changeset and synchronized package/plugin version `1.4.2`; the lockfile root and installation examples were updated to match.

| Check | Actual result |
| --- | --- |
| `npm run check-plugin-version` and lockfile root inspection | Passed: package, plugin, lockfile root, and root package entry agree on `1.4.2`; dependency resolutions are unchanged |
| Official `@anthropic-ai/claude-code@2.1.0 plugin validate --help`, then `plugin validate` for each manifest | Supported syntax confirmed; both manifests passed with no warnings |
| Codex CLI `0.166.0`, isolated temporary home with process-only local marketplace overrides, `plugin list --marketplace kalstein --available --json` | Discovered `kalstein-skills@kalstein` `1.4.2` as available and uninstalled; the user's existing installation still reports `1.4.1`. The CLI warned that temporary homes cannot create PATH helper aliases, but discovery succeeded. User configuration and installed plugins are unchanged |
| Inline Node/`js-yaml` structural inspection | All 41 promoted frontmatters and Codex invocation policies match; changed human docs retain required sections in order; relative and fork-local links/anchors resolve; new prose punctuation passes |
| Independent Standards and Spec reviews | Standards reported one P3 prose-branch formatting issue, corrected to a three-row execution-flow table and checked locally. Spec reported no findings; accepted decisions, UI proof, tracker ownership, and same-model policy remain intact |
| `git diff --check` | Passed |

Manual instruction walkthroughs covered the following inputs and required outcomes. They check consistency of the written workflow, not actual model execution.

| Scenario | Outcome under the written instructions |
| --- | --- |
| Approved non-UI ticket names an API request/response | Recover and reuse that public boundary with its catch/miss limits, without another seam approval |
| Feature approved, but no test boundary can be recovered | Return the missing boundary decision to the parent, or ask the standalone user before dependent test writes |
| Decisions exist only in the planning conversation | Preserve them inline or in a durable linked note before publishing ready tickets; a separate spec is optional |
| Existing ready ticket lacks handoff fields | Recover accepted context from sources first; a ready label alone cannot resolve a necessary missing decision |
| Criterion belongs to a sibling ticket | Keep its acceptance with that ticket and represent the actual prerequisite as a dependency |
| Authentication or restore changes through configuration | Choose the corresponding behavior route rather than direct checks based on the settings file type |
| Non-UI behavior ticket or documentation-only ticket | Include only affected layers; behavior uses agreed boundaries, documentation uses direct checks without fabricated UI work or RED |
| Handler/lifecycle edit follows passing checks | Map the changed boundary to affected integration/E2E/live checks and refresh them; parent checks reuse applicability |
| Documentation edit follows application verification | Run relevant document/package checks and retain unrelated runtime evidence with its applicability reason |
| User only asks whether a lower-tier worker is suitable | Explain the workflow; discussing or editing skills does not dispatch implementation workers or mutate tickets |

The unchanged architecture scanner and application UI suites were not rerun for these instruction edits. No Sol/Terra comparison was executed, so these checks do not establish model compliance or equal implementation quality. The batch's existing same-model policy is preserved.

### Publication verification

Release commit: `52125e62c786e5d45add39213f1d27867d0114b9`. A normal atomic push published `main` and the annotated `v1.4.2` tag; remote ref readback confirmed the tag resolves to that commit. The [release workflow](https://github.com/kalstein00/kalstein-skills/actions/runs/41788479659) completed successfully, and [GitHub release v1.4.2](https://github.com/kalstein00/kalstein-skills/releases/tag/v1.4.2) was published as a stable release on 2026-11-04. Release notes contain only this version's changelog section.

Codex CLI `0.166.0`, using the same isolated temporary home, ran `plugin marketplace add kalstein00/kalstein-skills --ref v1.4.2 --json` and then `plugin list --marketplace kalstein --available --json`. The downloaded Git source discovered `kalstein-skills@kalstein` `1.4.2` as available and uninstalled. The temporary-home PATH-helper warning remained non-blocking. This proves remote tagged-package discovery without updating the user's installed plugin or global configuration. The publication record is a documentation-only follow-up to the release commit.

## Release 1.4.1, 2026-11-04: sequential ticket close-out

The accepted change is parent-owned successful closure of each supplied implementation ticket before the next dispatch, with completion evidence and tracker readback. Parent PRDs/specs remain open. Ticket acceptance and the batch's deferred broad gates are distinct; later invalidation of acceptance on a ticket closed by this batch requires bounded state reconciliation. This supersedes 1.4.0's commit-only batch completion boundary. No real project ticket is being implemented or closed by editing this instruction package.

Base: `894f0f2535986bbca61bf9ad2b0d95ac670141c5`. The 1.4.0 scanner/runtime evidence below remains applicable only to unchanged package assets; it does not prove this new workflow behavior. This instruction/metadata change uses the direct route and does not require rerunning the unchanged scanner suite or app UI tests.

| Check | Actual result |
| --- | --- |
| `npm run check-plugin-version` | Passed: package, plugin, and lockfile root version `1.4.1` |
| Official `@anthropic-ai/claude-code@2.1.0 plugin validate` for each manifest file | Both passed, no warnings; reused the supported CLI route documented in the earlier record |
| Codex CLI with process-only local marketplace overrides, filtered available-plugin listing | Discovered `kalstein-skills@kalstein` `1.4.1`; not installed or enabled by this task |
| Inline structural inspection using `js-yaml` | All 41 frontmatters and Codex metadata match; 95 relative links in changed/new Markdown resolve; new prose punctuation passes. Unchanged historical changelog text was preserved |
| Independent Standards review | One reverse-dependency finding corrected by passing the parent's loaded context into close-spec; scoped recheck reported no remaining blockers |
| Independent Spec/forward scenario review | All 10 written-workflow scenarios consistent; stale wording about earlier in-batch tickets remaining OPEN was also corrected |

| Reviewed scenario | Expected result confirmed from the written workflow |
| --- | --- |
| First child complete; broad batch suite pending | Parent comments/closes/confirms/checkpoints before ticket two; batch remains unverified |
| Ticket acceptance gate missing | Keep open; run that check before closure |
| Uncertain close response | Re-read state and comments before retry; no duplicate mutation or advancement without confirmation |
| Already closed with valid evidence | Reuse; no reimplementation, duplicate comment, or close request |
| Two supplied tickets of four children, with another already closed | Observe `2/4`, then `3/4` if the remaining starting states match; never substitute the batch denominator |
| Later acceptance invalidation | Reopen only the affected ticket closed by this batch, verify state, repair/reverify, and close again |
| Unrelated final-suite failure | Preserve valid closures; report the batch incomplete |
| Worker attempts tracker writes | Worker remains evidence-only; parent owns reconciliation and readback |
| All children complete | Parent PRD/spec stays open |
| Parent progress unavailable or relationship missing | Keep confirmed child closure; report progress as unverified without inventing a counter or editing relationships |

These are semantic instruction checks, not live GitHub issue mutation tests. Editing this skill did not implement or close any real project ticket. Temporary CLI validation output is retained as `kalstein-1.4.1-manifests.log` in the verification host's OS temporary directory; the commands/results here are the durable record.

## Candidate, 2026-11-03

Release `1.4.0`, based on upstream `4ae2317ddb22b046e26455e4f9c9b3aaaf62212d`. This task changes workflow instructions and plugin packaging, not an application UI. Live app screenshots and application RED/GREEN are not claimed as evidence for this documentation task.

Skill/manifest candidate: `885a61453cf89fed71dd26640745ddb2ea8080f6`, published to the renamed fork's `main`. A subsequent documentation-only commit records remote delivery verification without changing the verified skill/manifest inputs.

## Checks

| Check | Actual result |
| --- | --- |
| `npm run check-plugin-version` at repository root | Passed: package and plugin version `1.4.0` |
| Official CLI `npx --yes @anthropic-ai/claude-code@2.1.0 plugin validate .claude-plugin/marketplace.json` | Passed, no warnings |
| Same official CLI validating `.claude-plugin/plugin.json` | Passed, no warnings |
| Codex CLI `0.165.0`, process-only local `marketplaces.kalstein.source_type/source` overrides, `plugin list --marketplace kalstein --available --json` | Discovered `kalstein-skills@kalstein`, version `1.4.0`, available and not installed; user configuration unchanged |
| Same Codex CLI with process-only Git source overrides for `https://github.com/kalstein00/kalstein-skills.git`, `ref=main`; `plugin marketplace upgrade kalstein`, then filtered `plugin list` | Downloaded the published marketplace and discovered plugin `1.4.0`; not installed/enabled. A fresh remote listing first reported its absent snapshot, then the documented refresh prepared it. Default configured marketplaces still contain the original registrations only |
| Inline Node structural inspection using installed `js-yaml` | All 41 promoted skill frontmatters and Codex metadata parsed; invocation policies match; README/docs entries present; 27 changed/new human pages have the required sections |
| Bundled file/link inspection | 131 relative links checked, no missing targets; project paths remain target-owned |
| Imported scanner integrity | All 79 tracked source assets match the recorded local package byte-for-byte |
| `npm ci --ignore-scripts` in scanner package, then `npm test --prefix skills/engineering/architecture-evidence` at repository root | 129 passed, 0 failed, 0 skipped; scanner setup audit reported 0 vulnerabilities |
| `git diff --check` with the checkout's normal line-ending configuration | Passed |
| Independent Standards and Spec subagents, fresh contexts | Initial findings corrected; scoped repair rechecks reported no remaining blocking findings |

The latest official Claude package `2.1.317` failed to execute its native Windows binary on this host. The available JavaScript CLI `2.1.0` does not support the inherited `--strict` flag; installed help established the supported command, and both manifest files were validated explicitly with zero warnings. This is compatibility manifest verification, not a claim of the latest native CLI passing. A first unregistered local Codex listing returned no entries; explicit documented process-scoped local-source overrides established the actual discovery result without changing installed plugins.

Temporary logs retained on the verification host: `kalstein-manifests-final.log`, `kalstein-codex-scoped-discovery.json`, `kalstein-codex-remote-refresh.log`, `kalstein-codex-remote-discovery.json`, `kalstein-scanner-tests.log`, and `kalstein-diff-check.log` in its OS temporary directory. They are not cross-PC artifacts. The commands, results, source identities, and scope in this document are the durable record.

## Behavioral scenarios

The independent Spec review exercised these written-instruction scenarios; all eight were consistent after repair:

| Scenario | Required decision/evidence |
| --- | --- |
| New UI option with Save/restore | Feature UI route, faithful E2E RED/GREEN, actual Save/reopen journey, inspected image and completion evidence |
| Clipped or overlapping UI | Live reproduction, regression E2E RED/GREEN, original-scenario recheck and contextual comparison |
| Fixed English button label | Direct proportionate checks; live appearance only when wrapping/truncation may change |
| Browser CLI unavailable while tests pass | Blocked before UI production edits; tests do not discharge live proof |
| Worker returns an uninspected image path | Incomplete until actual pixel inspection and observation/artifact delivery |
| Later ticket changes a captured screen | Refresh affected final-candidate live evidence; reuse unaffected checks |
| Spec already accepts test seams | Reuse the decision; reopen only a materially changed or missing seam |
| Diagnosis-only request | Evidence and cause without production repair |

Regressions found during this task were conflicting literal-copy ticket requirements, universal-TDD claims in router/human docs, ambiguous capability invocation, and three copied Codex policies that disabled required model-invoked capabilities. Their corrections are covered by the scenario recheck and metadata parse. This is semantic workflow review, not real app execution.

## Limits

Global plugin configuration and project-local skills are preserved. Cross-PC installation instructions require an available compatible Codex CLI; external app runtimes and project data are not bundled. No source-project application suite or unrelated app UI was run for these instruction/package edits.

Root release-tool installation preserves upstream dependency resolutions. `npm audit --json` reported one high-severity indirect `js-yaml` entry in that inherited developer toolchain (exit 1); the plugin's instructions do not require installing the root release dependencies. Dependency remediation is outside this workflow-customization change and was not silently applied. The unchanged `wait-what` human page intentionally omits a FAQ under the authoring guide's optional-question rule; changed/new pages were checked separately rather than forcing unrelated prose edits.

Release 1.4.9: npm run check-plugin-version passed. Claude plugin validation could not run: the available npx Claude CLI executable was incompatible with this Windows environment (2026-11-12).

## Release 1.4.10

Ticket implementation workers now use GPT-6.2 Sol at medium effort. The skill and its companion page agree on the worker model and diagnosis handoff. No live ticket batch was run.

- Package, lockfile, and plugin versions match 1.4.10. `npm run check-plugin-version` and `git diff --check` passed.
- Claude CLI 2.0.76 validated both manifests without warnings. The current npm CLI binary could not run on this Windows installation.
- An isolated Codex home discovered `kalstein-skills@kalstein` 1.4.10 from the local marketplace. Its temporary-home PATH-helper warning did not prevent discovery.
- `npm audit --omit=dev` found no vulnerabilities. The dependency install reported 16 high-severity findings in the development toolchain.

## Release 1.4.11

- Static workflow checks covered starting a second batch after a completed Goal, reusing concrete reviewer settings across continuations and re-reviews, checking the recorded branch even when HEAD is unchanged, and routing review through the single `implement` call. Explicit-invocation metadata and workflow links passed.
- `git diff --check` and `npm run check-plugin-version` passed. The package, lockfile, and plugin manifest agree on 1.4.11. Claude CLI 2.0.76 validated both manifests without warnings.
- Codex CLI 0.167.2 discovered the 1.4.11 candidate from the local marketplace in an isolated Codex home. Its temporary-home PATH-helper warning did not prevent discovery.
- The changes were checked as workflow instructions. Live Goal rollover and continuation, reviewer launch settings, and resuming after a tracker write remain unverified with an actual ticket batch.

## Grill with Docs planning boundary

- Static scenario review covered a pilot choice during the interview, a documentation-only session, and a separate request after the plan. The pilot choice goes into the plan, the documentation-only session ends with a summary, and a later explicit request starts the next phase.
- Explicit-invocation metadata, both bundled skill paths, the package version check, and `git diff --check` passed. Claude CLI 2.0.76 validated both manifests without warnings.
- Codex CLI 0.170.0 listed `kalstein-skills@kalstein` 1.4.11 as installed and enabled with a process-scoped local marketplace override. The three updated skill files in the installed cache matched the source by SHA-256. A fresh interactive grilling session was not run.

## Selective mutation checks in TDD and UI TDD (2026-11-28)

An in-memory Node.js example used distinct results for two request IDs. The original result assertion failed on the previous value and passed on the current one, providing reusable RED. A presence-only assertion accepted either value. The strengthened result assertion failed on the substituted ID with the predicted actual value and passed after restoring the current ID. This exercise covered the assertion and restoration decisions. Live UI execution remains untested for this instruction change.

Both skill entrypoints passed metadata and relative file-reference checks. The shared procedure's heading and both companion pages' section order were verified. Claude CLI 2.1.0 validated both manifests without warnings. The plugin version check passed, and Codex CLI discovered `kalstein-skills@kalstein` version 1.4.12 using this checkout as its local marketplace source.

An additional Node.js check ran the focused assertion in a fresh process against a temporary source file. A presence check accepted the previous result. The strengthened assertion reported the expected mismatch. An equivalent edit preserved the result, and a syntax error failed before the assertion ran. After each probe the original source, including a pending edit, matched byte for byte and the focused test passed.

For release 1.4.13, the package, both root lockfile version fields, and the plugin manifest agreed. Claude CLI 2.1.0 validated both manifests without warnings. Codex listed `kalstein-skills@kalstein` 1.4.13 from the local marketplace in an isolated home. Both packaged skill directories matched the reviewed commit `e2e8f53`.

## Checkpoint recovery for ordered ticket batches (2026-12-14)

Static review covered an explicit new list, a discussion with no tracker writes, resuming a blocked batch with saved reviewer settings, conflicting lists, a different branch at the same HEAD, an uncertain completion comment and pending final checks after the last closure. The instructions leave automatic turn scheduling to the host. No live ticket batch or interrupted tracker write was exercised.

Metadata, explicit invocation, checkpoint instructions, documentation structure, 16 repository references, the patch changeset, `git diff --check` and `npm run check-plugin-version` passed. Claude CLI 2.1.0 validated both manifests without warnings. Codex CLI 0.177.4 discovered `kalstein-skills@kalstein` 1.4.13 from this checkout in an isolated home despite a temporary-directory PATH alias warning. The installed plugin was unchanged.

The Standards and Spec reviews of the ten working-tree files against `e4be9b0` used `code-review` 1.4.13. Follow-up checks confirmed that all five added dictionary links occur at first use and returned HTTP 200. Static comparison with the previous checkpoint format covered a supplied custom path, a missing note, absent status and completion criteria, preserved review settings and final checks still pending after ticket closure. The updated instructions passed the package checks above. Recovery of a live older batch remains untested.

For release 1.4.14, the package, both root lockfile version fields and the plugin manifest agreed. All 40 promoted skills matched the manifest and had Codex metadata. Claude CLI 2.1.0 validated both manifests without warnings. Codex CLI 0.177.4 discovered `kalstein-skills@kalstein` 1.4.14 from the local marketplace in an isolated home despite a temporary-directory PATH alias warning. The skills and engineering documentation matched `df5dedb`.

## Ordered ticket workflow simplification (1.4.15)

A manual walkthrough covered a new batch with project defaults, an effort-only override on resume, a checkout mismatch, an interrupted comment write and closed tickets with pending final checks. The instructions preserve the saved model, stop before writing on mismatches, reconcile existing comments and keep pending checks open. Discussing the skill grants no tracker authority. Two independent fresh contexts then followed the local instructions with mock inputs, without expected answers. These were simulated tool traces, with no live tracker, nested reviewer launches or real batch.

- A question about the command produced no tracker, review or checkpoint operations. An explicit two-ticket run selected project defaults (`gpt-6.2-sol` at medium) over host defaults for both axes, confirmed each closure in order and completed only after combined checks.
- On resume, the saved model and medium effort override reached both simulated reviewer calls. The session found the matching comment after a timed-out post, confirmed closure without a duplicate and then started ticket 11. When review proved ticket 10 had regressed and a customer decision was missing, the session recorded the failure, reopened ticket 10, confirmed it open and recorded parent progress at 0/2 before saving the blocked review stage. Ticket 11 and the parent remained open.

A follow-up simulation resumed after the failure comment landed. Both reviewers reused the existing comment, verified reopening, scoped the repair to `docs/a.md`, then resumed `docs/b.md` against the repaired baseline. Review identified two additional guards. Pending failure actions now precede input waits after identity and authority checks. All interrupted edits must be isolated before repair verification, even across distinct files. Both Standards and Spec rechecks simulated a lost reopen response, observed the open state without retrying, then isolated the repair before resuming the interrupted edits. Neither reported a remaining blocker for those guards.

Checked skill metadata, explicit invocation, 57 repository links in affected skills and companion pages, page structure and the patch changeset. The version check and Git whitespace check passed. Claude CLI 2.1.39 validated both manifests without warnings. Codex CLI 0.177.4 discovered the local 1.4.14 plugin in an isolated home despite a temporary-directory PATH alias warning. The installed plugin was unchanged.

For release 1.4.15 the package, both root lockfile versions and the plugin manifest agree. Claude CLI 2.1.39 validated both manifests without warnings. Codex CLI 0.177.4 discovered the local 1.4.15 plugin in an isolated home despite a temporary-directory PATH alias warning. Skills and engineering documentation matched commit `45cac4c`.
