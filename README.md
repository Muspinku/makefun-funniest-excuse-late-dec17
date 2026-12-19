# 27 Minutes, One Fridge Handcuff, 11 Fruit Snacks: Toddler Negotiated My Release

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Muspinku/makefun-funniest-excuse-late-dec17/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Muspinku/makefun-funniest-excuse-late-dec17/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Entry for the make.fun bounty
[One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf):
a tiny Python program that writes one excuse (139 characters, inside
the 140-character gate) to `/output/entry.txt`.

The excuse carries its own evidence: a toddler handcuffs the narrator
to the fridge at 8:07, hides the key in his sock, and negotiates the
release for 11 fruit snacks at 8:34 — a twenty-seven-minute delay
proved by the two timestamps, with the ransom as the punchline.
Domestic, visual, harmless. No dead alarms, no traffic, no cat.

## Layout

- `main.py` — the whole entry, standard library only, no network. It
  re-checks the character gate, the joke beats, and the 27-minute gap
  between the two clock times before writing to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`.
- `.makefun/owner.json` — the claim file naming the entrant's wallet.
- `LICENSE` — MIT.

## Run

```sh
python3 -P -s main.py
```
