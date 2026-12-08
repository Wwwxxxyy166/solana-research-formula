# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Wwwxxxyy166/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Wwwxxxyy166/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for the make.fun bounty
[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).

## The line

> Morning scan: top 5 trending Solana tokens by volume → check holders + liquidity → skip anything with unlocked supply → write one line on why it moves today.

## What this program does

`main.py` writes exactly that one line to `/output/entry.txt` — nothing
else, no trailing newline. It makes no network requests, reads no other
files, and uses no environment secrets. The output is fully deterministic:
every run produces the same 157-character file, byte for byte.

## How to run

```sh
python3 -P -s main.py
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
