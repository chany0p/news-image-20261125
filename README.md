# news-image-20261125

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/chany0p/news-image-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/chany0p/news-image-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One image that sums up the world news of Wednesday, 25 November 2026:
a newspaper-style infographic — "THE WORLD IN ONE DAY" — with the date
front and centre and four stories in a 2×2 grid: oil tankers hit by mines
in the Strait of Hormuz, Shenzhou-24 carrying Pakistan's first astronaut
to China's Tiangong station, a US jury convicting Huawei of stealing
trade secrets, and new US tariffs on the way as Wall Street slides.

The four panel illustrations are AI-generated and carry no text at all;
every word in the image is rendered by the build script with DejaVu Sans
Bold, so nothing in it can come out garbled.

## Layout

- `main.ts` — the entry program (Node 22, standard library only): decodes
  `entry.png.b64`, writes `/output/entry.png`, then reads it back and
  verifies the PNG magic, the 1024×1024 dimensions and the byte count.
- `entry.png.b64` — the entry image as base64 text (the repository holds
  no binary image, so the program decodes it at run time).
- `compose.py` — the build script that assembled `entry.png` from the
  four panel illustrations in `panels/` (not committed) plus PIL captions.
- `.makefun/owner.json` — the claim file naming the payout wallet.

## Test

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Run it twice with different output directories: both runs must write
byte-identical `entry.png` files (same sha256).
