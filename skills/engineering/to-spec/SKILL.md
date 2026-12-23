---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

Use the project tracker and role mapping for publication. If configuration is missing, prepare the draft and identify the missing setup before publishing. Draft-only work needs no tracker.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Reuse [accepted test boundaries](../implement/TICKET.md#accepted-test-boundaries) from the conversation and linked decisions. For each behavior, identify what the public check observes and misses. Mark new or materially changed boundaries as proposals until confirmed. Use proportionate direct checks for non-behavioral changes.

3. Synthesize the spec using the template. Record unresolved product choices, contradictory requirements and unconfirmed test boundaries under Open decisions. Explain what each blocks. Keep these separate from accepted scope and avoid reopening settled questions.

4. Honor draft-only requests without tracker writes. Otherwise publish to the configured tracker. Mark an unresolved spec as a draft in its body and withhold `ready-for-agent`, including any mapped label or local status. Apply readiness only to a fully decided, independently executable spec that satisfies the [handoff contract](../implement/TICKET.md). Leave parent specs awaiting decomposition off the implementation queue. Their approved slices receive readiness through `/to-tickets`.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

Number the distinct user outcomes supported by the agreed scope. Use this format:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

Combine duplicates and omit speculative features.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Link relevant ADRs and other durable decision records. Avoid prescribing implementation paths, line numbers or code snippets that can go stale.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

For UI outcomes, record the `ui-tdd` feature/regression route, agreed public/E2E seams, required build and runtime for each surface, prerequisites, normal user journey and relevant alternate states. Apply [the UI evidence protocol](../ui-tdd/EVIDENCE.md) to specify final app operation and inspected captures, including pixel inspection for screenshots. Carry project requirements through mixed UI/logic work under one UI workflow. Keep UI labels in the target project's required language. A literal copy-only change uses proportionate direct verification.

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Open decisions

List unresolved questions, their impact and the decision needed to proceed. Omit this section when settled.

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>
