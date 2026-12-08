from pathlib import Path
import os
import sys

# Daily Solana research formula entry (at most 600 characters).
ENTRY = (
    "DAILY SOLANA LOOP, <TIME> UTC.\n"
    "1. READ: SOL/USD, SOL/BTC, 24h chg+volume (Binance/Coinbase); on-chain: active addrs, new mints, Jupiter volume, top-10 holders; sentiment: X/Discord, Drift funding; regime via <MODEL>.\n"
    "2. SCORE 0-2 per signal. Act only at 2+ confirmed by 2 sources. Ignore single-source spikes; ignore moves <2% on below-median volume.\n"
    "3. ALERT once/event to <CHANNEL>: signal, threshold, invalidation. Dedup 24h per event; re-fire only if stronger.\n"
    "4. LOG alerts+outcomes; weekly drop rules right <50%.\n"
    "Quiet Sunday: volume <50% of 30d median, no score-2: log 'no action', stop.\n"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    expected = ENTRY.encode("utf-8")
    path.write_bytes(expected)

    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        sys.exit(f"verification failed: invalid UTF-8: {exc}")
    if not (1 <= len(text) <= 600):
        sys.exit(f"verification failed: length {len(text)} out of 1..600 range")
    if not text.strip():
        sys.exit("verification failed: entry is whitespace only")
    if raw != expected:
        sys.exit("verification failed: file bytes do not match expected entry")


if __name__ == "__main__":
    main()
