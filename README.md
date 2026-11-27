[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/indonlol123/news-image-20261126-makefun/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/indonlol123/news-image-20261126-makefun/reward.svg)](https://make.fun/bounty/news-image-20261126)

# The World in a Day — 26 November 2026

One-page newspaper front page summing up the world's news of Thursday
26 November 2026, for the [make.fun bounty](https://make.fun/bounty/news-image-20261126)
"Sum up 26 November's world news in one image".

Lead story: two Italian technicians killed in a drone strike on Kuwait,
with Iran denying any role. Also on the page: Spain's Pablo Hernández de
Cos picked to lead the ECB, US tariffs proposed on 14 trading partners,
the Houthi strike on Saudi Arabia's Jizan port, Russia–Ukraine fighting
and Trump's call for Putin to pull back, the Gaza strike that killed nine
including Hamas deputy education minister Khaled Abu Nada, Ebola in DR
Congo passing 12,000 cases, cheaper lenacapavir reaching Africa, the
Med Emre diesel tanker capsizing off Ibiza, the Blue Nile drone strike in
Sudan, UK net migration at its lowest since 1997, and the Giza fire death
toll rising to 31.

## Run

```sh
python3 render.py          # rebuild entry.png (1024x1024, deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copy it to out/entry.png
```

`main.ts` (Node 22, stdlib only) copies the pre-rendered `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no randomness: every run
writes the same bytes.

## Files

- `main.ts` — entry point
- `render.py` — draws `entry.png` with Pillow (DejaVu fonts)
- `entry.png` — the front page, 1024x1024 PNG
