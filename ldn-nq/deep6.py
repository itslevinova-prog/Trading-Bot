"""Deep lab part 6: the live code of all claude variants, session by session over all years."""

import csv
import gzip
import sys

import claude
from deep_core import NQ


def account_line(book, first, last):
    trades = [t for t in book["closed"] if first <= t["day"][:4] <= last]
    equity = peak = 25_000.0
    dd = 0.0
    for t in trades:
        equity += t["pnl"]
        peak = max(peak, equity)
        dd = max(dd, 1 - equity / peak)
    wins, losses = sum(t["pnl"] for t in trades if t["pnl"] > 0), -sum(t["pnl"] for t in trades if t["pnl"] < 0)
    return f"{len(trades):5d} Trades {equity / 25_000 - 1:+7.1%} PF {wins / max(losses, 1):.2f} DD {dd:5.1%} schlechtester {min((t['pnl'] for t in trades), default=0):+.0f}"


def main(folder):
    with gzip.open(f"{folder}/{NQ}.csv.gz", "rt") as handle:
        bars = [(int(r[0]), *map(float, r[1:6])) for r in csv.reader(handle) if r]
    closes = {str(day): b[-1][4] for day, _, b in claude.session_days(bars)}
    for first in ("2015", "2021"):
        part = [b for b in bars if b[0] >= (int(first) - 1970 - 1) * 31_556_952 + 31_556_952 * 0.9]
        for name, variant in claude.VARIANTS.items():
            book = claude.new_book(first + "-01-01")
            claude.update(book, part, closes=closes if variant else None, night=variant.get("night", False))
            print(f"ab {first} {name:13s} {account_line(book, first, '2026')} | R {sum(t['r'] for t in book['closed']):+.0f}"
                  + (f" davon Nacht {sum(t['r'] for t in book['closed'] if t['exit_reason'] == 'night_end'):+.0f}" if variant.get("night") else ""), flush=True)
    for year in range(2015, 2027):
        part = [b for b in bars if (year - 1970) * 31_556_952 - 60 * 86_400 <= b[0] < (year - 1969) * 31_556_952 + 86_400]
        cells = []
        for name, variant in claude.VARIANTS.items():
            book = claude.new_book(f"{year}-01-01")
            claude.update(book, part, closes=closes if variant else None, night=variant.get("night", False))
            cells.append(f"{name} {account_line(book, str(year), str(year))}")
        print(year, " | ".join(cells))
    recent = [b for b in bars if b[0] >= 1_792_000_000]  # mid October 2026
    for name, variant in claude.VARIANTS.items():
        book = claude.new_book("2026-11-19")
        claude.update(book, recent, closes=closes if variant else None, night=variant.get("night", False))
        print(f"letzter Monat {name}: {account_line(book, '2026', '2026')}")

    import pandas as pd
    import market
    import time
    now = int(time.time())
    fut = claude.session_closes(market.download_hourly())
    print(f"Yahoo: {len(fut)} Schlusskurse, 200-Tage-Trend {claude.trend_side([fut[k] for k in sorted(fut)], 200)}")
    keys = sorted(set(fut) & set(closes))
    jump = [(b, (fut[b] / fut[a]) / (closes[b] / closes[a]) - 1) for a, b in zip(keys, keys[1:])]
    print("Tage mit Sprung Futures gegen Index > 0,35 %: " + ", ".join(f"{d} {x:+.2%}{' (Rollwoche)' if claude.is_roll(pd.Timestamp(d).date()) else ''}" for d, x in jump if abs(x) > 0.0035))
    data = market.download(now - market.MAX_AGE, now, now)["nq"]
    for name, variant in claude.VARIANTS.items():
        book = claude.new_book("2026-12-01")
        claude.update(book, data, closes=fut if variant else None, night=variant.get("night", False))
        print(f"Yahoo-Futures {name}: {account_line(book, '2026', '2026')} " + "; ".join(f"{t['day']} {t['side']} {t['exit_reason']} {t['pnl']:+.0f}" for t in book["closed"]))


if __name__ == "__main__":
    main(sys.argv[1])
