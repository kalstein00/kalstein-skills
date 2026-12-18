---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.
---

If you already received the research assignment as a worker, perform it directly and return the cited findings to your caller. Never delegate the assignment again.

For a standalone request, start one **background agent** with a fresh context window when available. Pass the question, sources and output location. Otherwise do the same work directly.

Research procedure:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Produce one Markdown report citing each claim's source. Return it inline for read-only assignments. Otherwise save it at the caller's destination or in the repository's usual notes location and report the path.
3. Leave Git and tracker operations to the caller.
