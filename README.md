# Friday 4 December 2026 — Violet Arc

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b103-violetarc/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/akbare12/news-image-20261204-b103-violetarc/reward.svg)](https://make.fun/bounty/news-image-20261204)

One 1024x1024 front page summing up the world news of Friday 4 December 2026:
41 stories (13 main panels plus 28 ALSO items), every story carrying its source.
Friday developments are shown as Friday news; earlier events carry their real
dates, and a DATE CHECK bar names the previous-day stories deliberately excluded.
The Hormuz tanker report is labelled as an unverified claim.

Layout: world map with 13 numbered pins and a date timeline on the left, violet
arc masthead on the right, a ticker strip across the middle, lead cards for
stories 12, 7 and 2, ten further main cards, then the ALSO list below.

`gen.py` renders `entry.png` at build time (Pillow). `main.py` is standard
library only and copies `entry.png` into `MAKEFUN_OUTPUT_DIR`.

Run: `MAKEFUN_OUTPUT_DIR=out python3 main.py` writes `out/entry.png`.
