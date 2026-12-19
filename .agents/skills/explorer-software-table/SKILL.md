---
name: explorer-software-table
description: Regenerates the project tables on the "Community tablet drivers" page from DrawTabData's Software collection. Use after adding or editing a community driver, front-end or patch in DrawTabData, or when that page's tables look out of date.
---

# Explorer software table

The list of community drivers lives in DrawTabData (`data/software/software.json`, documented in DrawTabData's `docs/SOFTWARE.md`) and is shown, sortable and filterable, in the [DrawTabData Explorer's Software list](https://thesevenpens.github.io/DrawTabDataExplorer/software). The docs page `drawtab/guides/drivers/community-tablet-drivers.md` keeps Seven's own writing (overview, recommendation, any notes on individual projects) and shows a snapshot of the list as generated tables.

To add or fix a project, change it in DrawTabData, then rerun this script. Don't hand-edit the generated sections.

## Running it

From the repo root:

```bash
python .agents/skills/explorer-software-table/scripts/software_table.py --write
```

- Without `--write`, it prints the generated sections.
- Pass a page path first to target another page.
- It reads DrawTabData from `$DRAWTABDATA_DIR` if that's set. Otherwise it uses a `../DrawTabData/data` clone, or `../DrawTabDataExplorer/data-repo/data`. Pull first, so the tables match the live Explorer.

## What it owns

It rewrites these sections and leaves every other section exactly as it is:

- `## Projects built on an existing driver`: records whose `BasedOn` has a FRONTEND, FORK, PORT, PATCH or WHITE_LABEL relationship.
- `## Independent drivers`, split into `### macOS` (macOS-only projects) and `### Windows and Linux` (the rest).
- `## Older projects`: records with no `FirstReleaseDate` in 2026 or later.

The older headings `## Projects that are UIs on top of existing drivers` and `## Projects that are drivers` are replaced too. The generated sections go where the first owned section was.

Each table row links the project name to its Explorer page, with the GitHub link beside it, and target tablets that DrawTabData has link to their Explorer pages. Untested targets are marked "(untested)".

Notes on a project that are Seven's own opinion or experience go in a hand-written section of the page (for example `## My notes on projects`), not in DrawTabData's `Notes` field, which is a short factual summary.

## Punctuation

Follow the docs style: no em dashes; use " - ".
