# The World in One Day — Saturday 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/akbare12/news-28-b22-numbers/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/akbare12/news-28-b22-numbers/reward.svg)](https://make.fun/bounty/news-image-20261128)

One image that sums up the world's news of **Saturday 28 November 2026**:
a newspaper front page with a giant serif date, a six-number stat strip,
a region bar, an exact seven-time UTC strip, three heroes, twelve cards,
a dotted world map with numbered pins, 28 more stories, a red-bordered
DATE CHECK and a HOW SURE legend.

## The day

Entry for the make.fun bounty `news-image-20261128` (variant b22, numbers).

- **Hero 1 — Kunar school blast:** 10 dead, 110 injured at a school in
  Andar Ser, outside Asadabad, at 05:30 UTC; a mining explosives depot
  stood beside the school.
- **Hero 2 — Russia claims 1,246 drones downed** overnight, 460+ headed
  for Moscow. Labelled CLAIM: not independently verified.
- **Hero 3 — Taiwan nine-in-one:** KMT 11 mayors, DPP 10, independent 1;
  Chiang Wan-an re-elected Taipei mayor with 53.72%; the nuclear
  referendum passes with Yes at 61.99%.

Cards include Victoria's Labor government falling after 12 years, the
Myanmar wedding strike in Moe Bye, Black Friday at $13.1bn, the Kamchatka
M6.7 and Los Angeles M5.0 quakes, the Falklands ITLOS ruling 18–3, and
two stories no top-10 entry covered: the Tirana student protest (30 hurt)
and the hijacking of the Marsa Virgo (19 crew safe in the citadel).

## How to run

`gen.py` (Pillow, build time only) renders `entry.png` at 1024×1024.
`main.py` is standard-library only: it copies `entry.png` into
`MAKEFUN_OUTPUT_DIR` so the grader can run it with no network and no
third-party packages.

```sh
python3 gen.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

AP, Reuters, AFP, BBC, CNN, USGS, Taiwan Central Election Commission,
UKMTO, MSF and Adobe. Every story is dated 28 November 2026 unless the
DATE CHECK box on the page says otherwise. The DATE CHECK set used here
is set D: Flores M7.7 (Aug 2026), Pacific Archer (26 Nov), Uganda Ebola
trial (27 Nov), Peru helicopter crash (26 Nov), EU budget failure (27 Nov),
plus the not-yet items for 29 Nov.
