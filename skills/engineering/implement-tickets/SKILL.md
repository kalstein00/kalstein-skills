---
name: implement-tickets
description: Implement and close tickets in the supplied order, resuming unfinished work from a durable checkpoint.
disable-model-invocation: true
---

# Implement Tickets

Implement one ticket at a time in the invoking session on the same checkout and branch. Explicit invocation with a ticket list authorizes [close-out](CLOSEOUT.md) for those implementation tickets. The parent PRD/spec stays open. Editing or discussing the skill leaves the tracker and checkpoints untouched.

## Start or resume the batch

1. Read project instructions, [EXECUTION.md](../implement/EXECUTION.md), and [CLOSEOUT.md](CLOSEOUT.md). Resolve ticket numbers or URLs through the configured tracker, state their titles, and deduplicate while preserving first occurrence order. Confirm scope, parent relationships, and access for comment, closure, and readback. Resolve conflicts in scope or dependency order before starting.
2. Before asking about reviewers, check the supplied or previously reported checkpoint path, the project's task notes and handoffs, and `.scratch/implement-tickets/` at the checkout root. Older batches may use another local path. Follow references in the conversation and handoffs, and look for the ticket URLs in local task notes, including untracked notes.
3. Match the repository, absolute checkout, branch and exact ordered ticket URLs against the request before writing. Preserve unrelated and completed records.
   - Resolve overlapping unfinished batches and ambiguous matches before proceeding. If the recorded checkout or branch differs, report the mismatch and leave the batch pending.
   - If the user requests a resume, supplies a path or prior evidence identifies a batch, locate its note before creating any record. Ask for the original path if the note is missing.
   - For a matching older note missing status or completion criteria, apply **Recover an older checkpoint** unless the batch is already marked `completed`.
   - Resume a matching `active` or `blocked` checkpoint with its saved review settings. Recheck any blocker before returning to `active`. Skip new batch setup and reconcile the first outstanding step, including final checks when all tickets are closed.
   - On continuation of a `completed` batch, return its recorded result. Only a new explicit invocation with no matching unfinished batch proceeds to setup.

## Recover an older checkpoint

Reconcile the saved stage, commits, evidence, outstanding checks and blockers with Git and tracker readback. Keep the original note, reviewer settings and evidence. If identity or required fields cannot be recovered, resolve only the missing information before writing. Add the completion condition from **Finish** to the same note, retaining any stricter requirements. Report its path for future continuations.

Apply **Finish** only when the evidence proves completion. Otherwise save `blocked` for an unresolved blocker requiring user input or external change, or `active` with the first outstanding step. Closed tickets alone leave any unverified batch checks pending. Resume this record without creating another batch.

## Set up a new batch

1. Ask the user once which model and reasoning effort to use for both review axes. Default each field to the invoking session's current value as reported by the runtime and accept overrides for either field, for example `gpt-6.2-astra` at `high`. Ask for an explicit value for any field the runtime cannot resolve. Confirm both concrete values before implementation. If the host cannot set a confirmed value for reviewers, report the blocker and obtain a supported choice.
2. Before implementation, create a unique batch note outside ticket commits in the project's task note or handoff location, defaulting to `.scratch/implement-tickets/` at the checkout root. Mark it `active` and report its absolute path. Record the matching fields above, starting HEAD, staged, unstaged and untracked work to preserve, both confirmed review values, required batch-wide checks, the completion condition from **Finish**, and next action.

## Run one ticket at a time

At every ticket boundary and on every continuation, reload the checkpoint and these instructions. Require the recorded checkout and branch before resuming work, even if another branch points to the same HEAD. Report a mismatch and leave the ticket pending on the recorded branch. Reconcile the current ticket and stage with HEAD, relevant evidence, and tracker state. Resume at the first outstanding step. Reuse verified commits, matching completion comments, and valid checks. An uncertain tracker write requires reconciliation before retrying. Keep the input order even when a blocker prevents advancement.

1. Fetch the next ticket and apply [TICKET.md](../implement/TICKET.md). Confirm its current scope, blockers and accepted decisions, and record its starting HEAD, path boundary, and **Verification** entries. Carry forward only relevant verified dependencies and lessons with evidence pointers. Check confirmed closure of earlier tickets before advancing.
2. Read and apply the route in [implement](../implement/SKILL.md) directly in this session, supplying the checkpointed branch and concrete review settings. Use its single `code-review` invocation path for the independent Standards and Spec reviews and any follow-up reviews. Apply the batch verification policy below to separate ticket acceptance checks from final batch checks. Diagnose failures at the smallest useful boundary and refresh affected evidence under EXECUTION.md.
3. Save the commit and evidence before tracker writes. For UI tickets, retain the journey, observations, final candidate/build, and inspected screenshot references under [the UI evidence protocol](../ui-tdd/EVIDENCE.md). Apply CLOSEOUT.md for the supplied ticket before beginning the next one. Save confirmed tracker state, comment URL, available parent progress, and the next action. Checkpoint before any required user wait or turn boundary.

Keep the current ticket, stage, review settings, evidence references, pending gates, blockers and next action readable from the checkpoint alone. After saving confirmed closure, immediately continue to the next ticket or final checks in the same turn. If progress requires user input or an external change, save `blocked`, the reason and what would unblock the batch. Report the checkpoint path so work can resume after an interruption.

## Batch verification

- Run checks needed for a ticket's acceptance before closing it. Defer broad checks of the combined candidate outside individual acceptance. Use the project's verification policy, including its limits on full-suite execution. Record release-owned checks in the release workflow.
- Run deferred batch-wide checks on the final combined candidate, with heavy gates sequentially. Run an intermediate broad check only for a concrete regression or shared-boundary concern, and record its reason and candidate. Preserve command results, exit codes, counts and failure logs.
- When a repair changes the candidate, map the affected boundary to invalidated tests, live checks, build or installed-artifact evidence, and review. Reuse unaffected evidence and rerun the smallest checks that reestablish coverage. Use CLOSEOUT.md to reconcile closures whose acceptance is invalidated. Record remaining blockers and keep the batch incomplete while any required gate remains unresolved.

## Finish

Every listed ticket needs a scoped commit, verified acceptance and confirmed completed tracker state, and the final combined candidate must pass all required batch checks. Verify these conditions and any additional checkpoint requirements against the full ordered list, Git, tracker readback and final candidate evidence. Save the final HEAD and results before marking the checkpoint `completed`.

Report completed, blocked and pending tickets, scoped commits and completion-comment URLs, observed parent progress, branch and checkout, and batch verification results. Include required UI journeys, observations and inspected screenshots. Identify local-only commits and pending publication. Tracker authority covers only the supplied implementation tickets, including bounded close-out reconciliation. Push, PR publication, merge and parent-spec closure require their own authority.
