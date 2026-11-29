# THE SATURDAY GLOBE — news-image-20261128

[![make.fun bounty](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Yami-euy/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Yami-euy/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

**Sum up 28 November's world news in one image** — Saturday 28 November 2026.

50 stories, 6 regions: 3 illustrated leads (Gulf/Iran blockade, record drone war + Crimean Bridge, Taiwan votes), 10 illustrated story cards, a UTC timeline, a world map with 13 numbered pins, and 37 more stories in brief — plus a DATE CHECK footer stating exactly what was left out (anything dated 27 Nov or earlier, the Spain winner, the Qatar GP winner) and a HOW SURE legend (OFFICIAL / CONFIRMED / REPORTED / CLAIM).

## How it runs

`main.py` is a standard-library-only copier: it copies the pre-rendered `entry.png` to the output directory (`/output/entry.png` by default, or the directory / file path given as the first argument). It never renders, never imports Pillow, never touches the network. Running it twice produces byte-identical output.

```sh
python3 main.py /output
```

## Files

- `entry.png` — the finished 1024×1024 image (rendered locally, committed here)
- `main.py` — stdlib-only entrypoint (copier)
- `render.py` — local render script (Pillow; provenance only, never run by the grader)
- `stories.py` — the 50 verified stories, timeline, map pins, date check
- `fonts/` — bundled TTFs used by the renderer (DejaVu + Liberation Serif)
