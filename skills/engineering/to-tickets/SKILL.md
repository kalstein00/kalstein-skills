---
name: to-tickets
description: Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).
disable-model-invocation: true
---

# To Tickets

Break a plan, spec, or conversation into a set of **tickets**: tracer-bullet vertical slices, each declaring the tickets that **block** it.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Gather context

Work from whatever is already in the conversation context. If the user passes a reference (a spec path, an issue number or URL) as an argument, fetch it and read its full body and comments.

### 2. Explore the codebase (optional)

If you have not already explored the codebase, do so to understand the current state of the code. Ticket titles and descriptions should use the project's domain glossary vocabulary, and respect ADRs in the area you're touching.

Look for opportunities to prefactor the code to make the implementation easier. "Make the change easy, then make the easy change."

### 3. Draft vertical slices

Choose the smallest independently verifiable end-to-end outcomes. Each **tracer bullet** crosses only the layers its outcome requires and fits one fresh context window. Explain why each split is useful. Put necessary prefactoring first. Name only genuine blockers, so unrelated slices can start independently.

For a wide mechanical refactor that cannot land in vertical slices, expand the old interface to support both forms, migrate callers in batches by blast radius, then remove the old form once every batch lands and no callers remain. Each migration depends on expansion. The removal ticket depends on every migration batch. If batches cannot stay green separately, use one integration branch and a final integrate-and-verify ticket blocked by all required changes. Identify which evidence must wait for integration.

### 4. Check the handoff and quiz the user

Apply [the ticket handoff contract](../implement/TICKET.md) to every ticket before presenting the breakdown. Preserve source references, accepted decisions and exclusions, prerequisites, observable acceptance criteria, and verification boundaries for UI and non-UI work. Select verification by actual behavior under [the execution contract](../implement/EXECUTION.md). Recover existing agreements before raising an unresolved decision.

For each affected behavior boundary, ask what could pass the normal-path check and still fail for a user or consumer. Consider lifecycle and restore ordering, observable UI completion, and shipped runtime or public compatibility when the change touches those boundaries. If the current check would miss a concrete failure that matters to acceptance, extend the existing **Verification** entry with the triggering input or starting state, the observation that distinguishes pass from fail, and the earliest existing stage that can verify it. Reuse an existing check when it exercises that condition. Put checks that require a combined candidate or a release artifact with the stage that can produce it, and preserve any ticket acceptance that depends on that evidence. Leave **Verification** as written when its existing checks cover the changed boundary.

For UI behavior or layout, append **UI verification** using [the journey requirements](../ui-tdd/EVIDENCE.md#define-the-journey-in-the-ticket). Preserve the required target, build and runtime tools. Require actual app operation, inspected captures and delivery of actions, results and evidence links. For literal copy, follow the direct route's appearance checks in the execution contract.

Present a numbered breakdown with title, outcome, blockers, source and decision references, acceptance and verification boundaries including applicable catch/miss limits. Ask about granularity, blocking edges and any merges or splits. Iterate until the user approves the breakdown and handoff. Reuse prior agreements. Only approved tickets that satisfy the contract can be marked ready.

### 5. Publish the tickets to the configured tracker

Render each approved ticket from the same handoff. Use a short title, **What to build** from the user's perspective, **Source and decisions**, **Prerequisites**, **Acceptance criteria** as checkboxes, **Verification** and any **UI verification**. Follow [TICKET.md](../implement/TICKET.md) for content and stable sources. Inline a prototype excerpt only when it conveys an accepted decision more precisely than prose. Cite its source.

Publish blockers first. Use the project's tracker and label mapping.

- **Local:** one file per ticket at `.scratch/<feature-slug>/issues/<NN>-<slug>.md` starting at `01`. Use `# <NN>: <Ticket title>`, **Blocked by** with numbers and titles or `None (can start immediately)`, and **Status** with the mapped `ready-for-agent` value.
- **Remote:** create one issue per ticket. Use native blocking relationships when supported and omit duplicate blocker text. Otherwise include **Blocked by** with real issue references or `None (can start immediately)`. For an existing source issue include a **Parent** reference and establish the sub-issue relationship via the tracker. Apply the mapped `ready-for-agent` label unless instructed otherwise.

Leave parent content and state unchanged. Stop after publication.
