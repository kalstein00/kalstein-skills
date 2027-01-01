## What it does

`ask-matt` recommends the next command for your situation. The [agent](https://www.aihero.dev/ai-coding-dictionary/agent) checks the relevant skill instructions, explains the choice in your language and stops. You decide when to run it.

## When to reach for it

Type `/ask-matt` when you know the outcome but need help choosing the next step. The agent never invokes this router automatically.

| Situation | Likely recommendation |
| --- | --- |
| You need a cited fact or comparison. | [research](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/research.md) checks primary evidence and reserves deep investigation for explicit requests. |
| You want a design interview and a plan | [grill-with-docs](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/grill-with-docs.md) records settled project terminology. [grill-me](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/grill-me.md) keeps the interview stateless. |
| You need to preserve decisions for future [sessions](https://www.aihero.dev/ai-coding-dictionary/session) | [to-spec](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-spec.md) captures decisions and open questions. |
| You need to assign or sequence independently verifiable outcomes | [to-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/to-tickets.md) can create [tickets](https://www.aihero.dev/ai-coding-dictionary/ticket) from the conversation or an existing [spec](https://www.aihero.dev/ai-coding-dictionary/spec). |
| You know what to build | [implement](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement.md) handles agreed work. [implement-tickets](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement-tickets.md) resumes an ordered batch. [implement-spec](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/implement-spec.md) manages a dependency graph. |
| You need test-first UI work | [ui-tdd](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/ui-tdd.md) covers web, Electron, native windows and terminal apps. |
| You have a failure or a candidate to inspect | [diagnose](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/diagnose.md) investigates a symptom without repair. [code-review](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/code-review.md) checks the candidate against standards and requirements. |

## Session boundaries

A fixed [token](https://www.aihero.dev/ai-coding-dictionary/token) count cannot tell you whether the next task fits. The router weighs the available [context window](https://www.aihero.dev/ai-coding-dictionary/context-window), expected work and signs that earlier decisions are getting lost.

| Option | When it fits |
| --- | --- |
| Continue | The next phase fits and still needs the original discussion. |
| Start fresh | The previous discussion is disposable and the next task is self-contained. |
| [Handoff](https://github.com/kalstein00/kalstein-skills/blob/main/docs/productivity/handoff.md) | Decisions need to travel to a different directory, tool, person or side task. |
| [Subagent](https://www.aihero.dev/ai-coding-dictionary/subagent) | An independent task benefits from a separate window and delegation is available and permitted. |
| Compact | The same session must retain important history but space is tight. Preserve decisions and their sources first. |

## Common questions

**Do I need to ask again after `/grill-with-docs`?**

No. The interview already ends with a recommendation. Both skills use the same [criteria](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/grill-with-docs.md#choosing-the-next-step). Ask again if something changes, such as handing the work to a different team.

**Why did the automatic list omit a skill I installed?**

Explicit-only commands can be absent from automatic discovery. The [plugin manifest](https://github.com/kalstein00/kalstein-skills/blob/main/.claude-plugin/plugin.json) lists the promoted set. The router covers that set only.

**Can it recommend skipping a step from the summary alone?**

It checks the relevant `SKILL.md` first. For example, skipping a spec can lose an agreed test boundary. The router should disclose missing instructions.

**Do I need tracker setup first?**

Only tracker-dependent workflows need a tracker. [Setup](https://github.com/kalstein00/kalstein-skills/blob/main/docs/engineering/setup-matt-pocock-skills.md) configures missing references. A conversation-only task can use its agreed scope directly.

## It's working if

- You get a command you can type, its rationale and the decision that comes first.
- Session advice preserves needed decisions and evidence.
- A recommendation leaves the work and tracker unchanged.

## Where it fits

Use the router before selecting a workflow or at a decision between phases. When you already know the skill, invoke it directly.
