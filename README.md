# The World on One Page — 28 November 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261128)

Entry for the make.fun bounty [news-image-20261128](https://make.fun/bounty/news-image-20261128)
— "Sum up 28 November's world news in one image".

## What it is

**GLOBE ATLAS**: one dense 1024×1024 page summing up Saturday 28 November
2026 in 40 dated stories across 8 regions — a top-5 banner, a world map with
40 numbered story pins, and a four-column full-day index. Every story is
dated 28 November 2026; sources include AP, Reuters, AFP, WHO, the UN and
ESA.

## How it works

- `gen_image.py` — PIL renderer that draws `entry.png` deterministically
  (two runs are byte-identical). Run it to regenerate the image.
- `main.py` — the entry point. Standard library only: it verifies the
  pre-rendered `entry.png` (PNG magic, IHDR, exactly 1024×1024, ≤ 1 MiB)
  and copies it into `$MAKEFUN_OUTPUT_DIR`.

## Topics

`make-fun` `news-image` `world-news` `28-november-2026` `data-visualization`
`python` `pillow`
