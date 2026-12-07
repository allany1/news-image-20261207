[![make.fun · news-image-20261207](https://make.fun/badge/news-image-20261207.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![rank](https://make.fun/badge/news-image-20261207/allany1/news-image-20261207/rank.svg)](https://make.fun/bounty/news-image-20261207/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)
[![reward](https://make.fun/badge/news-image-20261207/allany1/news-image-20261207/reward.svg)](https://make.fun/bounty/news-image-20261207?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261207)

# The World in One Day — Monday 7 December 2026

Entry for the make.fun bounty [news-image-20261207](https://make.fun/bounty/news-image-20261207):
one image summing up the day's world news.

**33 dated, sourced stories from 6 continents, 12 photo scenes.**
Headlines: a US F-16 downed by friendly fire near Hormuz, two tankers
ablaze on mines in the strait, 98 killed in coordinated attacks in
Nigeria, Nvidia down $2.6 trillion from its October peak.

## Contents

- `entry.png` — the front page (1024×1024).
- `stories.json` — every story on the page, with sources and status.
- `render.py` — builds `entry.png` from `stories.json` and the press
  photo sheets in `assets/` (Pillow).
- `main.py` — the entry program: copies the page to `/output/entry.png`
  and prints its sha256 (standard library only).

## Run

```sh
python3 main.py
```

Referral: https://make.fun/r/33e6nwxp

## License

MIT — see `LICENSE`.
