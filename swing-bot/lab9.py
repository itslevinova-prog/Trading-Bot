"""Swing lab part 9 (H-048): the money check. Real capital use, stress of costs and delay, crypto blocks on Hyperliquid.

Capital: funding spot is paid in full plus one third margin for its short; perpetuals need 1/3 margin, index
futures/CFDs 1/10. The sum may not exceed the account. Gross sizes are fixed multiples, no fitted weights.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

import sleeves as sl
from crypto_data import build
from data import load
from lab4 import panel
from lab6 import hyperliquid
from lab8 import line

warnings.filterwarnings("ignore")


def hl_panel():
    h = hyperliquid()
    idx = pd.date_range("2023-04-01", max(v[0].index[-1] for v in h.values()))
    get = lambda c: pd.DataFrame({k: v[0][c].reindex(idx) for k, v in h.items()})  # noqa: E731
    C = get("close")
    F = pd.DataFrame({k: v[1].rate.groupby((v[1].index - pd.Timedelta(minutes=30)).normalize()).sum().reindex(idx) for k, v in h.items()}).fillna(0)
    return C, F, (get("volume") * C).fillna(0), get("high"), get("low")


def years(r, per=365):
    return " ".join(f"{y % 100}:{((1 + q).prod() - 1) * 100:+.0f}" for y, q in r.groupby(r.index.year))


def bootstrap(r, horizon=365, n=4000, block=20, seed=1):
    v = r.to_numpy()
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, len(v) - block, (n, horizon // block + 1))
    path = v[(starts[..., None] + np.arange(block)).reshape(n, -1)[:, :horizon]]
    curve = np.cumprod(1 + path, 1)
    dd = (1 - curve / np.maximum.accumulate(np.maximum(curve, 1), 1)).max(1)
    e = curve[:, -1] - 1
    return f"1 Jahr: Median {np.median(e):+.0%}, schlechte 5% {np.quantile(e, .05):+.0%}, im Minus {(e < 0).mean():.0%}, Einbruch >30% {(dd > .3).mean():.0%}, >50% {(dd > .5).mean():.0%}"


def main(folder):
    data = load(folder)
    C, F, Q, H, L = panel(build("crypto"))
    ret = C.pct_change(fill_method=None).clip(upper=5)
    hC, hF, hQ, hH, hL = hl_panel()
    hret = hC.pct_change(fill_method=None).clip(upper=5)
    print("Hyperliquid", hC.shape, "Coins mit Daten je Jahr", hC.notna().groupby(hC.index.year).max().sum(axis=1).to_dict())

    print("\n== Krypto-Momentum: Belastung (ab 2020-07)")
    base, W = sl.crypto_momentum(C, F, Q, ret)
    line("Binance, 0,10 %", base)
    line("Binance, 0,20 %", sl.crypto_momentum(C, F, Q, ret, .0020)[0])
    line("Binance, 0,30 %", sl.crypto_momentum(C, F, Q, ret, .0030)[0])
    line("Binance, 1 Tag spaeter", sl.crypto_momentum(C, F, Q, ret, .0010, 1)[0])
    held = W.shift(1).fillna(0)
    pnl = held * ret.fillna(0) - held * F
    longs, shorts = pnl.where(held > 0, 0).sum(axis=1), pnl.where(held < 0, 0).sum(axis=1)
    line("  nur Long-Seite", longs)
    line("  nur Short-Seite", shorts)
    line("  Long-Seite minus BTC", longs - held.clip(lower=0).sum(axis=1) * ret["BTCUSDT"].fillna(0))
    line("  Short-Seite plus BTC", shorts - held.clip(upper=0).sum(axis=1) * ret["BTCUSDT"].fillna(0))
    top = pnl["2020-07":].sum().sort_values()
    print("  Gewinnbeitrag: Summe", round(top.sum(), 2), "beste 10 Coins", round(top.tail(10).sum(), 2), "schlechteste 10", round(top.head(10).sum(), 2), "| Funding-Anteil", round(-(held * F)["2020-07":].sum().sum(), 2),
          "| brutto", round(W.abs().sum(axis=1)["2020-07":].mean(), 2), "Umschlag je Tag", round((W - held).abs().sum(axis=1)["2020-07":].mean(), 3))
    for off in (.97, .9):
        cut = pnl.where(pnl.abs() < pnl.abs().stack().quantile(.9999) if off == .97 else pnl.abs() < .02, 0).sum(axis=1)
        line(f"  ohne Extremtage ({'0,01 %' if off == .97 else '>2 % je Coin'})", cut)
    hbase, hW = sl.crypto_momentum(hC, hF, hQ, hret)
    for nme, r in (("Hyperliquid 0,10 %", hbase), ("Hyperliquid 0,20 %", sl.crypto_momentum(hC, hF, hQ, hret, .0020)[0]), ("Hyperliquid 1 Tag spaeter", sl.crypto_momentum(hC, hF, hQ, hret, .0010, 1)[0])):
        q = r["2023-08":]
        m = (1 + q).resample("ME").prod() - 1
        c = (1 + q).cumprod()
        print(f"{nme}: {years(q)} | S {q.mean() / q.std() * 365 ** .5:.2f}, DD {(1 - c / c.cummax()).max():.0%}, Monate+ {(m > 0).mean():.0%}")
    b = base["2023-08":].reindex(hbase.index).dropna()
    print("Korrelation Hyperliquid/Binance", round(hbase.reindex(b.index).corr(b), 2), "| Binance gleiche Zeit", years(b))

    print("\n== Ruecksetzer: Belastung")
    dips, w = sl.us_dips(data)
    for label, kw in (("US, Schlusskurs", {}), ("US, 1 Tag spaeter", dict(delay=1)), ("US, 5fache Kosten", dict(cost=.001)), ("nur S&P+NDX", dict(basket="SPX+NDX")), ("nur NDX", dict(basket="NDX"))):
        r, w = sl.us_dips(data, **kw)
        r = r["1987":]
        c = (1 + r).cumprod()
        print(f"{label}: Treffer {w:.0%}, {(c.iloc[-1] ** (252 / len(r)) - 1) * 100:+.1f}%/J, S {r.mean() / r.std() * 252 ** .5:.2f}, DD {(1 - c / c.cummax()).max():.0%}, schlechtester Tag {r.min():.1%} am {r.idxmin().date()}, schlechtester Monat {((1 + r).resample('ME').prod() - 1).min():.1%} | {years(r['2015':], 252)}")
    night = sl.us_overnight(data)
    hdip, hw = sl.crypto_dips(hC, hF, hQ, hH, hL)
    cdip, cw = sl.crypto_dips(C, F, Q, H, L)
    print(f"Krypto Binance Treffer {cw:.0%} {years(cdip)} | Hyperliquid Treffer {hw:.0%} {years(hdip)}")
    fund, fw = sl.funding(C, F)
    claude = sl.intraday()

    print("\n== Portfolio mit echtem Kapitalbedarf (Vielfache des Kontos): US-Dips, US-Nacht, Krypto-Momentum, Krypto-Dips, Funding(Kapital), Claude")
    idx = pd.date_range("2020-07-01", "2026-11-30")
    g = lambda r: r[~r.index.duplicated()].reindex(idx).fillna(0)  # noqa: E731
    X = pd.DataFrame({"dips": g(dips), "night": g(night), "mom": g(base), "cdip": g(cdip), "fund": g(fund), "claude": g(claude) if claude is not None else 0.0})
    X.loc["2023-08":, "mom"] = hbase.reindex(idx)["2023-08":].fillna(0)  # the venue of the live bot as soon as it has data
    X.loc["2023-08":, "cdip"] = hdip.reindex(idx)["2023-08":].fillna(0)
    X.to_pickle("daily/blocks.pkl")
    rows = {}
    for mix in ((3, 0, 0, 0, .7, 0), (5, 0, 0, 0, .5, 0), (5, 0, 0, 1, .4, 0), (5, 3, 0, 1, .3, 0), (0, 0, 1, 0, .5, 0), (3, 0, 1, 0, .4, 0), (3, 2, 1, 0, .3, 0), (4, 3, 1, .5, .1, 0), (4, 3, 1.5, 0, 0, 0), (4, 3, 1, 0, .2, 2), (5, 4, 1.5, .5, 0, 3), (6, 5, 2, 0, 0, 4)):
        d, n, m, cd, f, cl = mix
        margin = (d + n + cl) / 10 + (m + cd) / 3 + f
        r = (X * list(mix)).sum(axis=1) - (max(d - 1, 0) * .15 + n * .1) * .05 / 365  # financing on the part above the account
        rows[mix] = r
        line(f"{mix} Marge {margin:.0%}", r)
        print("      ", years(r), "|", bootstrap(r))


if __name__ == "__main__":
    main(sys.argv[1])
