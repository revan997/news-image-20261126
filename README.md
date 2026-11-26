# The World in One Day — Thursday 26 November 2026

A 1024×1024 poster summing up the real news of Thursday 26 November 2026:
33 dated stories across 8 regions, with the day's biggest stories illustrated,
a stat box, a UTC timeline, a world map and a date-check strip.

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/badge/news-image-20261126/)
[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/badge/news-image-20261126/)
[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/badge/news-image-20261126/)

Competition: https://make.fun/bounty/news-image-20261126

## How to run

```sh
python3 main.py            # writes entry.png in the current directory
python3 main.py out.png    # writes the poster to out.png
```

Requires Python 3 and Pillow (`pip install pillow`). No network access,
no randomness, no timestamps — running it twice produces a byte-identical
`entry.png`.

## What is on the poster

- **Lead stories:** Trump's new tariffs on 14 trade partners; the Cairo
  Ring Road tanker explosion (31 killed); Poundland collapsing into
  administration (11,000 jobs at risk).
- **10 medium cards:** Kim Jong Un's nuclear order, the Saudi coalition
  intercepts, the Kyiv missile strike, Ukraine's 88-of-112 drone shoot-down,
  the postponed Macy's parade, ESA's Hera images of Dimorphos, the
  birthright-citizenship block, the Netanyahu case, the 34-nation riot-gas
  appeal, and the Murmansk governor's detention.
- **20 more dated briefs**, a world map with numbered pins, the day in
  numbers (14 / 31 / 11,000 / 88 of 112), a Thursday UTC timeline, and a
  date-check strip listing stories left out because they happened earlier.

All scenes are flat vector drawings made in code with PIL — no photographs.
