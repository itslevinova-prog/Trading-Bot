"""Backtest of the Nasdaq-only and crypto-only accounts through the live code (H-049). Research branch only, like check.py."""

import sys

import numpy as np
import pandas as pd

from check import book, funding_history, load, shuffled, signals, simulate, text


def coin_history():
    """Binance perpetuals until November 2023, afterwards Hyperliquid (200 days of history needed for the trend)."""
    from crypto_data import build
    from lab4 import panel
    from lab9 import hl_panel
    out = []
    C, F, Q, H, L = panel(build("crypto"))
    hC, hF, hQ, hH, hL = hl_panel()
    cut = pd.Timestamp("2023-12-01")
    for close, rate, volume, high, low, a, b, btc in ((C, F, Q, H, L, C.index[0], cut - pd.Timedelta(days=1), "BTCUSDT"), (hC, hF, hQ, hH, hL, cut, hC.index[-1], "BTC")):
        frames = {c: pd.DataFrame({"Close": close[c], "High": high[c], "Low": low[c], "Open": close[c].shift(1)}).dropna(subset=["Close", "High", "Low"]) for c in close}
        out.append((a, b, signals.coin_shares(frames, volume, close[btc]), close, rate.fillna(0)))
    alone = [(C.index[0], C.index[-1], out[0][2], C, F.fillna(0))]
    return out, alone


def dice(e):
    r, gen = e.pct_change().fillna(0).to_numpy(), np.random.default_rng(1)
    year = 365 if len(e) > 330 * (e.index[-1] - e.index[0]).days / 365.25 else 252
    begin = gen.integers(0, len(r) - 20, (4000, year // 20 + 1))
    path = np.cumprod(1 + r[(begin[..., None] + np.arange(20)).reshape(4000, -1)[:, :year]], 1)
    dd = (1 - path / np.maximum.accumulate(np.maximum(path, 1), 1)).max(1)
    return f"   Ein Jahr gewuerfelt: Median {np.median(path[:, -1]) - 1:+.0%}, schlechte 5 % {np.quantile(path[:, -1], .05) - 1:+.0%}, im Minus {(path[:, -1] < 1).mean():.0%}, Einbruch > 20 % {(dd > .2).mean():.0%}, > 30 % {(dd > .3).mean():.0%}"


def month(name, *data, first, a, b, **more):
    long, e = simulate(name, *data, first, b, **more)
    short, f = simulate(name, *data, first, a, **more)
    fresh = long["closed"][len(short["closed"]):]
    return f"{name} {a} bis {b}: {e.iloc[-1] / f.iloc[-1] - 1:+.2%}, {sum(t['pnl'] > 0 for t in fresh)} von {len(fresh)} fertigen Trades im Plus"


def main():
    data = load(sys.argv[1])
    daily = {s: data[s].dropna() for s in signals.ETFS}
    print("== Nasdaq-Bot (QQQ-Ruecksetzer)")
    for w in (2., 3., 4.):
        book.ACCOUNTS["nasdaq"]["dips"] = w
        for a in ("2001-06-01", "2020-07-01"):
            account, e = simulate("nasdaq", daily, {}, None, a, "2026-12-21")
            print(f"{w:g}x ab {a[:4]}:", text(account, e))
    book.ACCOUNTS["nasdaq"]["dips"] = 3.
    print(dice(simulate("nasdaq", daily, {}, None, "2001-06-01", "2026-12-21")[1]))
    t = pd.DataFrame(simulate("nasdaq", daily, {}, None, "2001-06-01", "2026-12-21")[0]["closed"])
    days = (t.exit_ts - t.entry_ts).dt.days
    print(f"   Trades pro Jahr {len(t) / 25.5:.0f}, Haltedauer Median {days.median():.0f} Tage, laengste {days.max()}, bester {t.pct.max():+.1%}, schlechtester {t.pct.min():+.1%}, mittlere Groesse {t['size'].mean() / 25000:.2f}x Start")
    print("   Treffer je Jahr", {int(y): f"{(q.pnl > 0).sum()}/{len(q)}" for y, q in t.groupby(t.exit_ts.dt.year) if y >= 2018})
    print(month("nasdaq", daily, {}, None, first="2026-01-02", a="2026-11-20", b="2026-12-21"))
    gen, real = np.random.default_rng(7), simulate("nasdaq", daily, {}, None, "2001-06-01", "2026-12-21")[1].iloc[-1]
    fake = []
    for _ in range(60):
        f = {s: shuffled(daily[s].iloc[-6500:], np.random.default_rng(int(gen.integers(1 << 30)))) for s in signals.ETFS}
        a, e = simulate("nasdaq", f, {}, None, "2001-06-01", "2026-12-21")
        fake.append((e.iloc[-1], np.mean([x["pnl"] > 0 for x in a["closed"]])))
    fake = np.array(fake)
    print(f"   Zufallsprobe: echt {real:,.0f} USD, gemischt Median {np.median(fake[:, 0]):,.0f}, besser als echt {(fake[:, 0] >= real).mean():.0%}, Treffer gemischt {fake[:, 1].mean():.0%}")

    mixed, alone = coin_history()
    crypto = funding_history()
    print("\n== Krypto-Bot: Gewichte (Dips, Funding-Kapital)")
    for dips, fund in ((1., 0.), (0., .7), (1., .6), (1.5, .5), (2., .3), (2.5, .15)):
        book.ACCOUNTS["krypto"] |= {"coins": dips, "funding": fund}
        for label, source in (("Hyperliquid ab 12/2023", mixed), ("nur Binance-Kurse", alone)):
            account, e = simulate("krypto", daily, {}, crypto, "2020-07-01", "2026-11-30", coins=source)
            print(f"{dips:g}x + {fund:.0%} {label}:", text(account, e))
            print(dice(e))
    book.ACCOUNTS["krypto"] |= {"coins": 1.5, "funding": .5}
    account, e = simulate("krypto", daily, {}, crypto, "2020-07-01", "2026-11-30", coins=mixed)
    t = pd.DataFrame(account["closed"])
    for b, q in t.groupby("block"):
        days = (q.exit_ts - q.entry_ts).dt.days
        print(f"   {b}: Haltedauer Median {days.median():.0f} Tage, schlechtester {q.pct.min():+.1%} ({q.loc[q.pct.idxmin(), 'symbol']})", {int(y): f"{(z.pnl > 0).sum()}/{len(z)}" for y, z in q.groupby(q.exit_ts.dt.year)})
    print(month("krypto", daily, {}, crypto, first="2026-06-01", a="2026-10-31", b="2026-11-30", coins=mixed))
    cost = book.COIN_COST, book.FUNDING_COST
    book.COIN_COST, book.FUNDING_COST = .0016, .004
    print("Kosten hoeher:", text(*simulate("krypto", daily, {}, crypto, "2020-07-01", "2026-11-30", coins=mixed)))
    book.COIN_COST, book.FUNDING_COST = cost


if __name__ == "__main__":
    main()
