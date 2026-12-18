---
name: code-review
description: "Review committed and working-tree changes since a fixed point along Standards and Spec axes, including regressions of affected established contracts. Scales reviewer count to risk and reports findings and evidence gaps separately. Use for branch, PR, work-in-progress, or review-since requests."
---

Two-axis review of the committed and working-tree candidate since a fixed point supplied by the user or calling workflow:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code implement the requirements and preserve the established contracts affected by the change?

Always review both axes in separate read-only passes. Choose reviewer count in step 4 after inspecting the candidate.

Use the project's tracker instructions when the source is a ticket. Conversation requirements are a valid spec for an ordinary chat task; they do not require tracker setup.

## Process

### 1. Pin the fixed point

Whatever the user said is the fixed point (a commit SHA, branch name, tag, `main`, `HEAD~5`, etc.). If they didn't specify one, ask for it.

Resolve `git merge-base <fixed-point> HEAD`, then capture `git diff <base>` for the committed, staged, and unstaged candidate and `git ls-files --others --exclude-standard` for new files to read separately. Note commits via `git log <fixed-point>..HEAD --oneline`. Honor the caller's candidate paths and preserve unrelated pre-existing work. Give both passes the same base, path boundary, and new-file list.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the candidate has a diff or new files. A pre-commit candidate must not disappear because `HEAD` has no new commits. Leave files and tracker state unchanged.

### 2. Identify the spec source

Reuse caller-supplied tickets/specs or the task's conversation requirements first. Otherwise look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched via the workflow in the tracker doc.
2. A path the user passed as an argument.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If there is none, report "no explicit spec available" and retain the Spec pass for affected established contracts. Distinguish sourced contracts from inferred expectations; unresolved product meaning is a question, not a new requirement.

### 3. Identify the standards sources

Start with applicable project instructions and their current standards pointers. Check for `CODING_STANDARDS.md` and `CONTRIBUTING.md` at the repository root and in the candidate's directory ancestry; include existing files as sources and read only sections relevant to the candidate. Reuse sources already supplied by the caller.

Follow references needed to establish an affected rule or contract. Widen discovery only for a named gap; consult historical plans, audits, and verification records when needed to resolve authority, supersession, or evidence. Retain source paths and section/line references. Pass applicable coding rules to Standards and affected behavior contracts found in those same documents to Spec, regardless of the filename.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Choose reviewers and run both passes

Use the highest applicable risk across the whole candidate. Judge effects regardless of file type or line count.

| Change | Fresh reviewers |
| --- | --- |
| Only literal copy or simple documentation with verified absence of behavioral or contract impact | 0. Run both passes in this session and disclose self-review. |
| Bounded, low-risk work with known callers and clear expectations, such as a local synchronous calculation | 1. Have one independent reviewer complete and report each pass separately. |
| Complex, uncertain or high-impact change, including state transitions, asynchronous work, persistence or restore, auth, security, data loss, migrations, shared contracts or executable workflow instructions | 2. Launch Standards and Spec in parallel, one per axis, without sharing interim conclusions. |

Honor stricter caller requirements. An independent review request or an explicit reviewer model or effort requires at least one fresh reviewer. Separate axes assigned to distinct reviewers, per-axis launch settings, and `implement-tickets` checkpoints require two even for prose. Start every reviewer with a fresh context window. Apply caller-supplied model and effort through the spawn tool, otherwise use host defaults. If required independence, capacity or settings are unavailable, report the block and leave review incomplete. Reassess when new risk emerges or the candidate changes. Escalate and repeat affected passes with the required independence before accepting.

Give each pass the same repository, candidate, standards, requirements, domain/ADR pointers and applicable **Verification** entries with existing evidence. Inspect that evidence in place. Identify the unmet criterion or rule and the smallest missing observation for the check owner.

Apply this **adversarial review brief** to each pass, including local review. Supply it and the relevant axis instructions to each spawned reviewer.

> Derive your conclusions independently. Identify the assumptions the change relies on for your axis, including unstated ones. Challenge the most consequential first. Look for a concrete case that contradicts each material assumption, even when the implementer's explanation and passing tests agree.
>
> Then try to disprove each proposed finding. Check the strongest defense in the applicable rules, surrounding code and evidence. Drop refuted claims. For surviving findings, briefly explain the concrete impact and why any relevant defense falls short. Keep unresolved evidence and advisory concerns separate from confirmed violations or defects. There is no findings quota.

For UI claims, give the Spec reviewer the accepted journey, automated results, final app/candidate identity, inspected screenshot paths, and observations under `ui-tdd`'s [evidence protocol](../ui-tdd/EVIDENCE.md). The reviewer checks coverage and freshness; routine review does not rerun unchanged browser work. Flag missing required evidence as a blocking gap. A code smell alone cannot expand the requested outcome into unrelated work.

**Standards pass**

- The full diff command and commit list.
- The applicable rules and source references from step 3. Include the full smell baseline from step 3 in delegated Standards instructions.
- Cite the file and rule for each documented violation. Check exceptions and skip what tooling enforces.
- Challenge unnecessary complexity and misplaced responsibilities. Trace a concrete maintenance cost, such as one policy change requiring coordinated edits in multiple owners. Check whether the separation protects a documented boundary or serves independent callers. For supported smells, name the smell, quote the hunk and explain the cost. Keep design judgements advisory and respect repository overrides.
- Flag an evidence gap on this axis when a documented repository rule requires the missing check or environment. Cite that rule and the affected change.

**Spec pass**

- The diff command and commit list.
- The source requirements and pointers to affected established contracts, including those found in standards documents in step 3, with missing sources disclosed.
- Report missing or partial requirements, scope creep, wrong implementations, and regressions of affected established contracts. Cite the violated requirement or contract. For behavior changes, read and apply [BEHAVIOR.md](BEHAVIOR.md) before composing findings. Challenge ordinary logic as well as stateful or asynchronous paths. For literal copy or mechanical changes with no behavior impact, state that applicability briefly.
- Check whether the evidence exercises the condition named in Verification and demonstrates the promised outcome. If the check can pass without exercising that condition, name the criterion, what the evidence actually shows, and the observation needed to resolve the gap. A regression caused by the candidate is in scope when it violates an affected established contract even if the ticket does not repeat that contract. Unrelated pre-existing defects and proposed new behavior are advisory.

Missing product requirements limit product acceptance claims; they do not remove the review of affected established contracts.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

Retain each axis's coverage and evidence gaps, including the Spec boundary ledger for affected stateful behavior. A finding on one path does not complete the other affected paths. Distinguish defects, unresolved required evidence, and advisory suggestions; unresolved required evidence is not a clean pass.

Record the base/candidate identity and path scope, the skill revision or instruction artifact, the risk rationale, reviewer count, which axes actually ran, and their report references in the existing task record. Refresh affected review evidence if the candidate changes. End with a one-line summary of findings and material gaps per axis, and the worst issue _within each axis_ (if any). Keep the axes separate.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.
