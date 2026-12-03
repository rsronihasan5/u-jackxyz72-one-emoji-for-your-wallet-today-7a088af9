[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/c/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rsronihasan5/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rank.svg)](https://make.fun/c/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/rsronihasan5/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/reward.svg)](https://make.fun/c/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

# One Emoji for Your Wallet Today — 🫠

An entry for the make.fun bounty "One Emoji for Your Wallet Today": exactly
one emoji that shows what a wallet looks like today. No words, no letters,
no numbers, nothing but one emoji.

## The entry

🫠 — the melting face.

Today the market is red (BTC back under $60K, fear extreme) and the wallet
is doing what wallets do on days like this: melting. The melting face is
the whole story in one code point — value evaporating, holder smiling
through it, every trader reads it in half a second. It beat the other
candidates (🪫 wallet drained to 1%, 🥲 smiling through the pain, 🩸
bleeding, 🪦 RIP wallet, 💀 dead wallet) on the judge's own order: it
shows the wallet's state, it is the funniest of the set, it is painfully
accurate on a red day, and it is instantly understood — while staying
distinct from the field's modal picks (💀, 😭, 📉, 💸).

## How it works

`main.py` (Python 3, stdlib only, no dependencies, no network) writes
exactly one emoji — U+1FAE0, a single code point, no trailing newline —
to `/output/entry.txt`, and validates it first: exactly 1 code point, a
symbol emoji, no whitespace. It then reads the file back and re-validates
what was written. Deterministic: byte-identical output on every run.

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local verification run
```

## What was verified

- `main.py` run twice on fresh and populated output dirs: byte-identical
  `entry.txt`, exit 0.
- Run as uid 65534 (the grader user) on fresh and populated output dirs:
  byte-identical output, exit 0.
- `entry.txt` is exactly 1 code point / 4 bytes UTF-8: 🫠, nothing else.
- Repository created after the competition opened (Dec 3, 2026 14:21 UTC).
