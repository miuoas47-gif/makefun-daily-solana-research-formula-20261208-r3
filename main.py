#!/usr/bin/env python3
"""Daily Solana research formula.

Writes one practical AI workflow formula for automating daily Solana
market research and alerting to $MAKEFUN_OUTPUT_DIR/entry.txt.
No arguments, no network, no clock, no randomness: fully deterministic.
"""

import os
import stat
import sys

FORMULA = (
    "05:30 UTC daily. 1) Pull: Pyth SOL/USD and funding, Helius wallets "
    "and tx count, DexScreener new pairs, RugCheck scores, LunarCrush "
    "social volume; GPT-5-mini drafts the brief. 2) Score 0-100: trend 25, "
    "flows 25, social 15, risk 35 (liquidations, unlocks, whales). 3) Alert "
    "on a 20+ swing in 24h, whale move over $500k, or a new pair under "
    "$50k liquidity; Discord 06:00 digest, instant critical pings. "
    "4) Dedup: 4h quiet per signal, refire only on 3-source confirmation; "
    "log alerts weekly. 5) Harden: 3 retries with backoff, honor "
    "rate limits, reuse last snapshot, $1/day cap, page ops on failure."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = FORMULA.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
