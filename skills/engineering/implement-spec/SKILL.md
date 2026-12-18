---
name: implement-spec
description: "Implement the result of /to-spec and /to-tickets in code."
disable-model-invocation: true
---

Implement the supplied spec and its tickets on one **integration branch**. Use the configured issue tracker. If missing, direct the user to `/setup-matt-pocock-skills`. The invoking session owns the graph, integration, review and delivery.

## Plan from the graph

1. Read the spec and tickets. Record the starting commit, checkout, branch, existing work and authorized targets. Create or verify the integration branch at the intended base. Preserve unrelated work and resolve unexpected state without destructive resets.
2. Apply [the execution contract](../implement/EXECUTION.md), including [ticket handoff](../implement/TICKET.md) before dispatch. Recover accepted decisions and test boundaries. Identify external prerequisites, cycles and unresolved decisions. Continue unaffected work.
3. The **frontier** contains unstarted tickets whose external prerequisites are satisfied and whose in-scope blockers have landed with current acceptance evidence. Track pending, in-flight, blocked and accepted tickets locally even while tracker closure awaits PR merge. Recompute after each landing or invalidation.

## Choose how to execute ready tickets

- **Serial by default.** Implement directly in the integration checkout for a single ready ticket, dependent chains, shared files or contracts, uncertain overlap, scarce fixtures or limited host capacity.
- **Parallel when useful.** Group only independent ready tickets with disjoint writes, compatible contracts, isolated runtime resources and enough capacity for concurrent work. Check shared registries, generated files and test state. Give each concurrent ticket its own branch and worktree from a recorded integration tip. Confirm the checkout, base and required fixtures before editing. If isolation fails, serialize safely.
- Start every subagent with a fresh context window. Supply pointers to the checkout, base, scope, spec, ticket, decisions, instructions and evidence. Use a background implementer per concurrent ticket. Keep integration writes with the parent.

In either mode, apply [the execution contract](../implement/EXECUTION.md) through ticket-specific verification and documentation. Only after acceptance, make a scoped commit on the verified ticket or integration branch. Return the commit, affected paths, [candidate evidence](../implement/EXECUTION.md#candidate-evidence), [UI results](../implement/EXECUTION.md#ui-delivery-evidence) and deferred integration checks. Keep incomplete tickets blocked. Workers leave review, publication and close-out to the parent and never start nested `implement` cycles.

## Integrate one result at a time

1. Verify the branch, base, returned commit and scope against the latest integration tip. Direct commits need no merge. For worker branches the parent handles ordinary fast-forwards and clean merges. Check for semantic collisions even on a clean merge.
2. Resolve conflicts only from established decisions. For complex reconciliation, optionally assign one fresh specialist an isolated worktree and an explicit scope. Preserve both versions and surface unresolved choices. Keep the parent in charge of landing the result.
3. Apply [candidate evidence](../implement/EXECUTION.md#candidate-evidence) to all affected tickets on the combined result. Refresh invalidated checks before releasing dependents. A skipped fixture check or stale screenshot cannot prove acceptance. If a prerequisite regresses, pause affected work and revalidate it after repair.
4. When the tracker closes via PR or the user requests one, open a single draft PR after the first integrated commit (direct or merged) under the established publication authority. Call the Skill tool with "pr" for the body. Link the spec and tickets for closure on merge. Reuse a matching draft on continuation.

## Finish the spec

Once all tickets are integrated and accepted, run required combined checks and the applicable final suite. Call the Skill tool with "code-review" once over the complete integration candidate against the starting base and spec. Apply the execution contract's fallback when unavailable. Resolve in-scope findings directly and refresh only affected checks and review evidence. Commit scoped repairs on the integration branch. Confirm that the final integration commit contains the complete verified and reviewed task candidate. Required gaps block completion.

For PR delivery, publish only under established authority. Read back the draft's target and head. Mark it ready only when the target is correct, the head matches the final verified integration commit and required pre-ready checks pass for that commit. If publication, identity or checks are unresolved, keep the draft pending and report the gap. Closure awaits merge.

Without a PR workflow, call the Skill tool with "close-spec" for each authorized ticket, then for the parent. Require acceptance evidence and confirmed readback. Explicit invocation authorizes bounded close-out only for the established set. Push only under established user or PR delivery authority.

Report the branch, delivery state, blockers and UI results under the evidence protocol. Clean up only task-created worker worktrees with no outstanding work and preserved commits and evidence. Use managed archive tools when supplied. Preserve blocked work and the integration checkout.
