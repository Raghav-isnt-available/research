# Research Digests

A reading site for the daily Bio and AI digests and the weekly AI digest.

- Source files: `digests/<Area>/<Kind>/<date>.md`, copied by `publish.py` (which strips `## Jobs`) from
  `Vault Digests/` in the iCloud Obsidian folder (Area = `Bio` or `AI`,
  Kind = `Daily` or `Weekly`).
- `build.py` turns them into one page, `_site/index.html` (no packages needed).
  Topic tags come from the keyword lists at the top of `build.py`; edit those
  to add or rename a topic.
- Sections headed `## Jobs` are left out of the site.
- Every push to `main` rebuilds and redeploys the site through GitHub Actions.

## Adding a digest

Run `python3 publish.py <file> <Area> <Kind>`, commit and push.
See `PUBLISHING.md` for the exact steps the daily runs follow.

## Preview locally

    python3 build.py && open _site/index.html
