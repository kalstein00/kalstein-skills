## What it does

`grill-with-docs` interviews you about a design, records agreed domain terms and qualifying architectural decisions, and ends a feature discussion with a plan and one recommended next step. You decide when to start it. Each round builds on the decisions you confirmed in the previous round. The interview reuses prior agreements and revisits them when evidence conflicts.

When writes are allowed, settled terms go into the owning domain document. Decisions that are hard to reverse, surprising without context and involve a real trade-off qualify for an ADR. The plan stays in chat unless you request a separate file.

## When to reach for it

You invoke this by typing `/grill-with-docs`, and the agent won't reach for it on its own.

Reach for it at the start of a change, in a repo, when the plan is still fuzzy and the words for the thing are not settled yet. It is the single-session tool. Which grilling skill you want depends on what is in front of you:

| What you have | Reach for |
| --- | --- |
| You aren't working in a working directory at all | [grill-me](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/grill-me.md) |
| A repo, and a change you can settle in one session | `grill-with-docs` |
| Interdependent design decisions that take multiple sessions to resolve | [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) |
| A repo with no domain docs at all, and no particular feature in mind | `grill-with-docs`, aimed at the repo rather than a change |
| A decision blocked on knowledge in someone else's head | [to-questionnaire](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/to-questionnaire.md) |

The wayfinder split comes down to session count: `/grill-with-docs` for single-session planning, `/wayfinder` for multi-session planning.

## Prerequisites

Follow the project’s existing domain map and ADR conventions. If no layout exists, the defaults are `GLOSSARY.md` and `docs/adr/`. In a read-only discussion the agent can propose wording without changing files.

The skill relies on two bundled skills for the interview and the domain records. [grilling](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/grilling.md) · [domain-modeling](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/domain-modeling.md)

## Choosing the next step

The plan covers scope, order, acceptance criteria, verification and deferred decisions. Its last lines name the route and explain which part of your plan justifies it. A [spec](https://www.aihero.dev/ai-coding-dictionary/spec) keeps decisions available to future readers. [Tickets](https://www.aihero.dev/ai-coding-dictionary/ticket) let you assign, sequence and verify separate outcomes. You can need either, both or neither.

| What the interview established | Recommended route |
| --- | --- |
| You can add a setting and verify it after restarting the app in this session | `/implement` |
| Another team needs the agreed rounding rules later, but the work is one change | `/to-spec` → `/implement` |
| Search and export can ship separately and an existing spec covers shared permissions | `/to-tickets` |
| A staged migration needs a shared recovery policy and separately verified releases | `/to-spec` → `/to-tickets` |
| You need to try two interactions to decide which one works | [`/prototype`](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/prototype.md) |
| Resolving the design decisions will take several sessions | `/wayfinder` |

## Common questions

**Do I always run `/to-spec` and `/to-tickets` after the interview?**

No. [Implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) can work directly from the agreed plan. You can also use [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md) to split the conversation directly. Each command in a suggested sequence is yours to start separately.

**What if I only wanted to document the domain?**

The session ends with a summary of the agreed model and documents updated. It omits build advice.

**Should I use this or `/wayfinder`?**
Use this if you can settle the design in one session, even if the build takes several. [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) maps interdependent decisions when the design itself needs several sessions.

**It ran, but no `GLOSSARY.md` and no ADRs appeared.**
Check whether there were new terms or qualifying decisions and whether writing was allowed. The project may already keep terminology in `CONTEXT.md` or a mapped file.

**It asked everything at once, with no recommendations, and never mentioned `GLOSSARY.md`.**
Ask the agent which dependencies it loaded. The interview structure comes from `grilling`, and the glossary and ADR rules come from `domain-modeling`.

**Can I point it at an existing repo that has no docs at all?**
Yes. This is the right skill for a codebase with no ADRs, no domain language and no design principles: invoke it and say "help me document my repo". Users often pair it with [improve-codebase-architecture](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/improve-codebase-architecture.md) for building or repairing a `GLOSSARY.md`. Expect to steer it. It reads code and asks you about what it finds, and you decide which of the words already in the codebase are the right ones.

**If I say “yes, start with this pilot,” does it start building?**
That answer sets the first step in the plan. Review the plan in chat, then explicitly request the next phase in a separate message. A request to write a spec starts spec work, and a request to implement starts implementation.

**Why is it called that?**
Nobody is happy with the name. There is an open suggestion to rename it `grill-domain-model`, which describes the behaviour more accurately. Nothing has moved on it. If a rename ever lands, the docs page moves with it and the URL changes.

## It's working if

- The feature plan ends with one route and a reason you recognize from the discussion.
- A blocking decision is named before the skill recommends building.
- No implementation, prototype or tracker work starts at the handoff.
- Settled terms reach the configured document when writes are allowed.
- The glossary reads as pure vocabulary (your project's words with tight definitions) and contains no implementation detail or spec-like prose.
- Questions the codebase can answer get answered by reading the codebase, not asked of you.
- You get few or no ADRs, and the ones you get are decisions you would be annoyed to have to argue again.
- It challenges a word you used because your existing glossary defines it differently.

## Where it fits

Use `grill-with-docs` to settle a design. [Ask Matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) uses the same criteria if you return later to choose the next step. Use [to-spec](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-spec.md) to preserve the decisions without repeating the interview.
