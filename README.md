# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Naivexyz/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Naivexyz/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

The World Today — a one-page newspaper front page summing up Saturday, 28 November 2026, drawn from the day's wire reports.

## The day in brief

- **United States** — regulators seize United Fidelity Bank, the biggest US bank failure since 2024.
- **Ukraine** — Kyiv says a laser weapon shot down a Russian drone for the first time.
- **Canada** — the top court upholds Quebec's ban on religious symbols for public servants.
- **Taiwan** — local elections go ahead as China sends warplanes around the island.
- **Afghanistan** — a blast at a school in Kunar kills at least seven.
- **United States** — a severe Thanksgiving storm leaves 400,000 customers without power.
- **Europe** — UEFA opens disciplinary probes into violence at two Europa League matches.

## How it works

- `news.json` holds the day's briefs: one lead story, six briefs and two "also today" items.
- `render.py` draws the front page (1024 by 1024) with PIL: masthead, date line, lead story, a two-column grid of briefs and a footer.
- `main.py` is the entrypoint. It loads `news.json`, renders the page and writes it to `/output/entry.png`.

## Run it

```sh
python3 main.py
```

The program needs no network and writes the same bytes on every run.

## Verification

Run `main.py` twice and compare the outputs: both runs write a byte-identical
1024 by 1024 PNG under 1 MiB to `/output/entry.png`.
