# Implement, review and commit

Reuse the caller's current ticket, announced title and starting baseline. Fetch any missing or stale ticket details and state the title if still needed. If the reference is ambiguous, ask.

Apply the candidate evidence rules and route selection in [EXECUTION.md](EXECUTION.md). Reuse already accepted scope and test seams rather than asking for them again.

Before behavior-sensitive edits, complete the execution contract's [function-use check](EXECUTION.md#before-behavior-sensitive-edits). Reuse established evidence, reconcile stale instructions, and resolve dependency/source versions, callee defaults, preconditions, and completion guarantees relevant to the intended call.

Run affected typechecking and focused tests for the changed behavior. Run a full test suite only when the release workflow requires it or the user explicitly requests it. Direct documentation/metadata work uses relevant package checks. In a batch, keep ticket-specific acceptance, required E2E, and live evidence with the ticket. Update affected canonical documentation before review.

Once done, call the Skill tool with "code-review" to review the complete candidate against the recorded starting point and the source ticket or conversation requirements. On hosts without the Skill tool, read and apply the bundled `code-review` instructions. Include staged, unstaged, and new task files. Forward caller-supplied review model and effort settings for both axes, including follow-up reviews. For `implement-tickets`, use the concrete checkpointed values in the actual spawn parameters. Record reviewer identities and effective launch settings in the checkpoint and reconcile any in-progress reviews before relaunching them. Resolve in-scope findings and refresh affected checks before committing.

Commit your work to the current branch. In `implement-tickets`, first save the reviewed candidate, acceptance evidence, and pending commit stage in the checkpoint, then verify that the actual branch matches the supplied batch branch. Report a mismatch and leave the commit pending on the recorded branch.

For batch tickets, return the scoped commit and evidence to the calling workflow for tracker delivery.
