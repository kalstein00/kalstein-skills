---
name: implement
description: "Implement a piece of work based on a spec or set of tickets."
disable-model-invocation: true
---

Implement the work described by the user in the spec or tickets.

Follow the [shared implementation procedure](WORKFLOW.md) in this session before delivery.

For a standalone GitHub ticket, this invocation authorizes posting one completion comment to that ticket after verification, review, and commit. Include the implemented outcome and acceptance results, verification commands/results and material skip/retry counts, commit/branch and local-versus-published state, documentation, evidence references, and remaining limits. For UI work, include the performed journey, observed result, candidate/build identity, and inspected screenshot references. Identify local-only artifacts and their access/retention limits; image uploads require separate authority. Reuse an existing matching comment on recovery.

For that standalone GitHub comment, use the target project's tracker tooling and read back the posted comment before reporting delivery. Reconcile an uncertain write against comment history before retrying. If posting or confirmation fails, preserve the implementation evidence and report tracker delivery as incomplete. Include the confirmed comment URL in the final response. Conversation-only work needs no ticket or tracker comment.

Leave issue state and labels unchanged. Issue closure requires a separate user request or an explicitly invoked orchestrator that owns closure; push and PR publication retain their separate authority.

Report changed behavior, verification, documentation, commit/delivery state, and unresolved gaps. For a visible UI change, leave an inspected screenshot of the actual final app in a retained task artifact location and provide its reopenable path in the final response. Show the result inline when supported and name the UI state it shows. Apply the [UI evidence protocol](../ui-tdd/EVIDENCE.md) to the capture and reuse the image from live verification while it still represents the final result. For UI behavior work, also report the performed journey, observed outcome, and candidate identity. Required live proof that is missing leaves the task incomplete. Push and tracker closure follow the user's established authority separately.
