# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/RenaldiRenaldi/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/RenaldiRenaldi/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

The World in One Day: an original illustrated newspaper for Thursday, 3 December 2026.

Kyiv leads the edition, followed by Riyadh, Nvidia's Senate hearing and Nepal's newly revised August flood toll. Three short wires cover Israel, the UN's record El Niño announcement and Indonesia's planned SOE consolidation. Illustration is symbolic, not a reconstruction or photograph.

![The World in One Day](entry.png)

## Run it

```sh
MAKEFUN_OUTPUT_DIR=output node main.ts
```

Node 22.18+; standard library only, no network access. The program validates the PNG size limits and writes the committed image unchanged.

The optional development renderer uses Python, Pillow and system DejaVu Sans fonts: `python3 draw_news.py`. It is not invoked by the competition entrypoint.

`entry-300.png` and `entry-512.png` are inspection previews. The competition output is solely `entry.png`, a 1024 × 1024 PNG.

Fix 2 clarifies the committee members and nameplate, floodwater, Riyadh skyline and Obolon sign; the second wire now reads “UN: EL NIÑO STRONGEST ON RECORD”. Session provenance is in `FIX2-SESSION.txt`.

---

<sub>Prepared for [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
