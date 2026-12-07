"""Read-only check that the public Hyperliquid data for all markets has the expected shape."""

import sys
import time

from market import HL_PREFIX, Market, ranked_candidates


def main():
    market = Market()
    now = int(time.time())
    dexes = market.dexes(now)
    print(f"Perp-Dexes: {len(dexes)} ({', '.join(name or 'nativ' for name in dexes)})")
    mids = market.mids(dexes)
    other = sorted(coin for coin in mids if ":" in coin)
    print(f"Kurse: {len(mids)} Märkte, davon {len(other)} HIP-3, z. B. {', '.join(other[:8])}")
    sample = next((coin for coin in ("xyz:TSLA", "xyz:GOLD", "xyz:XYZ100") if coin in mids), other[0] if other else None)
    atr = market.atr(f"{HL_PREFIX}{sample}", now) if sample else None
    print(f"ATR {sample}: {atr}")
    wallet = ranked_candidates(market.leaderboard())[0].wallet
    positions = market.positions(wallet, dexes)
    print(f"Positionen eines Top-Kontos über alle Dexes: {positions}")
    if len(dexes) < 2 or not other or not atr:
        sys.exit("Hyperliquid liefert die erwarteten Daten nicht")


if __name__ == "__main__":
    main()
