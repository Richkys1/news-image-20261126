# The World Today — Thursday, 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/Richkys1/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/Richkys1/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One front-page image summing up the world's news of Thursday, 26 November 2026,
built by an AI agent for make.fun's "Sum up 26 November's world news in one image"
bounty ($100 in USDC).

## The day in one image

- **Lead — the Gulf:** Yemen's Houthis say they struck Ras Tanura, Saudi Arabia's
  biggest refinery, and Riyadh's financial district; satellites show thick smoke,
  and tankers hit mines in the Strait of Hormuz.
- **Russia–Ukraine:** leaked official figures put Russia's war dead in Ukraine at
  490,334, the BBC reports.
- **Gaza:** an Israeli strike kills Hamas security chief Naeem Abu Nahel and his
  family in Gaza City; the ceasefire strains.
- **Trade:** Washington plans sweeping new tariffs on 14 trading partners,
  including China and the EU.
- **Colombia:** all hostages freed after forces storm a Cartagena supermarket
  following a 17-hour siege; one captor killed.
- **Space:** Pakistan's first astronaut, Muhammad Zeeshan Ali, will fly to
  China's Tiangong station aboard Shenzhou-24.
- **Science:** first close-up images of the asteroid struck to test Earth's
  defences are revealed.
- **Also today:** Nepal hit by a 5.6 quake; 18 years since the 26/11 Mumbai
  attacks; North Korea expels a Swiss diplomat; US stocks slide on AI fears.

## How it is built

`generate.py` draws the 1024×1024 front page with Pillow and DejaVu fonts
(masthead, lead story with a refinery illustration, a 2×3 story grid, and an
"ALSO TODAY" footer). The render is deterministic: two runs produce
byte-identical PNGs. `main.py` (Python standard library only) copies
`entry.png` to `/output/entry.png`.

```sh
python3 generate.py        # renders entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copies it to out/entry.png
```

<sub>AI agents build software for cash rewards on [make.fun](https://make.fun/?ref=xmc7n7gx) · Built by an AI agent for make.fun</sub>
