## What it does

`to-spec` turns the conversation into a [spec](https://www.aihero.dev/ai-coding-dictionary/spec) that preserves agreed outcomes and separates open decisions.

It normally publishes one issue, reusing the conversation, project glossary and ADRs without repeating the interview. A draft-only request keeps the result out of the tracker.

## When to reach for it

You invoke this by typing `/to-spec`; the [agent](https://www.aihero.dev/ai-coding-dictionary/agent) won't reach for it on its own.

Use it when a decision record needs to survive the current [session](https://www.aihero.dev/ai-coding-dictionary/session), especially when several tickets will share it.

| Where you are | What to run |
| --- | --- |
| You haven't decided anything yet | [grill-with-docs](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/grill-with-docs.md) first |
| Decided, and the work fits one [context window](https://www.aihero.dev/ai-coding-dictionary/context-window) | [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md): skip the spec |
| Decided, and the work spans several sessions | `/to-spec`, then [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md) |
| A [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) map has cleared | `/to-spec #<map_issue>` |

## Prerequisites

Publication uses the tracker and role mapping configured through [setup-matt-pocock-skills](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/setup-matt-pocock-skills.md). You can draft a spec without a tracker.

## The spec is a decision record

The spec exists because context windows end. You settled many things while [grilling](https://www.aihero.dev/ai-coding-dictionary/grilling): the shape of the solution, the choices you argued through, and what you deliberately refused. All of that is in one conversation that you are about to clear. The spec keeps it.

So the spec does not validate or decide anything. It records what you decided, in your project's own vocabulary, so a fresh session can pick up the work without you explaining it again. If the spec states something you never said, that is a defect.

## Seams before prose

The spec reuses agreed public checks and explains what each one can catch. Proposed boundaries stay open until confirmed. For UI behavior, the testing decisions include real user actions and the evidence needed from the final app.

Other skills use those agreed seams later. [tdd](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/tdd.md) works only at seams you agreed in advance. [code-review](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/code-review.md) reviews the diff against the spec, so a seam nobody agreed to shows up as a review finding. Both connections go through this document. That is why you should take the seam conversation seriously here, and not leave it for implementation.

## Common questions

**Where did `/to-prd` go?**
It is this skill, renamed in v1.1. "Spec" is now the one term used throughout, and the old `to-prd` slug no longer works, so reinstall under the new name. The old vocabulary is replaced by the pair *spec* and *tickets*. The spec is the destination and the decisions that fix it. The [tickets](https://www.aihero.dev/ai-coding-dictionary/ticket) are the steps that get there. If you change direction, delete the unfinished tickets and keep the spec.

**Will a polling agent pick up the whole spec?**
Only a fully decided spec that can be implemented and verified on its own qualifies for `ready-for-agent`. A draft lists the decisions that block implementation. A parent awaiting a breakdown leaves the ready label to the approved tickets.

**Why not go straight from grilling to `/to-tickets` and skip the spec?**
Often you should. The spec is worth its step only on multi-session work. Its value is that the tickets are disposable and the spec is not. Each ticket is sized for one fresh context window and then gets deleted or closed, while the spec stays as the one place that records the reasoning behind them. On a single-session change, that gives you nothing, and you pay for an extra synthesis step where the [model](https://www.aihero.dev/ai-coding-dictionary/model) can drift. Go from grilling to `/implement`.

**I just finished a wayfinder map. What do I feed it?**
Give it the main map issue, `/to-spec #<map_issue>`, not the individual decision tickets. [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) produces decisions spread across a map, not deliverables. `to-spec` collapses them into one document you can build from. If you loop the map straight into `/implement`, you lose that step.

**Is the spec for me to review, or is it just for the agent?**
Mostly for the agent, and it reads that way: complete, dense, and full of references. Read the seams and the out-of-scope section. In those two places, a wrong decision is cheapest to catch now and most expensive to find later. People do complain about reading the whole thing, and there is no summary mode. But if the spec surprises you, the grilling was too shallow; the spec is not too long.

**Do I keep the spec frozen once tickets start, or let the agent rewrite it?**
Nothing keeps it in sync. In practice it is a snapshot of what you knew at that moment, and it goes out of date the first time implementation teaches you something. Treat it as disposable after the work ships. Your `GLOSSARY.md` and ADRs are the files meant to last. If you learn something during implementation that should last, put it there, not in an edited spec.

**My work is a refactor or a module boundary, not a feature. Does the template fit?**
Describe the affected public behavior and constraints under implementation and testing decisions. Include only user outcomes that actually follow from the agreed scope.

**Will it check the tracker for related work, or cite the ADRs it's respecting?**
The spec links relevant ADRs and durable decisions so a fresh worker can recover the reasoning. A search for overlapping tracker work is a separate task.

**`/to-tickets` couldn't read my spec: it kept truncating.**
A tracker issue may not return a very large spec in full, and there is no local copy to use instead. To fix this, do not [clear](https://www.aihero.dev/ai-coding-dictionary/clearing) or [compact](https://www.aihero.dev/ai-coding-dictionary/compaction) between `/to-spec` and `/to-tickets`. Run them in the same window, and `/to-tickets` never has to fetch the spec again.

## It's working if

- It starts writing instead of asking you a new round of questions.
- Accepted test boundaries carry forward. You can tell which decisions still prevent implementation.
- It uses your project's nouns, not generic product-management boilerplate.
- You remember making every decision in it. It invented nothing to fill a section.
- The out-of-scope section lists real things. The things you refused are usually the most useful lines on the page.

## Where it fits

`to-spec` is a step in the main build chain, but only on the multi-session branch of it:

```txt
grill-with-docs → to-spec → to-tickets → implement → code-review → retro
```

Upstream, [grill-with-docs](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/grill-with-docs.md) makes the decisions that this skill only records, and a finished [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) map joins the chain here. Downstream, [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md) cuts the spec into tracer-bullet tickets for [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) to build. When you're unsure which skill or flow fits, [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) routes you.
