## What it does

`research` follows each claim back to its [primary source](https://www.aihero.dev/ai-coding-dictionary/primary-source) and produces cited Markdown.

A standalone run normally leaves one file in the repository. Read-only and chat-only requests receive the report inline.

## When to reach for it

Type `/research`, or the [agent](https://www.aihero.dev/ai-coding-dictionary/agent) reaches for it automatically when a task turns into reading legwork.

Reach for it when the next step is *finding something out* from outside the working directory (how a third-party API behaves, what a spec says, whether a version claim holds), and you'd rather not stall your own thread doing the reading. What you need decides which skill:

| What you need | Reach for |
| --- | --- |
| An external fact a decision is waiting on | `research` |
| A decision made *with* you, by interview | [grilling](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/grilling.md) |
| A durable architecture decision, written into `GLOSSARY.md` and ADRs | [grill-with-docs](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/grill-with-docs.md) |
| To find out whether an approach works in your codebase | [prototype](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/prototype.md) |
| A plan too big to hold in one session | [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) |

The line between `research` and `grill-with-docs` is the **shelf life of what comes back**. Research produces short-lived facts, such as what this library's auth mechanism does as of this week. An ADR records a decision you keep. If what you are producing is a decision rather than a fact, you are [grilling](https://www.aihero.dev/ai-coding-dictionary/grilling), not researching.

## Delegated legwork

The agent reads directly for focused questions. A standalone request can use one background agent when you request delegation or when substantial independent reading benefits from parallel work or a separate context. If delegation is unavailable, the current agent does the reading and flags any unmet request.

An assigned worker handles its own question. The caller coordinates any Git or tracker updates.

The caller can specify an output location. Otherwise the skill uses the repository’s notes convention when saving a file.

## Common questions

**It spawned a second research agent. Is that meant to happen?**

No. [Issue #530](https://github.com/mattpocock/skills/issues/530) describes duplicate research runs. In this fork, an assigned [subagent](https://www.aihero.dev/ai-coding-dictionary/subagent) follows the research procedure directly.

This is an instruction to the worker. The host controls which tools are actually available.

**Where should the file live, and should I commit it?**

The skill puts the file where the repo already keeps notes and has no further opinion. The community view is mostly settled: keep ADRs, not research files. One Discord thread on this question put it most clearly: "ADRs yes. Everything else archive or delete after done. It otherwise becomes cruft of work and can poison future repo reads if you've drifted away from the spec/research." A research file records what was true on the day it was written, so a stale one is worse than none. On balance, these files don't belong in git, and there is no standard home for them. People use Obsidian, a separate knowledge repo, or the issue tracker instead.

**What counts as a "high-trust" primary source, and who decides?**

The [model](https://www.aihero.dev/ai-coding-dictionary/model) does. The skill names the *kinds* of source that qualify (official docs, source code, specs, first-party APIs), and there is no allowlist, no domain gate, and no verification pass. This was the loudest objection when the skill was first proposed, and nobody has answered it publicly: "Five research subagents pointed at junk just gives you five confident wrong answers faster. How are you gating what counts as high-trust sources?" Your only protection is the citation on each claim. Follow two or three of them. If they land on a summary of the thing rather than the thing, the run failed.

**Does a later session reuse what an earlier run found?**

No. Nothing loads a past research file automatically. The file stays in the repo until a human or a skill points at it. This was the strongest early challenge to the design: "the value's the markdown becoming context the agent re-reads later, not the fetch itself. A write-once dead file is just a fancy search." The shipped skill does not solve it. In practice, the file is useful only when you feed it into the next step yourself: attach it to a spec, quote it into a grilling session, point a [ticket](https://www.aihero.dev/ai-coding-dictionary/ticket) at it.

**Why not just ask the agent to go read the docs?**

A simple question may need only a direct answer. Use this skill when the decision needs a reusable explanation with a source for each claim.

**When does it stop reading?**

The skill has no stopping criterion. This shows up as two complaints that look opposite but have the same cause: agents that go far too deep, and agents that cover a topic broadly but miss the one detail that mattered. One practitioner put it as "deep-research skills are a bit too deep sometimes. And telling an agent to research usually results in missing crucial details." You have to set the scope. A narrow, answerable question (one API, one behaviour, one version claim) comes back far better than "research X".

**`/wayfinder` created research tickets. Do I resolve those myself?**

Wayfinder assigns eligible research tickets once. Each worker returns cited findings, and the parent records the answer in the tracker. A blocked ticket waits until its prerequisites are resolved.

## It's working if

- Quick questions get direct lookups. An assigned researcher completes the work without starting another researcher.
- A read-only assignment returns cited Markdown without a file write.
- When a file was requested, you get one file and its path.
- Every claim in it carries a link, and following two at random lands you on an official doc, a spec, or the source file itself, not on someone's write-up of it.
- You can make the decision from the findings or see which fact remains unknown.

## Where it fits

Use `research` on its own or to inform [grill-with-docs](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/grill-with-docs.md) or [to-spec](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-spec.md). [Wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) uses it for research tickets. See [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) for the larger workflow.
