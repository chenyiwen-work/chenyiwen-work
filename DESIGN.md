# Profile artwork

The ASCII header and navigation are custom artwork inspired by [ignaciochiappero's profile](https://github.com/ignaciochiappero). The portrait is derived from this account's public avatar; underlying image rights belong to their respective holders.

## Header

Edit `scripts/render.py` and run `python scripts/render.py` to regenerate the header and navigation. The eight transparent SVGs use the existing ASCII portrait, an orbital dial and color-coded navigation. The ring, signal, beacon and cursor respect reduced motion. Keep the expandable text profile in README.md in sync with the header for narrow screens.

## Pac-Man contribution calendar

`scripts/build_pacman.py` is adapted directly from [ignaciochiappero's calendar renderer](https://github.com/ignaciochiappero/ignaciochiappero/blob/main/tools/build_pacman.py) at the user's request. Credit for the calendar design, sprites, animation timing and renderer belongs to its original author. Changes are limited to supplying the original theme constants locally and writing the SVGs to this repository's assets directory. The original animation behavior is retained.

Data belongs to `chenyiwen-work` and is read from the GitHub contribution calendar API. Only dates, aggregate daily counts and contribution levels are stored; no private repository names or commit contents are included. Visibility and counts depend on the token used to fetch the calendar.

Use **Actions → Refresh contribution calendar → Run workflow** to refresh the graph with GitHub's repository token. The calendar also refreshes daily at 00:17 UTC (08:17 Asia/Shanghai).

Or run locally with `GH_TOKEN` set:

```sh
python scripts/fetch_calendar.py
python scripts/build_pacman.py
```

The generator validates SMIL keyframe counts, order and ranges before publishing both themes. The contribution calendar keeps the reference's original orange/coral sprites and rounded background.
