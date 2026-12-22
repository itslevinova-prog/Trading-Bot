"""Backtest through the live code of the mix bot (signals.py, book.py and ldn-nq/claude.py), H-048.

Usage (research branch only): python mix-bot/check.py daily
Needs the caches of the swing lab: Yahoo daily bars, crypto and Hyperliquid history, Nasdaq minutes.
Fills: US closing prices and opens, crypto daily closes. Funding rule: `WINDOW`/`ENTER` as in run.py.
"""

from collections import defaultdict
import copy
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "mix-bot"), str(ROOT / "ldn-nq"), str(ROOT / "swing-bot")]

import book  # noqa: E402
import claude  # noqa: E402
from data import load  # noqa: E402
import signals  # noqa: E402


def claude_trades(first):
    f = pd.read_csv("history/usatechidxusd.csv.gz", header=None)
    f = f[f[0] >= pd.Timestamp(first, tz="UTC").timestamp()]
    bars = [(int(a), *rest) for a, *rest in f.itertuples(index=False, name=None)]
    history, out = [], defaultdict(list)
    for day, start, session in claude.session_days(bars):
        out[pd.Timestamp(day)] = claude.trade_session(start, session, history, 1e7)
        history.append(claude.profile(start, session))
    return out


def funding_history():
    """Binance only before June 2023, afterwards Hyperliquid short against Binance spot."""
    from crypto_data import build
    from lab4 import panel
    from lab6 import matrices
    from spot_data import spot
    C, F, *_ = panel(build("crypto"))
    s = spot("crypto")
    names = sorted(set(s) & set(C.columns) - {"BTCSTUSDT", "FTTUSDT", "GLMRUSDT", "IDEXUSDT", "MDTUSDT", "RADUSDT", "RAYUSDT", "STRAXUSDT"})
    S = pd.DataFrame({n: s[n].close.reindex(C.index) for n in names})
    V = pd.DataFrame({n: s[n].quote.reindex(C.index) for n in names}).fillna(0)
    hS, hV, hP, hF, hQ = matrices()
    hV = pd.DataFrame(np.minimum(hV, hQ), hS.index, hS.columns)
    return {"old": (S, C[names], F[names], V), "new": (hS, hP, hF, hV)}


def simulate(name, daily, claude_by_day, crypto, first, last, window=7, enter=.0005):
    account = book.new_account(name)
    index = [d for d in daily["SPY"].index if pd.Timestamp(first) <= d <= pd.Timestamp(last)]
    dips = {s: signals.dip_share(daily[s]) for s in signals.ETFS}
    nights = {s: signals.night_share(daily[s]) for s in signals.ETFS}
    note = dict.fromkeys(signals.ETFS, "")
    pack = {}
    if crypto:
        for key, (S, P, F, V) in crypto.items():
            pack[key] = (S, P, F.fillna(0), F.rolling(window, min_periods=window).mean(), V.rolling(14, min_periods=5).mean())
    curve, us = {}, set(index)
    days = pd.date_range(first, last) if crypto else index
    sessions = daily["SPY"].index
    for day in days:
        if day in us:
            row = {s: daily[s].loc[day] for s in signals.ETFS if day in daily[s].index}
            book.close_night(account, 0, {s: r.Open for s, r in row.items()})
            book.add_claude(account, claude_by_day.get(day, []))
            prices = {s: r.Close for s, r in row.items()}
            book.trade_dips(account, day, prices, {s: float(dips[s].loc[day]) for s in prices}, note)
            book.open_night(account, day, prices, {s: float(nights[s].loc[day]) for s in prices}, note)
            k = sessions.get_loc(day)
            book.pay_financing(account, (sessions[k + 1] - day).days if k + 1 < len(sessions) else 1)
        if crypto and account["weights"]["funding"]:
            for key in ("old", "new"):
                use = key == ("old" if day < pd.Timestamp("2023-06-01") else "new")
                S, P, F, G, V = pack[key]
                if day not in S.index:
                    continue
                tag = {c: c + "|" + key for c in S.columns}
                s, p, g, v = S.loc[day], P.loc[day], G.loc[day], V.loc[day]
                fine = s.notna() & p.notna()
                quotes = {tag[c]: (s[c], p[c]) for c in S.columns[fine]}
                held = [c for c in S.columns if tag[c] in account["funding"]]
                book.mark_funding(account, quotes, {tag[c]: F.at[day, c] for c in held})
                leave = {tag[c]: "" for c in held if not use or tag[c] not in quotes or not g[c] > 0}
                order = g[fine & (g > enter) & (v > 1e6) & (p / s - 1 > -.01)].sort_values(ascending=False).index if use else []
                book.trade_funding(account, day, [(tag[c], "") for c in order], leave, quotes)
        curve[day] = book.equity(account)
    return account, pd.Series(curve)


def text(account, e):
    r = e.pct_change().fillna(e.iloc[0] / book.START_BALANCE - 1)
    m = (1 + r).resample("ME").prod() - 1
    span = (e.index[-1] - e.index[0]).days / 365.25
    t = pd.DataFrame(account["closed"])
    cells = {b: f"{(q.pnl > 0).mean():.0%} von {len(q)} ({q.pnl.sum():+,.0f} USD, je Trade {q.pct.mean():+.2%})" for b, q in t.groupby("block")}
    years = " ".join(f"{y % 100:02d}:{((1 + q).prod() - 1) * 100:+.0f}" for y, q in r.groupby(r.index.year))
    return (f"{e.iloc[-1] / book.START_BALANCE - 1:+.0%} gesamt, {(e.iloc[-1] / book.START_BALANCE) ** (1 / span) - 1:+.1%}/J, DD {(1 - e / e.cummax()).max():.1%}, Monate+ {(m > 0).mean():.0%}, schlechtester Monat {m.min():+.1%}, "
            f"schlechtester Tag {r.min():+.1%} am {r.idxmin().date()}\n   Treffer alle {(t.pnl > 0).mean():.0%} von {len(t)} | {cells}\n   {years}")


def main():
    data = load(sys.argv[1])
    daily = {s: data[s] for s in signals.ETFS}
    fast = signals.dip_share(daily["SPY"])
    print("Letzte Stimmen SPY", fast.tail(5).round(2).to_dict())
    print("\n== Nur US-Teil der Regeln seit 2001 (ohne Claude-Regel und Funding)")
    for name in book.ACCOUNTS:
        a, e = simulate(name, daily, {}, None, "2001-06-01", "2026-12-18")
        print(name, text(a, e))
    trades = claude_trades("2020-05-20")
    crypto = funding_history()
    print("\n== Alles, 2020-07-01 bis 2026-11-30")
    base = copy.deepcopy(book.ACCOUNTS)
    for window, enter in ((7, .0005), (7, .001), (5, .0005), (5, .001)):
        for name in book.ACCOUNTS:
            a, e = simulate(name, daily, trades, crypto, "2020-07-01", "2026-11-30", window, enter)
            print(f"{name} Funding {window}T > {enter:.2%}:", text(a, e))
    print("\n== Belastung (geld): Kosten verdoppelt")
    book.ETF_COST, book.FUTURE_FEE, book.FUNDING_COST = book.ETF_COST * 2, .0003, book.FUNDING_COST * 1.6
    for name in book.ACCOUNTS:
        print(name, text(*simulate(name, daily, trades, crypto, "2020-07-01", "2026-11-30")))
    book.ETF_COST, book.FUTURE_FEE, book.FUNDING_COST = .00015, .00003, .0025
    print("\n== Andere Gewichte (US-Dips, Nacht, Claude, Funding)")
    for w in ((3, 0, 2, .5), (3, 2, 3, .2), (4, 3, 3, 0), (3, 3, 4, 0), (2, 2, 2, .4), (5, 4, 4, 0)):
        book.ACCOUNTS["probe"] = dict(zip(("dips", "night", "claude", "funding"), map(float, w)))
        print(w, text(*simulate("probe", daily, trades, crypto, "2020-07-01", "2026-11-30")))
    book.ACCOUNTS.clear()
    book.ACCOUNTS.update(base)


if __name__ == "__main__":
    main()
