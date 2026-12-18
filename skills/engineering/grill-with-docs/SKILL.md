---
name: grill-with-docs
description: Interview the user about a design, record domain decisions, and recommend a next step with the plan.
disable-model-invocation: true
---

Call the Skill tool separately with "grilling" and "domain-modeling". When the harness has no Skill tool, read the bundled [grilling](../../productivity/grilling/SKILL.md) and [domain-modeling](../domain-modeling/SKILL.md) instructions directly.

1. Read the relevant domain sources and prior agreements. Reuse settled decisions and interview in rounds only on open questions or conflicting evidence. Treat answers such as "yes" or "start with X" as design decisions for the plan. Record settled terms and qualifying ADRs through domain modeling when writes are allowed.
2. Read the shared [plan routing criteria](../ask-matt/PLAN-ROUTES.md) before handing off. If a prototype or multi-session design effort is needed to finish the plan, report the unresolved decision, recommend the appropriate next step and stop. For documentation alone, summarize the agreed model and documents updated, then stop.
3. Once the user confirms the shared design, present a reviewable plan in chat. Include the agreed scope, work order, acceptance criteria, verification approach and deferred decisions. End with one recommended route and its reason using the shared criteria. Save a separate plan file only when the user requests it and writes are allowed.

Limit edits to design documentation. End the turn at the handoff. Each next phase requires a separate user request afterward, even when the user agreed to start with a particular feature during the interview.
