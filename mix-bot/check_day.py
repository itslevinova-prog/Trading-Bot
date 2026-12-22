"""Backtest of the day-trading account through the live code (H-050). Research branch only, like check.py."""

from collections import defaultdict

import numpy as np
import pandas as pd

from check import book, claude_trades
from check_single import dice
from crypto_5m import HOLDOUT, load
import panic


def coins():
    old, new = load(), load(coins=HOLDOUT, name="holdout.pkl")
    out = {}
    for group in (old, new):
        for c, f in group.items():
            out[c] = panic.frame(pd.DataFrame({"Open": f.open, "High": f.high, "Low": f.low, "Close": f.close}).set_axis(f.index.as_unit("s").astype("int64"), axis=0))
    return out, set(old), set(new)


def simulate(events, trades, weights=(3., 2.), first="2020-02-01", last="2026-12-18"):
    book.ACCOUNTS["probe"] = {"dips": 0., "night": 0., "claude": weights[0], "funding": 0., "panic": weights[1]}
    account, curve, by_day = book.new_account("probe"), {}, defaultdict(list)
    for e in events:
        by_day[pd.Timestamp(e[0], unit="s").normalize()].append(e)
    for day in pd.date_range(first, last):
        book.trade_panic(account, by_day.get(day, []))
        book.add_claude(account, trades.get(day, []))
        curve[day] = book.equity(account)
    return account, pd.Series(curve)


def text(account, e):
    r = e.pct_change().fillna(e.iloc[0] / book.START_BALANCE - 1)
    m = (1 + r).resample("ME").prod() - 1
    t = pd.DataFrame(account["closed"])
    cells = {b: f"{(q.pnl > 0).mean():.0%} von {len(q)}, {q.pct.mean():+.2%}, Dauer {((q.exit_ts - q.entry_ts).median()) / 60:.0f} min" for b, q in t.groupby("block")}
    years = " ".join(f"{y % 100}:{((1 + q).prod() - 1) * 100:+.0f}" for y, q in r.groupby(r.index.year))
    span = len(r) / 365.25
    return (f"{(e.iloc[-1] / book.START_BALANCE) ** (1 / span) - 1:+.1%}/J, DD {(1 - e / e.cummax()).max():.1%}, Monate+ {(m > 0).mean():.0%}, schlechtester Monat {m.min():+.1%}, Tag {r.min():+.1%} am {r.idxmin().date()} | Treffer {(t.pnl > 0).mean():.0%} von {len(t)} ({len(t) / span:.0f}/J) {cells} | {years}")


def main():
    frames, seen, unseen = coins()
    trades = claude_trades("2020-01-05")
    span = lambda fs: panic.all_events(fs, {}, min(int(f.index[0]) for f in fs.values()), max(int(f.index[-1]) for f in fs.values()))  # noqa: E731
    events = span(frames)
    crash = pd.Timestamp("2025-10-10").timestamp()
    calm = [e for e in events if not crash <= e[0] < crash + 2 * 86400]
    new = book.weight
    for label, rule, limit in (("ALT  (immer 5 %, max 1,5x)", lambda fall, many: 1., 1.5), ("NEU  (nach Tiefe und Breite, max 2x)", new, 2.)):
        book.weight = rule
        print(f"\n{label}")
        print("  nur Krypto                 ", text(*simulate(events, {}, (0., limit))))
        print("  nur Krypto ohne 10.10.2025 ", text(*simulate(calm, {}, (0., limit))))
        a, e = simulate(events, trades, (3., limit))
        print("  mit Nasdaq 3x              ", text(a, e))
        print(dice(e))
        a2, e2 = simulate(calm, trades, (3., limit))
        print("  mit Nasdaq, ohne 10.10.2025", text(a2, e2))
        t = pd.DataFrame(a["closed"])
        t["day"] = pd.to_datetime(t.exit_ts, unit="s")
        for start in ("2025-12-19", "2026-11-19"):
            q = t[t.day >= start]
            print(f"  seit {start}: Konto {e.iloc[-1] / e[:start].iloc[-2] - 1:+.1%}", {b: f"{(g.pnl > 0).sum()}/{len(g)} im Plus, {g.pnl.sum() / q.pnl.sum():.0%} des Gewinns" for b, g in q.groupby("block")})
        q = t[t.block == "panic"]
        print("  Krypto-Einsatz je Haelfte im Schnitt", f"{(q['size'] / 25000).median():.3f}", "schlechtester Einzeltrade", f"{q.pct.min():+.1%}")
        costs = book.PANIC_COST, book.FUTURE_FEE
        book.PANIC_COST, book.FUTURE_FEE = .0025, .0002
        print("  Kosten hoeher              ", text(*simulate(events, trades, (3., limit))))
        book.PANIC_COST, book.FUTURE_FEE = costs


if __name__ == "__main__":
    main()
