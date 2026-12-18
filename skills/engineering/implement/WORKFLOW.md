# Implement, review and commit

Reuse the caller's current ticket, announced title and starting baseline. Fetch any missing or stale ticket details and state the title if still needed. If the reference is ambiguous, ask.

Apply [EXECUTION.md](EXECUTION.md) once through route selection, pre-edit checks, candidate verification and documentation. Use the same evidence record for review and delivery. Resolve missing or stale observations before claiming acceptance.

Once done, call the Skill tool with "code-review" to review the complete candidate against the recorded starting point and the source ticket or conversation requirements. Use the execution contract fallback when unavailable. Supply the complete candidate and evidence record. Forward caller-supplied review model and effort settings for both axes, including follow-up reviews. For `implement-tickets`, have `code-review` start both independent reviewers, each with a fresh context window and concrete checkpointed values in the actual spawn parameters. Record reviewer identities and effective launch settings in the checkpoint and reconcile any in-progress reviews before relaunching them. Resolve in-scope findings, refresh affected verification and review, and leave the commit pending while required gaps remain.

Commit your work to the current branch. In `implement-tickets`, first save the reviewed candidate, acceptance evidence, and pending commit stage in the checkpoint, then verify that the actual branch matches the supplied batch branch. Report a mismatch and leave the commit pending on the recorded branch.

For batch tickets, return the scoped commit and evidence to the calling workflow for tracker delivery.
