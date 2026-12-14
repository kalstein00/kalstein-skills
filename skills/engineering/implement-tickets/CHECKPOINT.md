# Batch checkpoint

## Find the record before writing

Check the supplied or previously reported path, project notes and handoffs, and `.scratch/implement-tickets/` at the checkout root. Match repository, absolute checkout, branch and exact ordered ticket URLs. Preserve unrelated and completed records.

- For a matching unfinished batch or requested resume, stop before writing and report a checkout or branch mismatch even at the same HEAD.
- For a missing expected note, overlapping unfinished batches, ambiguous identity or incomplete legacy fields, follow [recovery](RECOVERY.md) before setup.
- For a matching `active` or `blocked` batch, reuse the note. Reconcile pending failure actions before any input wait. Recheck blockers before returning to `active`. Reconcile pending reviews, commits and tracker writes before retrying any step.
- On continuation of a `completed` batch, return the recorded result.
- Only a new explicit invocation without a matching unfinished batch starts a new record.

## Resolve reviews

For both review axes, resolve model and reasoning effort independently in descending priority:

1. Explicit user override for this run.
2. Saved batch value.
3. Target project's default.
4. Concrete host default reported by the runtime.

Before implementation or repair, verify that the host can apply both resolved values to reviewer launches. Ask only for missing or unsupported values. Never silently substitute a lower priority value for an unsupported selection. Save resolved values for subsequent reviews and re-reviews, preserving the actual settings of earlier launches.

## Save progress

For a new batch only, create a unique `active` note outside ticket commits in the project's task note or handoff location, defaulting to `.scratch/implement-tickets/`. Record identity, starting HEAD, staged, unstaged and untracked work to preserve, reviewer settings, required batch checks and the [completion condition](SKILL.md#finish). Report the absolute path.

Keep the current ticket, stage, evidence references, pending checks and next action recoverable from the note alone. Save before waits and turn boundaries. When user input or external change blocks progress, record `blocked`, the reason and what would unblock it. Report the path for continuation.
