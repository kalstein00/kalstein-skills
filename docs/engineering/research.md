## What it does

`research` answers a factual question or compares options in concise Markdown. Each claim links to the [primary source](https://www.aihero.dev/ai-coding-dictionary/primary-source) that can establish it. A single specification can settle a default. Several articles repeating one benchmark still supply just one measurement.

## When to reach for it

Select `@research` in ChatGPT or `$research` in Codex, or let the [agent](https://www.aihero.dev/ai-coding-dictionary/agent) select it when the task fits. The plugin may show a namespace. In Claude Code, type `/research`.

| Question | Route |
| --- | --- |
| What does the specification guarantee? | Quick checks the relevant version and stops once the fact is clear. |
| Which option fits our constraints? | Standard compares options on the same criteria and checks what could overturn the conclusion. |
| Can you investigate this in depth? | Deep runs only on request and checks competing explanations. |
| Does our pinned library match its copied docs? | [library-docs](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/library-docs.md) checks that contract. |
| Will this improve performance on our device? | Research can identify the missing measurement. [prototype](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/prototype.md) can test variants. |

## Common questions

**How do I keep the investigation small?**

Name the version, target environment or decision that matters. Quick allows one clarification lookup. After the initial evidence, Standard allows one focused follow-up and Deep allows two across the whole question. These are ceilings. A settled answer or a pass that adds nothing ends the search early. You can ask for a tighter limit.

**Do I need a paid search API or a local checkout?**

No. The same instructions work with built-in search, supplied documents or accessible code. If search or a requested source is unavailable, the answer identifies the gap and uses what can be checked. A citation can point to a section of your attachment.

**Can a community post count as evidence?**

A dated report documents the writer’s experience. A vote count cannot establish how often a failure occurs. Similarly, a paper and its preprint may describe the same participants. The answer should tell you when independent evidence conflicts.

**Where does the result go?**

- Chat-only and read-only requests return the answer inline.
- File output uses your destination or the repository’s usual notes location. If unavailable, the answer stays in chat and identifies any missed file request.

**Who handles a delegated question?**

The assigned worker reads directly and returns its findings. Standalone work can use one [subagent](https://www.aihero.dev/ai-coding-dictionary/subagent) for substantial independent reading or on request. If delegation is unavailable, the current agent does the reading. Git and tracker updates stay with the caller.

## It's working if

- A straightforward lookup ends with the answer and a citation you can check.
- A comparison explains which evidence could change the result and where it applies.
- An unresolved question identifies the missing source or smallest useful measurement.

## Where it fits

Use `research` on its own or for a [wayfinder](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/wayfinder.md) research ticket. Bring the findings to [grilling](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/grilling.md) for a decision. See [ask-matt](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ask-matt.md) for the wider workflow.
