---
name: wait-what
description: "Stop. That last message did not land: re-pitch it."
disable-model-invocation: true
---

Pause the task and explain the last message again in the user's requested language, otherwise the conversation language. In Korean, use short, natural Korean sentences. Give the missing context, the main point and why it matters. Preserve uncertainty and exact technical identifiers.

Use the project's terms from its configured glossary or context map, including `CONTEXT.md` or `GLOSSARY.md`. Without a source, use familiar words and briefly define necessary jargon. Stop after the explanation.
