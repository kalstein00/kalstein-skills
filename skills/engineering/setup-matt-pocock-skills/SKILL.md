---
name: setup-matt-pocock-skills
description: "Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills."
disable-model-invocation: true
---

# Setup Kalstein Skills

Scaffold the per-repo configuration that the engineering skills assume:

- **Issue tracker**: where issues live (GitHub, GitLab, Gitea or Forgejo via `tea`, local Markdown or a custom workflow)
- **Triage labels**: two category roles and five state roles
- **Domain docs**: where `GLOSSARY.md` and ADRs live, and the consumer rules for reading them

This is a prompt-driven skill, not a deterministic script. Explore, present unresolved material choices, then write within the user's established authorization. Reuse an existing setup rather than asking settled questions or rewriting accepted routing.

## Process

### 1. Explore

Look at the current repo to understand its starting state. Read whatever exists; don't assume:

- `git remote -v` and `.git/config`: identify the host and owner/repo from SSH or HTTPS remotes. Strip credentials from URLs before reporting or saving them.
- `AGENTS.md` and `CLAUDE.md` at the repo root: does either exist? Is there already an `## Agent skills` section in either?
- `GLOSSARY.md` and `GLOSSARY-MAP.md` at the repo root, and existing `CONTEXT.md` / `CONTEXT-MAP.md`. Preserve the current domain owner and its links; migration needs an explicit decision and is not a setup prerequisite.
- `docs/adr/` and any `src/*/docs/adr/` directories
- `docs/agents/`: does this skill's prior output already exist?
- `.scratch/`: a sign that a local-markdown issue tracker convention is already in use
- UI projects only. Identify each [runtime](../ui-tdd/RUNTIME.md), launch/build requirements, input and capture methods, fixtures, E2E/catalog/session rules and guide/QA owners. Check Agent Browser wrapper pins for web/Electron and URL/CDP discovery, native driver build limits and window capture, or terminal input and screen capture as applicable. Record only verified project facts. Keep developer-specific ports and absolute paths out of shared guidance.
- Is the `triage` skill installed? (a `triage` skill folder alongside this one, or `triage` in your available skills.) This decides whether Section B runs at all.
- Monorepo signals: a `pnpm-workspace.yaml`, a `workspaces` field in `package.json`, or a populated `packages/*` with its own `src/`. These are present only in a genuinely large multi-package repo; their absence means single-context, which is almost every repo.

### 2. Present findings and ask

Summarise what's present and what's missing. Then take the sections in order. One section, one answer, then the next.

Lead each section with the recommended answer so the user can accept it in a word. Give a one-line explainer only when the choice genuinely branches; skip the section entirely when exploration already settled it (Section B when `triage` isn't installed, Section C when there's no monorepo).

**Section A: Issue tracker.**

> Explainer: The "issue tracker" is where issues live for this repo. Skills like `to-tickets`, `triage`, and `to-spec` read from and write to it. They need to know whether to call `gh issue create`, `glab issue create` or `tea issues create`, write a markdown file under `.scratch/`, or follow some other workflow you describe. Pick the place you actually track work for this repo.

Preserve existing routing unless asked to change it. Otherwise propose the provider matching the intended remote. For self-hosted servers use project guidance or a matching `tea login list` entry. If the host, provider or account is unclear, ask before contacting a server. Offer these choices even on unfamiliar domains.

- **GitHub**: issues live in the repo's GitHub Issues (uses the `gh` CLI)
- **GitLab**: issues live in the repo's GitLab Issues (uses the [`glab`](https://gitlab.com/gitlab-org/cli) CLI)
- **Gitea or Forgejo**: use `tea` against the selected instance and repository.
- **Local markdown**: issues live as files under `.scratch/<feature>/` in this repo (good for solo projects or repos without a remote)
- **Other** (Jira, Linear, etc.): ask the user to describe the workflow in one paragraph; the skill will record it as freeform prose

Record the choice in `docs/agents/issue-tracker.md`. The hosted tracker templates carry a "PRs as a request surface" flag, defaulted **off**. Leave it off and don't raise it: a user who wants external PRs in the triage queue can flip the flag in the file later.

For hosted trackers, obtain the target URL if missing. Initialize Git if needed and add the remote under an unused name, preserving existing remotes. Verify the selected project with `gh repo view` or `glab repo view` for GitHub or GitLab.

For Gitea or Forgejo, follow the [tea connection checks](./issue-tracker-tea.md#connection). Fill in the verified instance URL and owner/repo in the draft. Leave the login alias machine-local. If any hosted tracker check fails, stop before writing and report the missing CLI, login, access or server capability.

**Section B: Triage label vocabulary.** Skip this section entirely if the `triage` skill isn't installed (exploration told you), since an uninstalled skill needs no labels.

Use [the role mapping](triage-labels.md) for both categories and all five states. Preserve existing mappings, including custom state names in older five-row files. Match missing roles to existing tracker labels before proposing defaults. Ask about ambiguous matches or overrides together. Keep roles distinct and preserve unrelated labels.

**Section C: Domain docs.** Preserve the existing domain owner, map, scope and ADR locations. Adapt all paths and examples in the [domain template](domain.md) to that layout. If multiple owners conflict, resolve the ambiguity before writing. Only choose a new layout when none exists. Default to **single-context** (one `GLOSSARY.md` + `docs/adr/` at the repo root).

For a new layout with monorepo signals, offer **multi-context** (a root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files) and confirm which layout they want.

### 3. Confirm and edit

Show the user a draft of:

- The `## Agent skills` block to add to whichever of `CLAUDE.md` / `AGENTS.md` is being edited (see step 4 for selection rules)
- For UI projects, any proposed updates to existing runtime guidance or `docs/agents/ui-verification.md`
- The contents of `docs/agents/issue-tracker.md`, `docs/agents/domain.md`, and `docs/agents/triage-labels.md` (the last only when `triage` is installed)

Let them edit before writing.

### 4. Write

**Pick the file to edit:**

- If `CLAUDE.md` exists, edit it.
- Else if `AGENTS.md` exists, edit it.
- If neither exists, ask the user which one to create; don't pick for them.

Never create `AGENTS.md` when `CLAUDE.md` already exists (or vice versa); always edit the one that's already there.

If an `## Agent skills` block already exists in the chosen file, update its contents in-place rather than appending a duplicate. Don't overwrite user edits to the surrounding sections.

The block:

```markdown
## Agent skills

### Issue tracker

[one-line summary of where issues are tracked]. See `docs/agents/issue-tracker.md`.

### Triage labels

[one-line summary of the label vocabulary]. See `docs/agents/triage-labels.md`.

### Domain docs

[one-line summary of layout: "single-context" or "multi-context"]. See `docs/agents/domain.md`.
```

Include the `### Triage labels` sub-block, and write `docs/agents/triage-labels.md`, only when `triage` is installed and Section B ran. When it isn't, both are omitted.

For UI projects, keep a pointer to the approved runtime guidance in the block. Reuse the existing owner. Leave common acceptance rules in the bundled [UI evidence protocol](../ui-tdd/EVIDENCE.md).

When Section B ran on a hosted tracker, show missing mapped labels in the setup draft. Create only authorized missing labels (`gh label create` / `glab label create` / [tea label operations](./issue-tracker-tea.md#labels)) and verify them. Report any unprovisioned labels. Local Markdown uses fields in issue files.

Then write the docs files using the seed templates in this skill folder as a starting point:

- [issue-tracker-github.md](./issue-tracker-github.md): GitHub issue tracker
- [issue-tracker-gitlab.md](./issue-tracker-gitlab.md): GitLab issue tracker
- [issue-tracker-tea.md](./issue-tracker-tea.md): Gitea or Forgejo issue tracker
- [issue-tracker-local.md](./issue-tracker-local.md): local-markdown issue tracker
- [triage-labels.md](./triage-labels.md): label mapping (only if `triage` is installed)
- [domain.md](./domain.md): domain doc consumer rules + layout

For "other" issue trackers, write `docs/agents/issue-tracker.md` from scratch using the user's description.

### 5. Done

Report the configured files, their consumers and any outstanding setup. Mention that the user can edit `docs/agents/*.md` directly or rerun setup to reconcile a changed tracker or an older mapping.
