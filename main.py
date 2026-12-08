"""Christmas Day Bitcoin Call v2: write the forecast to /output/entry.txt.

Deterministic, standard library only. No network, no randomness, no clock.
The text below is the whole entry: a priced-in bad-news relief case for
Bitcoin into Christmas Day 2026, built from figures verified live on 8 Dec 2026.
"""

import os

ENTRY = (
    "Bitcoin is near $47,850 on 8 Dec, up from a $40,833 low on 5 Dec but still "
    "~20% down on the week. The bad news is already priced. US spot ETFs lost "
    "$1.38B in December's first four sessions (1-4 Dec), after a record $6.20B "
    "November exit, yet 2 Dec brought a $190.2M inflow that broke a ten-session "
    "outflow streak. Funding has reset to about -1.1% annualised on 7 Dec, with "
    "$23.3B of perpetual open interest, so the crowded long is gone. The Fed's "
    "9 Dec decision is ~93.5% priced as a quarter-point hike to 4.00-4.25%. "
    "Post-halving issuance is only ~450 BTC a day. Assumes ETF redemptions keep "
    "fading and no 50bp surprise. Wrong if December ETF outflows top $1B in a "
    "week or the Fed hikes 50bp. Call: $55,000 on Christmas Day 2026, range "
    "$48,000-$62,000, 60% confident."
)


def main():
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError("entry must be 1-800 characters, got %d" % len(ENTRY))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
