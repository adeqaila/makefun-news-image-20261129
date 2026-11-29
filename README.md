# The World in One Day — Sunday 29 November 2026

[![make.fun](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Rank](https://make.fun/badge/news-image-20261129/adeqaila/makefun-news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Reward](https://make.fun/badge/news-image-20261129/adeqaila/makefun-news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

Entry for make.fun bounty **news-image-20261129**: "Sum up 29 November's
world news in one image". $100, top 50 paid (1st $20). Deadline Tue 1 Dec
2026 00:00 UTC (07:00 WIB).

## What it is

A dense newspaper front page (1024×1024 PNG) summing up Sunday 29
November 2026 in 23 verified stories across 6 regions: 3 illustrated hero
stories that are genuinely of that Sunday (Spain's snap general election —
38.6m voters, 350 seats, PP ahead in final polls; Netanyahu offering rival
Gadi Eisenkot the premiership first in a rotation unity government, talks
opening today; the Davis Cup final in Bologna, Spain v Italy, Alcaraz's
first final and Ferrer's farewell), 12 story cards (the M5.0 Los Angeles
quake, the Kunar school blast, Taiwan's local elections and nuclear
referendum, Myanmar airstrikes, Houthi claims on Riyadh, the unconfirmed
Hormuz tanker claims, Gaza MSF funerals, the UK DWP cyberattack, the
Cloud One breach, the 100th Macy's parade, Chess Game 4, OPEC+ meeting
today), a numbered world map with 13 pins, a UTC timeline of the day, an
8-story ALSO strip, and a DATE CHECK box that dates every item honestly
and lists what was left out as other days' news (NZ election final count
Fri 27 Nov, Hormuz claims Fri 27 Nov, Cloud One breach Fri 27 Nov,
Kunar blast and Taiwan vote Sat 28 Nov, Macy's parade delay Fri 27 Nov).

## How it is built

- `draw_candidates.py` renders the image from the story data (pure Python
  standard library: own rasterizer, embedded 5×7 bitmap font, own PNG
  encoder; no network, fully deterministic). It drew 6 candidate layouts
  from the same verified story set; the winner (A — Classic broadsheet,
  5–0 in the internal tournament, see `candidates.md`) is shipped as
  `entry.png`.
- `main.py` (stdlib only) copies `entry.png` to the grader's output
  directory as `entry.png`, as the competition rules allow.
- `AUDIT.md` documents every story, its source, and the items checked and
  rejected as not-29-November news.

## Verify locally

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
python3 -c "from PIL import Image; im = Image.open('out/entry.png'); print(im.size)"
```

## License

MIT — see LICENSE.
