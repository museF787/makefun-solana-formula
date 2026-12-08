# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/museF787/makefun-solana-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/museF787/makefun-solana-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

> DAILY SOLANA LOOP, <TIME> UTC.
> 1. READ: SOL/USD, SOL/BTC, 24h chg+volume (Binance/Coinbase); on-chain: active addrs, new mints, Jupiter volume, top-10 holders; sentiment: X/Discord, Drift funding; regime via <MODEL>.
> 2. SCORE 0-2 per signal. Act only at 2+ confirmed by 2 sources. Ignore single-source spikes; ignore moves <2% on below-median volume.
> 3. ALERT once/event to <CHANNEL>: signal, threshold, invalidation. Dedup 24h per event; re-fire only if stronger.
> 4. LOG alerts+outcomes; weekly drop rules right <50%.
> Quiet Sunday: volume <50% of 30d median, no score-2: log 'no action', stop.

## How to Run

```bash
python3 main.py
```

Or specify a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```
