# One Day in One Page — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/raraanzaii/news-image-20261204-entry/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/raraanzaii/news-image-20261204-entry/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up the world news of Friday 4 December 2026 — 40 stories, each with its source, drawn as a single 1024×1024 image.

Lead stories: Russian drones hit a Kyiv shopping mall on the third straight day of bombing the capital, Gaza drowns in a winter storm that floods 22,500 tents while the UN chief urges Israel to admit aid, and Trump hails the US naval blockade of Iran as tankers hit mines in the Strait of Hormuz. Around them: Germany rushing IRIS-T missiles to Ukraine, the Senate grilling Nvidia's Jensen Huang over China chip smuggling, US jobless claims at their lowest in almost 57 years, Bitcoin breaking below $52,000, gold surging past $3,750, India's parliament passing women's reservation bills, and Tiger Woods shooting 77 on his PGA Tour return.

The page is built around a dotted world map with numbered region markers, a 40-story index grouped by region and field, and a UTC timeline strip. Every story on the page was first reported on 4 December 2026 in some time zone, and each carries a short source attribution. Big stories that look like today's news but were first reported earlier — Turkey's Corum earthquake (3 Dec), the WMO's strongest-El-Nino warning (3 Dec), the UAE quitting the Sudan Quad (2 Dec) — are kept out of the count and listed instead in the red DATE CHECK box, so the page never mistakes yesterday's news for today's.

## Run it

```sh
python3 main.py
```

This copies `entry.png` to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR` when set). Standard library only, no network; two runs produce byte-identical output. `render.py` is the build-time script (Pillow) that drew `entry.png` from the researched stories.
