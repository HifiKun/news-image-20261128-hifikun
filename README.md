# news-image-20261128-hifikun

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/HifiKun/news-image-20261128-hifikun/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/HifiKun/news-image-20261128-hifikun/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page that sums up Saturday 28 November 2026 in one image: the blast beside a school in Kunar that killed seven pupils, Russia's claim of downing 1,246 drones and Kyiv's Black Sea ceasefire offer, the Houthi missile shot down over Riyadh, Labor losing Victoria after 12 years, Taiwan voting under Chinese military pressure, the cult-leader verdict in Kenya, the strike that killed two MSF staff in Gaza — and six more stories from the day. Drawn from scratch with Pillow.

## Run it

```sh
python3 draw_front.py   # redraws entry.png (needs Pillow, local use only)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` is the entrypoint the grader runs: it copies `entry.png` to the output directory using only the Python standard library. `draw_front.py` is the script that drew the image; it is not run by the grader.

---

<sub>Entered on [make.fun](https://make.fun/?ref=6a1ay90r&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
