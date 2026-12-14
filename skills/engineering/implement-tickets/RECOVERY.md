# Recover a batch

Follow conversation and handoff references to older paths. Search local task notes, including untracked ones, for the ticket URLs. If a requested or previously identified record remains missing, ask for the original path before creating anything.

Resolve overlapping unfinished records and ambiguous matches before writing. Apply the [checkpoint identity rules](CHECKPOINT.md#find-the-record-before-writing) to recovered records before updating them.

For an older unfinished note, reconcile its stage, commits, evidence, outstanding checks and blockers with Git and tracker readback. Recover missing fields from those sources first. Resolve only remaining uncertainties before updating the original note. Preserve reviewer settings, evidence and stricter requirements. Add the [completion condition](SKILL.md#finish) if absent and report the absolute path.

Apply Finish only when proven. Closed tickets can still have outstanding batch checks. Otherwise resume the same [checkpoint](CHECKPOINT.md) as `active` at the first outstanding step or `blocked` with its unresolved dependency.
