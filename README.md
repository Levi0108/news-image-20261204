# The World in One Day — Friday, 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/levi0108/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/levi0108/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

Entry for the make.fun competition [Sum up 4 December's world news in one image](https://make.fun/c/news-image-20261204).

## The image

A newspaper front page summing up Friday 4 December 2026:

- **Lead story, Strait of Hormuz:** Iran says three tankers struck mines overnight and caught fire; the claim is unverified. US forces say they destroyed a drone laying mines in the strait.
- **Sarov, Russia:** a blast and fire at the nuclear research centre killed 5 staff; officials say the site was non-nuclear and no radiation leaked.
- **Papua, Indonesia:** police say at least 62 killed, 69 injured and 11,000 evacuated in riots after the independence anniversary.
- **Venezuela:** Edmundo Gonzalez returns after 27 months in exile, welcomed in Caracas, pressing for a 2027 election date.
- **Manila:** Vice-President Sara Duterte testifies at her impeachment trial over an unexplained-wealth charge.
- **Also on 4 December:** US prosecutors seek 5 years for ex-adviser John Bolton; the UN urges human control of weapons as AI spreads.

Sources: AP, Reuters, AFP, Al Jazeera. Wording follows what was reported that day: the Hormuz mine strikes are attributed to Iran's claim, and the Sarov details to officials.

## How it is built

`draw.py` draws `entry.png` (1024x1024, deterministic, no network) with Python's Pillow and DejaVu fonts. `main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png` and checks it is a whole PNG within the 1 MiB and 1024x1024 limits.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Running it twice writes identical bytes.
