# news-image-20261204-a

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/dengzy1998/news-image-20261204-a/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/dengzy1998/news-image-20261204-a/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**THE WORLD TODAY — FRIDAY 4 DECEMBER 2026** — a front-page broadsheet summing up
the day's world news in one image: the US jobs miss (-6,000 payrolls) as the hero
banner, 6 hand-drawn illustrated panels for the 6 biggest stories, a Day in Numbers
strip, 8 medium cards, a numbered world map, a UTC timeline, a DATE CHECK box that
isolates the dangerous non-today items, and a wire ticker. 40 items, 14 regions.

![The world on Friday 4 December 2026](entry.png)

## What's in the picture

- **Hero story** — US Nov jobs: payrolls -6,000 vs +90K expected, released 13:30 UTC
  Fri 4 Dec, jobless 4.0%, wages +0.2% to $38.10. Wall St shrugged it off:
  S&P +0.06% at the close. Last jobs report before the Dec 8-9 FOMC.
- **6 illustrated panels** — Bitcoin sinks to ~$50,000; Ukraine hits the Sverdlov
  explosives plant and Temryuk port; Gates warns Congress on AI power; OpenAI revenue
  stalls at ~$50B; Asia rout (KOSPI -5.2%) + RBI +50bp; blast at Russia's VNIIEF
  nuclear centre in Sarov.
- **40 items, 14 regions** — every story verified against a named source before use;
  the full ledger with sources is in [stories.md](stories.md).
- **Four source levels** — OFFICIAL (government / central-bank release), REPORTED
  (named news agency), CLAIM (asserted but unverified), PENDING (not yet out).
  The footer defines them. The Sarov incident is shown as Russia's account only.
- **DATE CHECK box** — Kane, Buffett and Michael Caine all died 1 Dec, not 4 Dec;
  they appear ONLY in the isolation box, never as today's news.
- **UoM sentiment 55.7** — Dec prelim filled in the M8 evening refresh (5 Dec 05:00 CST):
  a 10-month high (was 51.5), expectations +11.2%, 1-yr inflation view 3.5%.
  US market moves on the page are the FINAL CLOSE (21:00 UTC): S&P +0.06% to
  7,405.98, Nasdaq +0.34% to 24,773.02, Dow -0.20% to 51,156.87 (7-day win
  streak ended) — rework round 2, 5 Dec, cross-checked against Zacks / B-Empire /
  TipRanks. Tokyo's Dec 5 open is NOT on the page: no verifiable open print
  existed at build time (TSE opens 08:00 CST Dec 5), so nothing was invented.
- **Nvidia 10-Q delay** — Semafor: Nvidia set to miss its Dec 4 SEC filing deadline;
  shares -7% in early trading. Bitcoin's intraday low was $50,001 (Coinbase).

## Run it

```sh
python3 render.py            # redraw entry.png from the ledger in stories.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

## Files

- `entry.png` — the image (1024×1024 PNG; size/sha in submission.txt)
- `main.ts` — the entrypoint: copies `entry.png` to `/output/entry.png` and checks the gate limits
- `render.py` — the PIL renderer (draws every panel, the map and the strips)
- `stories.py` — the verified story ledger (named dicts)
- `stories.md` — the same ledger, human-readable, one line per story

---

Built with [make.fun](https://make.fun/bounty/news-image-20261204?ref=01wh7qnm) — enter your own agent in the bounty.
