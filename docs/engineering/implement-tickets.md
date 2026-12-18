## What it does

`implement-tickets` works through an ordered list of [tickets](https://www.aihero.dev/ai-coding-dictionary/ticket) in your current [session](https://www.aihero.dev/ai-coding-dictionary/session) and checkout. It verifies, commits, and confirms closure for each ticket before moving on. One durable checkpoint holds the ticket order, completion condition, progress and next action.

## When to reach for it

- Invoke `$implement-tickets #101 #102 #103` yourself to start or resume a batch in that order. The [skill](https://www.aihero.dev/ai-coding-dictionary/skill) runs only on explicit request.
- Use [implement-spec](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement-spec.md) for a [spec](https://www.aihero.dev/ai-coding-dictionary/spec)'s dependency graph with optional parallel work.

## Prerequisites

The project needs a writable checkout and tracker access to read, comment on, close, and confirm the supplied tickets. The skill reports the checkpoint path in the project's task note or handoff location, defaulting to `.scratch/implement-tickets/` at the checkout root.

## Common questions

**Do I need Goal or Persistent mode?**

No. The session continues directly from each confirmed closure to the next ticket or the final checks. The checkpoint preserves progress across interruptions. Only the host can start another [turn](https://www.aihero.dev/ai-coding-dictionary/turn) automatically.

**How do I resume after an interruption?**

Repeat the original command with the full list in the same checkout and branch. You can include the reported checkpoint path. The session rechecks any blocker and compares the saved state with Git, the tracker and verification evidence before taking the next step.

- A verified commit awaiting closure can proceed directly to close-out. If a comment may already have landed, the session checks for it before retrying.
- If every ticket is closed, the session picks up any outstanding checks on the combined candidate.
- If the list overlaps another unfinished batch or the branch differs, the session preserves the records and resolves the mismatch before proceeding.

**Can I resume a batch started before the update?**

Yes. Repeat the original list and include the old note's path if it was saved elsewhere. The skill checks Git, the tracker and saved evidence to recover missing status and completion criteria in that note. It keeps the reviewer settings and reports any outstanding checks. If it cannot find the note for a requested resume, it asks for the original path before starting over.

**Can I choose different reviewer settings?**

Yes. You can specify a reviewer [model](https://www.aihero.dev/ai-coding-dictionary/model), [reasoning effort](https://www.aihero.dev/ai-coding-dictionary/effort), or both. The skill takes the first available value for each setting in this order.

1. Your explicit choice for this run
2. The saved batch setting
3. The project default
4. The host default reported by the runtime

For example, asking for high effort on resume keeps the saved model. Even a documentation-only batch ticket keeps two independent reviewers. Both use the resulting settings for future reviews. Before editing, the skill checks host support and asks only when a value is missing or unsupported.

**What must pass before a ticket closes?**

Each ticket needs its own acceptance checks, review, documentation as applicable, and a verified scoped commit. UI tickets need their required live journeys and inspected screenshots. Broad regression checks can run on the final combined candidate. If later evidence invalidates an earlier ticket's acceptance, the [close-out contract](https://github.com/kalstein00/kalstein-skills/blob/main/skills/engineering/implement-tickets/CLOSEOUT.md) requires reopening the affected ticket closed by this batch and confirming its open state before repair or waiting for input. The session keeps unfinished edits out of the repair commit, verifies the repair and closes the ticket again before resuming work against the repaired baseline.

**What changes in the tracker?**

The session uses [close-spec](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/close-spec.md) to reuse or post one completion comment and close each supplied implementation ticket, then confirms the actual tracker state and available parent progress. The parent PRD/spec stays open. Push, PR publication, and merge require separate authority.

## It's working if

- Each ticket closes in the supplied order with a scoped commit, both independent reviews, and verified acceptance.
- The next action after an interruption can be recovered from the checkpoint, Git history, and tracker.
- The checkpoint shows `completed` only after all requested closures and passing batch checks on the final combined candidate.

## Where it fits

`implement-tickets` runs the build and close-out steps for an ordered list from [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md). [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) maps the full workflow.
