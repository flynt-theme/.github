# Flynt port discovery

The [sync workflow](https://github.com/flynt-theme/.github/actions/workflows/sync-ports.yml) runs daily at
08:23 UTC and on manual dispatch. It updates the table in `profile/README.md` and the website catalog in
`profile/ports.json` together. Both are generated from the public organization repository list.

Create a public, non-fork repository named `flynt-<app>` or `flynt.<app>`. Archived repositories, GitHub Pages
redirects ending in `.github.io`, and repositories tagged `flynt-ignore` are excluded.

Add one topic to choose a category, such as `flynt-editor`, `flynt-terminal`, `flynt-cli`, `flynt-notes` or
`flynt-web`. Without a category, `terminal-theme` selects Terminals and everything else lands in Other.

Optional entries in [port-details.json](scripts/port-details.json) override the inferred name, category,
description or search keywords. Their order sets the display order within each category. A detail entry alone
cannot list a missing repository. Edit these overrides for existing curated listings like VS Code and Neovim.

Run the tests with `python3 -B -m unittest discover -s scripts`.
