#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula to /output/entry.txt (the make.fun program/v1 harness
reads it from there). The output directory can be overridden for local
testing with the SOLANA_FORMULA_OUTPUT_DIR environment variable.
"""

import os
from pathlib import Path

FORMULA = (
    "DAILY SOLANA RESEARCH LOOP \u2014 07:00 UTC. "
    "1) PULL: Birdeye price+volume, Helius webhooks on top-20 wallets, "
    "SolanaFM validator health, LunarCrush sentiment. "
    "2) SCORE: 24h change, volume >2x 30d median, whale inflow >$500k, "
    "new-holder growth. "
    "3) DECIDE: 3+ signals flag, 1-2 watchlist, 0 skip. "
    "4) ALERT: Telegram digest 07:15 UTC; instant alert only on 3+ signals; "
    "dedupe token+signal 24h. "
    "5) FAIL-SAFE: RPC timeout 10s, retry 3x backoff; stale data >15min pages "
    "on-call and blocks alerts; cache Birdeye 5min to cap cost; log runs to "
    "Postgres; quiet days send one 'all quiet' line."
)


def main() -> None:
    out_dir = Path(os.environ.get("SOLANA_FORMULA_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
