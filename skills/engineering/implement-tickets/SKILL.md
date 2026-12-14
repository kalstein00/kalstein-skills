---
name: implement-tickets
description: Implement and close tickets in the supplied order, resuming unfinished work from a durable checkpoint.
disable-model-invocation: true
---

# Implement Tickets

Explicit invocation with a list authorizes the invoking session to implement and close only those implementation tickets, in order, on one checkout and branch. Leave the parent PRD/spec open. Push, PR publication and merge require separate authority. Discussing or editing the skill leaves checkpoints and the tracker untouched.

## Start or resume

1. Apply project instructions and [EXECUTION.md](../implement/EXECUTION.md). Resolve tracker references to ordered URLs, keeping the first occurrence. State titles, check parent relationships and tracker access for comments, closure and readback. Exclude parent targets from closure.
2. [Match or create the checkpoint](CHECKPOINT.md) before implementation. Use [recovery](RECOVERY.md) for missing, ambiguous or legacy records. After identity and authority checks, reconcile pending [failure actions](CLOSEOUT.md#later-failures) before waiting on scope, dependencies or reviewer settings. Resolve conflicts before implementation. Resume at the first unfinished step, including final checks after all tickets close.
3. Reuse loaded instructions unless changed or unavailable. At each ticket boundary and continuation, refresh the checkpoint and reconcile Git, tracker state and evidence, reusing current recovery results. Reapply the checkpoint identity rules before writing.

## Run one ticket at a time

On any failure during implementation, review, resume or final checks, immediately apply [later failures](CLOSEOUT.md#later-failures) before repair or waiting for input.

1. Confirm earlier closures from reconciled evidence. Refresh the current ticket's scope, blockers and accepted decisions under [TICKET.md](../implement/TICKET.md). Record its starting HEAD, paths and Verification entries. Supply the current ticket, baseline, branch and reviewer settings to the [shared implementation procedure](../implement/WORKFLOW.md) in this session.
2. Use its single implementation, review and commit workflow. Retain required [UI evidence](../ui-tdd/EVIDENCE.md) with the ticket. Save the scoped commit and acceptance evidence before completion writes. Keep all ticket acceptance checks with the ticket. Defer only broader regression and quality checks.
3. Apply [batch close-out](CLOSEOUT.md). After checkpointing confirmed closure, continue immediately to the next ticket or final checks in the same turn. Never skip a blocked ticket.

## Finish

Run required deferred checks on the combined candidate, serializing heavy checks. Run an intermediate broad check only for a documented regression risk or shared boundary concern. Follow project suite limits and leave release checks to the release workflow. After repairs, refresh affected evidence under EXECUTION.md.

Verify every listed ticket's scoped commit, acceptance and confirmed completed tracker state against Git and tracker readback. Require passing batch checks on the final candidate and any additional checkpoint conditions. Save final HEAD and results before marking the batch `completed`.

Report completed, blocked and pending tickets, commit and comment references, parent progress, checkout and branch, batch results, applicable UI evidence and publication status, including local-only commits.
