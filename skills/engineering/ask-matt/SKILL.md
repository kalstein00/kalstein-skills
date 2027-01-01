---
name: ask-matt
description: Recommend a skill or workflow and explain which step to take next.
disable-model-invocation: true
---

# Ask Matt

Recommend the next command in the user's language, explain why it fits and identify any decision or prerequisite that must come first. Stop there. This router covers the fork's promoted skills. It never invokes them or changes project state.

Use the tables to shortlist candidates. Before describing a skill or recommending that the user skip it, read its bundled `SKILL.md`. Explicit-only skills may be absent from automatic discovery. Disclose unavailable sources. For implementation routing, check [the execution contract](../implement/EXECUTION.md). Follow the project's configured terminology, including `CONTEXT.md` or a domain map.

## Plan and build

When choosing what follows a feature discussion or plan, read and apply the same [plan routing criteria](PLAN-ROUTES.md) as `/grill-with-docs`. Use the table for specific requests and existing ticket workflows.

| User's next need | Route |
| --- | --- |
| Set up a missing tracker, triage labels or domain references | `/setup-matt-pocock-skills`. Conversation-only work needs no tracker. |
| Stress-test an idea | `/grill-with-docs` records agreed domain decisions in a repo and ends a feature plan with one recommendation. `/grill-me` is stateless. `/grilling` is the shared interview, checking available facts and leaving decisions to the user. |
| Resolve uncertainty across sessions | `/wayfinder` maps decision tickets. Carry their decisions into `/to-spec` before decomposing the build. |
| Settle a question with runnable code | `/prototype` compares throwaway variants. Carry back the decision. Production, Git and tracker work need separate authority. |
| Classify raw incoming issues | `/triage` checks reports before routing them. Already approved implementation tickets can go directly to implementation. |
| Record or split agreed work | `/to-spec` captures scope and unresolved decisions. Drafts and parents awaiting decomposition stay off the ready queue. `/to-tickets` can split a conversation, plan or spec and requires an approved handoff before publication. |
| Implement agreed work or one ticket | `/implement` verifies, reviews and commits. Standalone GitHub tickets get a confirmed completion comment and stay open. |
| Complete a supplied ordered list | `/implement-tickets` resumes on the same checkout and branch, preserving reviewer settings and closing each verified ticket in order. The parent stays open. |
| Deliver a whole dependency graph | `/implement-spec` integrates on one branch, parallelizing independent tickets when useful. One combined review precedes delivery. |
| Identify improvements after a session | `/retro` examines the session while its history is available. |

## Verify and deliver

| User's next need | Route |
| --- | --- |
| Find the cause of a failure | `/diagnose` is diagnosis only. `/diagnosing-bugs` supplies the evidence loop. Repair requires a request. |
| Change behavior | `/ui-tdd` for UI or mixed behavior across web, Electron, native desktop and terminal apps. Require live operation and inspected captures. `/tdd` for non-UI behavior at agreed seams. Check literal copy or behavior-preserving metadata directly. |
| Write or judge a focused test | `/behavior-test` writes and runs one test. `/test-evidence` classifies results. `/e2e-coverage` covers target-app journeys and includes classification. Use COVERAGE for existing behavior. |
| Update user-facing instructions | `/sync-user-manual` reconciles the canonical guide with UI evidence. |
| Review a candidate | `/code-review` challenges assumptions and refutes unsupported findings separately for Standards and Spec. Fresh reviewer count follows risk and caller policy. |
| Finish verified changes | `/git-commit` finalizes scoped work. `/pr` writes a body with evidence and merge risk. `/close-spec` verifies completion and closes authorized targets. Push and publication require authority. |

## Explore, communicate and learn

| User's next need | Route |
| --- | --- |
| Understand a code area | `/zoom-out` maps callers and responsibilities read-only. `/architecture-evidence` measures repository structure and ranks evidence. |
| Change design | `/improve-codebase-architecture` surveys candidates for deepening. `/codebase-design` shapes a module, interface or seam. `/domain-modeling` resolves vocabulary and architectural decisions. |
| Establish facts | `/library-docs` checks versioned contracts against copied documentation. `/research` verifies facts or compares primary evidence, going deep only on request. `/to-questionnaire` drafts a Markdown questionnaire for the user to share. |
| Clarify or learn | `/wait-what` explains the last message in the user's language. `/teach` builds a continuing learning workspace. |
| Author instructions | `/writing-for-agents` guides agent-facing documents. `/write-a-skill` creates or revises a skill and tests discovery and behavior. |
| Guide steps only a human can perform | `/wizard` generates an interactive Bash walkthrough. |

## Change sessions

Keep planning decisions together when they fit. Before changing context, preserve the reasoning, unresolved questions, acceptance boundaries and evidence the next task needs. For a choice among continuing, clearing, `/handoff`, a subagent or compaction, read [PHASE-BOUNDARIES.md](PHASE-BOUNDARIES.md).
