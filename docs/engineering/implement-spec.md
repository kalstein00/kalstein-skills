## What it does

`implement-spec` takes a [spec](https://www.aihero.dev/ai-coding-dictionary/spec) and its [tickets](https://www.aihero.dev/ai-coding-dictionary/ticket) through one integration branch. It follows the dependency graph, retains each ticket's acceptance evidence and runs one [code review](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/code-review.md) over the combined candidate.

A ticket becomes eligible when its prerequisites are satisfied. The [agent](https://www.aihero.dev/ai-coding-dictionary/agent) chooses among eligible tickets by overlap, available workers and test resources.

## When to reach for it

You invoke this by typing `/implement-spec`, and the agent won't reach for it on its own.

| Your situation | Reach for |
| --- | --- |
| A spec, split into tickets with blocking edges, that you want landed in one run | `/implement-spec` |
| One ticket at a time, in your own [context window](https://www.aihero.dev/ai-coding-dictionary/context-window), [clearing](https://www.aihero.dev/ai-coding-dictionary/clearing) between tickets | [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) |
| A spec that isn't split into tickets yet | [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md) first |
| A small piece of work with no real graph to it | [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) directly |

## Prerequisites

- **An issue tracker.** The skill reads the tickets from, and resolves them on, the tracker [setup-matt-pocock-skills](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/setup-matt-pocock-skills.md) configured. If none has been configured, it stops and tells you to run that first rather than guessing.
- **A defined ticket set.** The spec and tickets supply decisions, dependencies and verification boundaries. An unresolved prerequisite holds back the affected work.
- **Capacity for required review.** Parallel implementation is optional. The final review still follows the candidate's risk and caller requirements.

## The integration branch

| Situation | How work lands |
| --- | --- |
| A dependency chain, shared file, uncertain overlap or one available test database | The orchestrator works directly on the integration branch, one ticket at a time. |
| Ready tickets have independent contracts, separate writes and isolated fixtures | Each concurrent implementer uses a fresh context and its own branch and worktree. |
| A worker returns a commit | The parent verifies the base and scope, handles ordinary merges and checks for semantic conflicts. |
| A conflict requires a product decision | The parent preserves the work and raises the decision. It may delegate complex reconciliation in isolation. |

Each ticket retains a scoped commit, acceptance checks and documentation. The parent refreshes evidence affected by integration before releasing dependent work. A tracker that closes through a PR, or a request for one, leads to a draft after the first direct commit or merge under the established publication authority. The PR stays in draft until the target is correct, its head matches the final verified and reviewed integration commit and required pre-ready checks pass. Closure awaits merge.

## Common questions

**How is this different from running `/implement` on each ticket myself?**

The orchestrator tracks blockers, selects safe concurrency and verifies the combined result. You can follow one branch instead of coordinating each handoff yourself. For a fixed list with individual ticket closure and resumable checkpoints, use [implement-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement-tickets.md).

**Does it need GitHub? I want it to stop at the branch.**

No. A local tracker can finish on the integration branch. Without a PR workflow, the agent confirms authorized ticket closure before closing the parent.

**Its review and fix loop ran for hours, or kept "fixing" tickets that hadn't been built yet.**

Reviewing the whole spec midway can make pending tickets look like defects. The orchestrator waits until every ticket is integrated and accepted. It addresses findings directly and refreshes affected checks and review evidence.

**Does it preserve the implementation route inside each worker?**

Yes. Serial and concurrent tickets use the same [execution contract](https://github.com/kalstein00/kalstein-skills/blob/main/skills/engineering/implement/EXECUTION.md). UI work retains the actual app journey, observed results and inspected captures.

**Two implementers running in parallel collided on the same file, or picked different names for the same thing.**

A shared message catalogue, configuration registry or public type can connect two otherwise independent tickets. Known overlaps run in sequence. A clean merge still needs a check that the two sides agree on the meaning of shared values.

**Blocked tickets never start, even after their blocker has merged.**

Tracker counts may wait for the PR to merge. The orchestrator checks integrated commits and current acceptance results for in-scope blockers and respects external prerequisites separately.

**Does this replace Sandcastle or an AFK script?**

No. People ask because the skills now reach into implementation: "is Sandcastle still relevant? Your skills now seem to be able to handle implementation as well." `implement-spec` puts an agent in charge of orchestration inside one harness session, which needs no infrastructure and lets you watch and steer. For work that is truly [AFK](https://www.aihero.dev/ai-coding-dictionary/afk), a deterministic loop ([Sandcastle](https://github.com/mattpocock/sandcastle), a shell script, a CI job) is faster, cheaper, and more reliable, because no agent makes the orchestration decisions.

**A ticket's key test was skipped inside its worktree, and it reported green.**

A worktree can lack ignored fixtures, local databases or credentials. A skipped required check leaves the ticket incomplete. The agent needs a capable checkout and evidence for the actual candidate before advancing.

## It's working if

- Dependent and overlapping tickets run in sequence. Parallel tickets have isolated worktrees and resources.
- The parent checks ticket acceptance before releasing dependent work.
- Integration refreshes affected verification, including stale live images.
- One combined review precedes delivery. Blocked work and its evidence remain available.

## Where it fits

`implement-spec` owns the whole graph in the main chain.

```txt
grill-with-docs → to-spec → to-tickets → implement-spec → retro
```

Its neighbours are [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md), which declares the blocking edges it reads as a task graph, and [code-review](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/code-review.md), which it runs over the integration branch before closing out. [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) is the router over the whole set when you are not sure which flow you are in.
