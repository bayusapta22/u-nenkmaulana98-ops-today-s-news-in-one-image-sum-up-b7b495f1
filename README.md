# u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/bayusapta22/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/bayusapta22/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

**THE SUNDAY GLOBE** — a single-page newspaper front page summing up
Sunday 6 December 2026 in one image (1024×1024).

Lead story: Formula 1 closes its season today at the Abu Dhabi Grand Prix.
Also inside: The Gambia awaits tonight's election result; Gadi Eisenkot's
mandate to form a government expires today; D. Gukesh draws game eight of
the World Chess Championship; plus a "Saturday 5 December — Yesterday in
Brief" strip. Every story names its source and its date on the page, and
every illustration is flat-color vector art drawn in code — no photos, no
external images, nothing invented beyond the verified facts.

## Run it

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
`main.py` is pure Python stdlib — it embeds the finished PNG as base64,
needs no network and no Pillow at run time, and two runs produce
byte-identical output.

## Rebuild the artwork

```sh
python3 draw_frontpage.py   # needs Pillow; regenerates entry.png
```
