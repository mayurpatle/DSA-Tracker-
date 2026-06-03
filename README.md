# DSA Tracker

A static, single-file DSA progress tracker. Problems are grouped by
**Topic → Pattern → Sub-pattern → Question**, with LeetCode links,
difficulty/time-complexity badges, search/filter, and per-level progress.
Progress is saved in the browser via `localStorage`.

Palette: purple / red on a black background.

## Run
Just open `index.html` in any browser. No build step, no server needed.

## Deploy (GitHub Pages)
1. Push `index.html` to a repo (rename to `index.html` if not already).
2. Settings → Pages → deploy from branch → `/root`.
3. Done — it's a fully static site.

## Project layout
- `index.html` — the complete app (HTML + CSS + JS + embedded data). This is all you need.
- `scripts/` — how the data was generated from the original Excel:
  - `parse.py`  — reads the Excel, normalizes every sheet's columns, forward-fills
                  patterns/sub-patterns, slugifies titles into LeetCode URLs.
  - `enrich.py` — adds stable IDs, cleans topic names, assigns icons, orders topics.
  - `build.py`  — injects the JSON into the HTML template and writes the final file.
  - `data.json` — the generated dataset embedded in index.html.

## Regenerate from a new Excel
```bash
# point parse.py SRC at your .xlsx, then:
python scripts/parse.py     # -> data.json
python scripts/enrich.py    # -> final.json
python scripts/build.py     # -> index.html
```

## Notes
- Difficulty / time-complexity badges show only where the source sheet had those columns.
- LeetCode links are built by slugifying the problem title; a rare unusual title may 404.
