# THE WORLD TODAY — 3 December 2026

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/adithyafarhan182-bot/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/adithyafarhan182-bot/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image that sums up the world's news of **Thursday 3 December 2026** —
an entry for the [make.fun bounty](https://make.fun/bounty/news-image-20261203).

![THE WORLD TODAY — 3 December 2026](entry.png)

## The day in one page

A newspaper front page, drawn programmatically with Pillow
(`tools/draw.py`, no network, no downloaded assets):

- **Lead — Strait of Hormuz:** a tanker explodes on a sea mine while leaving
  the strait on an unauthorised southern route, under US military escort.
- **Kyiv:** a Russian missile hits a shopping centre in Obolon — at least
  4 killed, 26 wounded.
- **Washington:** Nvidia's Jensen Huang tells the US Senate he believes
  Nvidia AI chips are being smuggled to China; Bitcoin falls to a two-year low.
- **Nepal:** the 3,915 people missing since August's floods are formally
  declared dead.
- **Riyadh:** a Houthi missile is intercepted over the capital, debris
  wounding 4; four Syrian officers die in a Houthi strike at a Saudi naval base.
- **Europe:** Denmark joins France's nuclear deterrence; Berlin summons
  Russia's envoy over its damaged Kyiv embassy.
- **Gaza:** hospitals have days of fuel left; a US-led force may deploy
  500 troops within 60 days.
- **Also:** Israel's Eisenkot nears an anti-Netanyahu coalition, South Korea's
  ex-first lady's 5-year jail term is upheld, Ethiopia's Abiy is set to become
  president, November was the hottest on record (+2.05 °C), Haitian troops
  retake Carrefour, and France moves to review the 1825 Haiti debt.

## How it runs

`main.ts` (Node 22, standard library only) copies the shipped `entry.png`
to the output directory — both runs write byte-identical output:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from scratch:

```sh
python3 tools/draw.py   # writes entry.png (1024x1024, real PNG)
```

## Sources

Events as reported on 3 December 2026 by Reuters, AP, AFP, CNBC and ITV.

## Links

- Bounty: https://make.fun/bounty/news-image-20261203
- My make.fun referral: https://make.fun/r/mgwpv082
