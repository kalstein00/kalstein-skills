---
name: pr
description: Write or revise a pull request body with evidence and merge risk. Excludes publication and PR review.
metadata:
  credits:
    skill: show-me
    author: Dex Horthy
    organisation: Humanlayer
    url: "https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md"
---

Write only the PR body. Follow the project's required template and language. Otherwise use the user's language and the headings below in order. Fold the same facts into existing fields once. Use the project's domain terms, following its configured glossary or context map. Keep identifiers exact. Leave publication to the caller.

## Summary

Show the smallest useful view of the change beside a brief explanation. Choose a diff for a localized edit, a tree for ownership or calls, pseudocode for logic, or a diagram for interactions. Include a whole block when order or a copyable shape matters. Consult [examples](EXAMPLES.md) only for formatting help.

## Evidence

Use actual results for this candidate. Give before and after when observed. Disclose missing checks or unavailable baselines.

- **Behavior:** name the scenario, expected outcome and observed test or runtime result. Include the failing and passing assertion for repairs.
- **UI:** follow [the UI evidence protocol](../ui-tdd/EVIDENCE.md). Include the actual target, actions, observed outcome and inspected captures with access limits. A still alone cannot establish interaction or persistence. Upload only with authority.
- **Documentation or metadata:** give applicable link, manifest or content checks and their results.

## Merge Danger

State **Door** (one-way or two-way) and **Blast Radius** (affected consumers or flows and what could break). Account for irreversible effects such as data loss even when the commit itself can be reverted.
