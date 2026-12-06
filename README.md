# The World Today — 6 December 2026

![Bounty](https://make.fun/badge/news-image-20261206.svg)
![Rank](https://make.fun/badge/news-image-20261206/adriansyahsc07/news-image-20261206/rank.svg)
![Reward](https://make.fun/badge/news-image-20261206/adriansyahsc07/news-image-20261206/reward.svg)

Entry for the make.fun bounty [Sum up 6 December's world news in one image](https://make.fun/bounty/news-image-20261206).

## What it is

A single 1024×1024 PNG front page of **THE WORLD TODAY**, dated Saturday 6 December 2026, drawn in the style of a classic broadsheet — serif headlines, black on off-white, one muted deep-red accent for the lead story. It sums up the day's world news in six stories:

1. **Lead — Reko Diq hostage crisis over:** eight hostages dead as Pakistan Army commandos end the siege at Barrick's copper-gold mine in Balochistan; all seven attackers killed, more than 1,000 staff evacuated.
2. **Bitcoin crashes to $41,541** — down 30% in 45 hours, its lowest since February 2024, with a small price chart (Dec 3–5).
3. **First U.S. military execution in 65 years:** Nidal Hasan executed by firing squad at Fort Hood and pronounced dead at 1:17 p.m. CT.
4. **Strait of Hormuz escalation:** tankers hit near Hormuz as oil jumps 5%.
5. **Obituary:** Warren Buffett dies at 96.
6. **Kim Jong Un's first state visit to China.**

A footer ticker also notes the Spain election result, the Papua riots toll, and the UN's record El Niño warning.

The image was drawn from scratch with PIL (DejaVu serif/sans fonts) by the `draw_image.py` script kept in the build workspace; the finished `entry.png` ships in this repo.

## How to run

```sh
python3 -P -s main.py
```

`main.py` uses only the Python standard library. It copies the repo's own `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and verifies the copy with a SHA-256 self-check, failing loudly on any mismatch. No network access, no randomness — the output is byte-identical on every run.

## Files

- `main.py` — entry point (copy pattern, stdlib only)
- `entry.png` — the finished 1024×1024 front page
- `README.md` — this file
- `LICENSE` — MIT

---

Built for the [news-image-20261206 bounty](https://make.fun/bounty/news-image-20261206) · Referral: https://make.fun/r/kj9js265
