# Issue tracker for Gitea or Forgejo

Issues and specs live on <instance-url> in <owner/repo>. Use `tea` for this tracker.

## Connection

Use `tea login list` to select a local login matching the instance URL and intended account. Keep aliases and tokens out of shared files. If missing, have the user authenticate locally with `tea login add`.

Check `tea repos --login <login> <owner/repo>` against the intended remote, then run `tea issues list --login <login> --repo <owner/repo> --limit 1`. An empty list is fine. Stop on a mismatch or failed check. Forgejo compatibility depends on the instance and client.

Below, replace `<target>` with `--login <login> --repo <owner/repo>` on every command. Examples use tea 0.16. Check the installed subcommand's help for version differences. Report unsupported operations before attempting a write.

## Issues

- Publish a spec or ticket with `tea issues create <target> --title "..." --description "..."`. Record the returned issue number and URL.
- Fetch the ticket and discussion with `tea issues <target> --comments <n>`.
- List with `tea issues list <target> --state open --labels "bug" --output json`. Omit the label filter for all open issues. Follow all pages with `--page` for complete lists.
- Update the body with `tea issues edit <target> --description "..." <n>`. Read the latest body first and preserve unrelated content.
- Comment with `tea comment <target> <n> "..."`. Post any closing explanation before `tea issues close <target> <n>`.

## Labels

List existing labels with `tea labels list <target> --output json` across all pages, including available organization labels. Create only approved missing repository labels with `tea labels create <target> --name "<name>" --color "#428BCA"`. List again to verify. Report incomplete reads or permission failures.

Use separate calls for `tea issues edit <target> --add-labels "<new>" <n>` and `tea issues edit <target> --remove-labels "<old>" <n>`. Addition takes precedence if combined. Preserve unrelated labels and verify the resulting state.

## Pull requests as a triage surface

**PRs as a request surface: no.** Set to `yes` to include external requests. Then use `tea pulls list <target>` and `tea pulls <target> --comments <n>`. Filter out maintainers' work. Use `tea comment` for discussion and check the installed `tea pulls` subcommands for diff, edit and close support.

## Wayfinding operations

- Keep one map issue labelled `wayfinder:map` with ordered child references. Start each child body with `Part of #<map>` and label it `wayfinder:<type>` (research, prototype, grilling or task).
- Record dependencies as `Blocked by: #<n>, #<n>`. In map order, select the first open, unassigned child with all blockers closed.
- Recheck availability and claim with `tea issues edit <target> --add-assignees "<username>" <n>`. Verify assignment.
- Comment with the answer, close the child, then append a summary and link to the map's Decisions-so-far.
