#!/usr/bin/env python3
"""Solana Price Call: One Number, One Case.

Writes a single 237-character SOL/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to entry.txt in MAKEFUN_OUTPUT_DIR
(or /output when that variable is unset).

The call is grounded in the market as of 4 December 2026 (~13:10 UTC):
SOL traded near $67, up ~3.7% in 24 hours after bouncing off a
$62.35 capitulation low on 3 December, when BTC crashed toward
$50,700 on US quantum-encryption warnings and over $2B of crypto
liquidations flushed leveraged longs. SOL is down ~27% over 30 days,
so this is a relief bounce, not a trend reversal: the base case is a
retest of the $71.53 high printed on 3 December, just above the
$70.87 high of 4 December. $63.70 is the invalidation level: a break
below the 4 December low means fresh selling, not a bounce.
"""

import os

FORECAST = (
    "SOL/USD $71.40 at 21:00 WIB, 5 Dec 2026: SOL bounced from its "
    "$62.35 capitulation low to ~$67 after $2B of crypto liquidations "
    "flushed longs while BTC held $50k, so the relief bounce retests "
    "the $71.53 Dec 3 high. Wrong if $63.70 breaks."
)


def main() -> None:
    assert 1 <= len(FORECAST) <= 300, f"forecast is {len(FORECAST)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(f"wrote entry.txt ({len(FORECAST)} chars)")


if __name__ == "__main__":
    main()
