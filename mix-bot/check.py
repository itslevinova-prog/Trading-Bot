"""Backtest through the live code of the mix bot (signals.py, book.py and ldn-nq/claude.py), H-048.

Usage (research branch only): python mix-bot/check.py daily
Needs the caches of the swing lab: Yahoo daily bars, crypto and Hyperliquid history, Nasdaq minutes.
Fills: US closing prices and opens, crypto daily closes. Funding rule: `WINDOW`/`ENTER` as in run.py.
"""

from collections import defaultdict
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


def simulate(name, daily, claude_by_day, crypto, first, last, window=7, enter=.0005, coins=None):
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
    days = pd.date_range(first, last) if crypto or coins else index
    sessions = daily["SPY"].index
    for day in days:
        if day in us:
            row = {s: daily[s].loc[day] for s in signals.ETFS if day in daily[s].index}
            book.close_night(account, 0, {s: r.Open for s, r in row.items()})
            book.add_claude(account, claude_by_day.get(day, []) if claude_by_day else [])
            prices = {s: r.Close for s, r in row.items()}
            book.trade_dips(account, day, prices, {s: float(dips[s].loc[day]) for s in prices}, note)
            book.open_night(account, day, prices, {s: float(nights[s].loc[day]) for s in prices}, note)
            k = sessions.get_loc(day)
            book.pay_financing(account, (sessions[k + 1] - day).days if k + 1 < len(sessions) else 1)
        for part, (start, end, shares, close, rates) in enumerate(coins or ()):
            if day not in close.index:
                continue
            live = start <= day <= end
            now, fee = close.loc[day], rates.loc[day]
            held = {c for c in account["coins"] if c.endswith(f"|{part}")}
            book.pay_coin_funding(account, {c: fee[c.split("|")[0]] for c in held})
            wanted, prices = {}, {}
            for c, v in shares.items():
                tag = f"{c}|{part}"
                share = float(v.get(day, 0.0)) if live else 0.0
                if not share and tag not in held:
                    continue
                price = now[c]
                if not np.isfinite(price):      # no longer listed: out at the last known price
                    share, price = 0.0, account["coins"][tag]["mark"] if tag in held else np.nan
                if np.isfinite(price):
                    wanted[tag], prices[tag] = share, price
            book.trade_coins(account, day, prices, wanted, dict.fromkeys(wanted, ""))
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


def shuffled(frame, rng):
    """The same days in random order: same drift and swings, but no memory from day to day."""
    order = rng.permutation(len(frame) - 1) + 1
    base = frame.Close.shift(1)
    parts = {k: (frame[k] / base).to_numpy()[order] for k in ("Open", "High", "Low", "Close")}
    close = np.r_[100.0, 100 * np.cumprod(parts["Close"])]
    out = {k: np.r_[100.0, close[:-1] * v] for k, v in parts.items()}
    return pd.DataFrame(out, frame.index)


def main():
    data = load(sys.argv[1])
    daily = {s: data[s].dropna() for s in signals.ETFS}
    print("== Nur US-Teil seit 2001 (ohne Claude-Regel und Funding)")
    for name in book.ACCOUNTS:
        print(name, text(*simulate(name, daily, {}, None, "2001-06-01", "2026-12-18")))
    print("\n== Crash-Probe: US-Teil auf den Indizes selbst 1987-2000")
    index = dict(zip(signals.ETFS, ("^GSPC", "^NDX", "^DJI", "^RUT")))
    old = {s: data[i][["Open", "High", "Low", "Close"]].dropna() for s, i in index.items()}
    common = sorted(set.intersection(*(set(f.index) for f in old.values())))
    old = {s: f.loc[common] for s, f in old.items()}
    print("Beginn der Daten", common[0].date())
    start = max(pd.Timestamp("1987-01-02"), common[260])
    print("treffer", text(*simulate("treffer", old, {}, None, start, "2000-12-29")))
    print("\n== Zufallsprobe: Tage gemischt, 60 Durchgaenge, US-Teil 2001-2026")
    rng, found = np.random.default_rng(5), {n: [] for n in book.ACCOUNTS}
    length = min(len(f) for f in daily.values())
    for _ in range(60):
        order = np.random.default_rng(rng.integers(1 << 30))
        seed = int(order.integers(1 << 30))
        fake = {s: shuffled(f.iloc[-length:], np.random.default_rng(seed)) for s, f in daily.items()}
        for name in book.ACCOUNTS:
            a, e = simulate(name, fake, {}, None, "2001-06-01", "2026-12-18")
            years = (e.index[-1] - e.index[0]).days / 365.25
            found[name].append(((e.iloc[-1] / book.START_BALANCE) ** (1 / years) - 1 if e.iloc[-1] > 0 else -1, np.mean([t["pnl"] > 0 for t in a["closed"] if t["block"] == "dips"])))
    for name, rows in found.items():
        x = np.array(rows)
        a, e = simulate(name, daily, {}, None, "2001-06-01", "2026-12-18")
        real = (e.iloc[-1] / book.START_BALANCE) ** (365.25 / (e.index[-1] - e.index[0]).days) - 1
        print(f"{name}: echt {real:+.1%}/J; gemischt Median {np.median(x[:, 0]):+.1%}, beste 5 % {np.quantile(x[:, 0], .95):+.1%}, Anteil besser als echt {(x[:, 0] >= real).mean():.0%}; Ruecksetzer-Treffer gemischt {x[:, 1].mean():.0%}")
    trades, crypto = claude_trades("2020-05-20"), funding_history()
    print("\n== Alles, 2020-07-01 bis 2026-11-30")
    for name in book.ACCOUNTS:
        a, e = simulate(name, daily, trades, crypto, "2020-07-01", "2026-11-30")
        print(name, text(a, e))
        r = e.pct_change().fillna(0).to_numpy()
        gen = np.random.default_rng(1)
        begin = gen.integers(0, len(r) - 20, (4000, 19))
        path = np.cumprod(1 + r[(begin[..., None] + np.arange(20)).reshape(4000, -1)[:, :365]], 1)
        dd = (1 - path / np.maximum.accumulate(np.maximum(path, 1), 1)).max(1)
        print(f"   Ein Jahr, 4000 gewuerfelte Verlaeufe: Median {np.median(path[:, -1]) - 1:+.0%}, schlechte 5 % {np.quantile(path[:, -1], .05) - 1:+.0%}, im Minus {(path[:, -1] < 1).mean():.0%}, Einbruch > 20 % {(dd > .2).mean():.0%}, > 30 % {(dd > .3).mean():.0%}")
        t = pd.DataFrame(a["closed"])
        for since in ("2025-12-01", "2026-10-31"):
            q = t[pd.to_datetime(t.exit_ts.where(t.block.isin(["dips", "funding"]))).ge(since).fillna(False)]
            print(f"   seit {since}: Konto {e.iloc[-1] / e[:since].iloc[-1] - 1:+.1%}, fertige Dips/Funding {len(q)}, Treffer {(q.pnl > 0).mean():.0%}")
    print("\n== Letzter Monat 19.11. bis 18.12.2026 (Funding nur bis 30.11. in den Archiven, darum ohne Funding)")
    for name in book.ACCOUNTS:
        a, e = simulate(name, daily, trades, None, "2026-06-01", "2026-12-18")
        b, f = simulate(name, daily, trades, None, "2026-06-01", "2026-11-18")
        fresh = a["closed"][len(b["closed"]):]
        print(name, f"{e.iloc[-1] / f.iloc[-1] - 1:+.2%}", {k: f"{sum(t['pnl'] > 0 for t in fresh if t['block'] == k)}/{sum(t['block'] == k for t in fresh)} im Plus, {sum(t['pnl'] for t in fresh if t['block'] == k):+,.0f} USD" for k in ("dips", "night", "claude")})
    print("\n== Kosten: ETF doppelt, Nasdaq +2 bp je Trade, Funding x1,6")
    normal = book.ETF_COST, book.FUTURE_FEE, book.FUNDING_COST
    book.ETF_COST, book.FUTURE_FEE, book.FUNDING_COST = .0003, .00023, .004
    for name in book.ACCOUNTS:
        print(name, text(*simulate(name, daily, trades, crypto, "2020-07-01", "2026-11-30")))
    book.ETF_COST, book.FUTURE_FEE, book.FUNDING_COST = normal


if __name__ == "__main__":
    main()
