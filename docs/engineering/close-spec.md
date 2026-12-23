## What it does

Verify actual acceptance evidence and close only the authorized tracker target. A commit or closed child issue alone does not establish completion. UI acceptance carries the actual journey, required tests and inspected captures through closure.

## When to reach for it

Type this skill or request completion verification or closure of a named ticket/spec.

## Prerequisites

The target project and the inputs/authority required by the owning task. Preserve its existing setup and documentation.

## Common questions

**Does implementation automatically close every related issue?**

Standalone `implement` leaves the issue open. An explicitly invoked `implement-tickets` batch authorizes the current session to close each supplied implementation ticket after verifying its acceptance. The batch supplies the ticket, evidence and deferred checks. The session reuses a matching completion comment and confirms the resolution and labels before advancing. The parent PRD/spec stays open. An explicitly invoked `implement-spec` has its own ticket-and-parent close-out scope. Missing required acceptance leaves the affected work incomplete.

## It's working if

- The completion record maps acceptance to implementation and verification.
- After an authorized mutation, the resulting tracker state is read back.

## Where it fits

This is a reusable capability or focused standalone workflow. It works with [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) for the neighboring responsibility. [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) maps the full workflow.
