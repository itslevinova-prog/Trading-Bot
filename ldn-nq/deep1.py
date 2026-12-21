"""Deep lab part 1: unchanged claude rules on years and markets never looked at before."""

import sys

import numpy as np

import claude
from backtest import load_csv  # noqa: F401  (same bar format)
from deep_core import MARKETS, NQ, Market, allow_trend, noise, run, show


def bars_of(path, year):
    import gzip
    import csv
    with gzip.open(path, "rt") as handle:
        return [(int(r[0]), *map(float, r[1:6])) for r in csv.reader(handle) if r and 1_577_836_800 <= int(r[0])]


def main(folder):
    markets = {}
    for name in MARKETS:
        m = markets[name] = Market(name, folder)
        years = {int(y): int((m.years == y).sum()) for y in np.unique(m.years)}
        print(f"{name}: {m.D} Tage, {m.dropped} verworfen, {years}")
    m = markets[NQ]
    r, n = run(m, noise(m), points=0.625, bp=0)
    history, live, trades = [], 0.0, 0
    for day, start, bars in claude.session_days(bars_of(f"{folder}/{NQ}.csv.gz", 2020)):
        if len(history) >= 14 and str(day) >= "2021":
            made = claude.trade_session(start, bars, history, 1e6)
            live += sum(t["pnl"] / t["qty"] / 2 / (t["risk_points"] / claude.STOP_SHARE) for t in made)
            trades += len(made)
        history.append(claude.profile(start, bars))
    late = m.years >= 2021
    print(f"Abgleich 2021-26: schneller Rechner {n[late].sum()} Trades {r[late].sum():+.1f}R, Live-Code {trades} Trades {live:+.1f}R")
    for label, length in (("claude", 0), ("claude-trend", 50)):
        print(f"\n=== {label}, Regeln unveraendert")
        for name, m in markets.items():
            allow = allow_trend(m.trend(length)) if length else None
            r, n = run(m, noise(m), allow)
            old, new = m.years < 2021, m.years >= 2021
            print(f"{name:14s} bis 2020: {show(r[old], n[old])} | ab 2021: {show(r[new], n[new])}")
            print("               " + " ".join(f"{str(y)[2:]}:{r[m.years == y].sum():+.0f}" for y in np.unique(m.years)))
    m = markets[NQ]
    print("\nNasdaq claude bis 2020 je nach Kosten (Basispunkte je Seite)")
    for bp in (0, 0.25, 0.5, 1, 2):
        r, n = run(m, noise(m), bp=bp)
        print(bp, show(r[m.years < 2021], n[m.years < 2021]), "| ab 2021", show(r[m.years >= 2021]))


if __name__ == "__main__":
    main(sys.argv[1])
