---
name: domain-modeling
description: Resolve conflicting domain terms, refine a project glossary or CONTEXT.md, or record architectural decisions. Exclude passive lookups.
---

# Domain Modeling

Use this skill for changing terminology and recording decisions. For a lookup, read the project's vocabulary directly.

## Resolve ownership

Follow project instructions and the relevant domain map (such as `CONTEXT-MAP.md` or `GLOSSARY-MAP.md`) to the owning document. Preserve existing `CONTEXT.md`, glossary, ADR location, scope, format and documentation language. Do not create a parallel glossary or migrate files without an explicit decision. If owners conflict, resolve that conflict before writing.

For an unconfigured project, default to `GLOSSARY.md` and `docs/adr/`. In a mapped project, place local terms and decisions in the owning context and system-wide decisions at the project level. Create missing files only for an authorized entry at the resolved location.

## During the session

- Surface conflicts with accepted definitions. Propose distinct names for overloaded terms, such as Customer and User for different meanings of "account".
- Test relationships with concrete edge cases. Compare claims to code and raise discrepancies, such as a promised partial cancellation when only whole orders can be cancelled.
- Once a term is settled and writes are authorized, record it immediately in the owning document. Keep glossary entries focused on domain meaning and preserve unrelated content. Default to [the glossary format](GLOSSARY-FORMAT.md) only when the project has none.
- In a read-only discussion, return proposed wording and its destination without editing.

### Offer ADRs sparingly

Only offer to create an ADR when all three are true:

1. **Hard to reverse**: the cost of changing your mind later is meaningful
2. **Surprising without context**: a future reader will wonder "why did they do it this way?"
3. **The result of a real trade-off**: there were genuine alternatives and you picked one for specific reasons

If any condition is missing, skip the ADR. Record accepted decisions only with authority. Use [the ADR format](ADR-FORMAT.md) when the project has none.
