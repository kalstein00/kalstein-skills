---
name: tdd
description: Build or repair non-UI behavior test-first at agreed public seams. Use for RED/GREEN and red-green-refactor requests and behavior-driven integration tests.
---

# Test-Driven Development

TDD is the red → green loop. This skill is the reference that makes that loop produce tests worth keeping: what a good test is, where tests go, the anti-patterns, and the rules of the loop. Every section applies on every cycle: consult them before and during the loop, not after.

When exploring the codebase, read the relevant project-configured glossary (`GLOSSARY.md`, an existing `CONTEXT.md`, or its context map) so test names and interface vocabulary match the domain language, and respect ADRs in the area you're touching.

Before behavior-sensitive function use, apply the shared [function-use check](../implement/EXECUTION.md#before-behavior-sensitive-edits). Reuse the caller's valid contract evidence and agreed seam; a relevant misuse counterexample belongs in this same RED/GREEN loop.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

See [tests.md](tests.md) for examples and [mocking.md](mocking.md) for mocking guidelines.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

**Test at agreed public seams.** Before writing a test, record its boundary and catch/miss limits. Reuse the boundary when it is already accepted; seek confirmation only when it is missing or materially changed.

Apply [the ticket handoff contract's accepted test boundaries](../implement/TICKET.md#accepted-test-boundaries) to recover agreement from the spec, ticket, or earlier confirmation. A worker returns an unresolved seam decision to its dispatching parent; standalone work confirms it with the user. UI/mixed outcomes use `ui-tdd` as the outer workflow, which retains final live evidence; this reference does not start a second lifecycle.

When confirmation is needed, ask: "What's the public interface, and which seams should we test?" Give each proposed seam a one-line note on what it catches and what it misses.

When the shape of that interface is itself in question (how deep the module is, where the seam belongs, what the interface should expose), call the Skill tool with "codebase-design" for the vocabulary. It is the shared source of the module, interface, depth, seam, adapter, leverage and locality terms, and it is a reference to consult, not a session to run.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red before green.** Write the failing test first, then only enough code to pass it. Don't anticipate future tests or add speculative features.
- **One slice at a time.** One seam, one test, one minimal implementation per cycle.
- **Refactoring is not part of the loop.** It belongs to the review stage (see the `code-review` skill), not the red → green implementation cycle.

## Checking what a test detects

When designing RED, name an observable fault the assertion should catch. Reuse the observed RED if it shows the current test failing at that assertion for that fault. Revisit this judgment if the expectation, wait, or mock changes, or if another path could produce the expected result.

Only when detection is still in doubt after GREEN, try one temporary mutation in product code that would produce the suspected fault for the test input. For example, pass the previous request ID, omit a save, or change a boundary condition. Keep the test fixed and run it against that change.

- A failure at the intended assertion with the predicted wrong result demonstrates detection.
- If the test passes despite an observed fault, strengthen the test at the agreed seam and demonstrate that it fails for that fault.
- A mutation that leaves the observed behavior unchanged, a build error, or an unrelated failure leaves detection unresolved. After restoring the candidate, use a probe that exercises the fault or report the gap.

After every probe, undo only the temporary edit, preserving the implementation and other work. Rerun the same focused test on the restored candidate and confirm deterministic GREEN. Keep any improved behavior test and discard the mutation.
