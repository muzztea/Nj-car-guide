# NJ Car Guide

Used car buying guides and model reviews for New Jersey drivers, published by Exoticar Auto Group (exoticarag.com).

Live site: https://muzztea.github.io/Nj-car-guide/

## How it works

- Content and templates live in `src/`. `python3 src/build.py` writes the static site to the repository root.
- `src/schedule.py` sets each post's publish date (Mon/Wed/Fri). Only posts dated today or earlier are built. Target: 150 posts by end of 2027.
- New posts: see `src/WRITING.md`. Run `python3 src/check.py` before pushing.
- `.github/workflows/publish.yml` runs every morning, rebuilds, and commits any newly due posts, so queued posts go live on schedule with no manual step.
- To preview the site as of a future date: `python3 src/build.py --date 2027-06-01` (then rebuild without `--date` before committing).
