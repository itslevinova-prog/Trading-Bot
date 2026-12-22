"""Swing lab part 10 (H-048): the same coin on two venues - long where funding is low, short where it is high.

Both legs are perpetuals (Hyperliquid and Binance), so price moves cancel out. 1 USD of equity carries `gross`
per leg. Rules chosen until 2024, checked on 2025 and 2026. Costs are for both legs together, per side.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

from crypto_data import build
from lab4 import panel
from lab5 import harvest
from lab9 import bootstrap, hl_panel, years

warnings.filterwarnings("ignore")


def pair_names(hl, bi):
    out = {}
    for n in hl:
        for b in ((f"1000{n[1:]}USDT", f"1000000{n[1:]}USDT") if n.startswith("k") else (f"{n}USDT", f"1000{n}USDT")):
            if b in bi:
                out[n] = b
                break
    return out


def spread_panels():
    C, F, Q, H, L = panel(build("crypto"))
    hC, hF, hQ, hH, hL = hl_panel()
    names = pair_names(list(hC), set(C))
    idx = pd.date_range("2023-05-01", min(C.index[-1], hC.index[-1]))
    A = hC[list(names)].reindex(idx)
    B = C[list(names.values())].reindex(idx)
    B.columns = list(names)
    ratio = (A / B).median()
    scale = ratio.map(lambda v: min((1e-6, 1e-3, 1., 1e3, 1e6), key=lambda s: abs(np.log(v / s))) if v > 0 else np.nan)
    good = (ratio / scale - 1).abs() < .05
    print("Paare", len(names), "passend", int(good.sum()), "unpassend", list(good.index[~good]))
    names = {n: b for n, b in names.items() if good[n]}
    cols = list(names)
    A = A[cols] / scale[cols]
    pick = lambda X: X[[names[n] for n in cols]].reindex(idx).set_axis(cols, axis=1)  # noqa: E731
    return dict(A=A, B=B[cols], FA=hF[cols].reindex(idx).fillna(0), FB=pick(F).fillna(0), VA=hQ[cols].reindex(idx).fillna(0), VB=pick(Q).fillna(0), HA=hH[cols].reindex(idx) / scale[cols], HB=pick(H))


def both_ways(d):
    """Direction 1: short Hyperliquid, long Binance. Direction 2: the other way round."""
    j = lambda x, y: np.hstack([x.to_numpy(float), y.to_numpy(float)])  # noqa: E731
    long_, short = j(d["B"], d["A"]), j(d["A"], d["B"])
    pay = j(d["FA"] - d["FB"], d["FB"] - d["FA"])
    return long_, short, pay


def main(folder):
    d = spread_panels()
    idx, cols = d["A"].index, list(d["A"])
    N = len(cols)
    gap = (d["FA"] - d["FB"]).where(d["A"].notna() & d["B"].notna())
    liquid = pd.DataFrame(np.minimum(d["VA"], d["VB"]), idx, cols).rolling(14, min_periods=5).mean()
    for y in ("2023", "2024", "2025", "2026"):
        q = gap.loc[y].where(liquid.loc[y] > 1e6).stack()
        print(y, f"|Differenz| je Tag: Mittel {q.abs().mean():.3%}, Median {q.abs().median():.3%}, Anteil >0,1 %: {(q.abs() > .001).mean():.0%}, >0,3 %: {(q.abs() > .003).mean():.1%}; HL teurer {(q > 0).mean():.0%}; Coins {liquid.loc[y].gt(1e6).sum(axis=1).mean():.0f}")
    dev = (d["A"] / d["B"] - 1).where(liquid > 1e6)
    print("Preisabstand der Boersen (Tagesschluss): Median", f"{dev.stack().abs().median():.3%}", "99 %", f"{dev.stack().abs().quantile(.99):.2%}")
    L, S, P = both_ways(d)
    ok_all = {f: np.tile((liquid > f).to_numpy(), 2) for f in (3e5, 1e6, 5e6)}
    rows, store = [], {}
    for window, enter, leave, places, floor, cost, delay in itertools.product((1, 2, 3, 5, 7), (.0005, .001, .002, .003), (0., .0002, .0005), (5, 10, 20), (3e5, 1e6, 5e6), (.0015, .003), (0, 1)):
        sig = pd.DataFrame(P).rolling(window, min_periods=window).mean().shift(delay).to_numpy()
        eq, pnl, when, days, coin = harvest(L, S, P, sig, ok_all[floor], enter, leave, places, 1. / places, cost, .02)
        if len(pnl) < 40:
            continue
        e = pd.Series(eq, idx).pct_change().fillna(0)
        key = (window, enter, leave, places, floor, cost, delay)
        store[key] = (e, pnl, when, days, coin)
        early = when < (idx < "2025").sum()
        m = (1 + e).resample("ME").prod() - 1
        rows.append(dict(zip(("window", "enter", "leave", "places", "floor", "cost", "delay"), key)) | dict(n=len(pnl), win0=(pnl[early] > 0).mean(), win1=(pnl[~early] > 0).mean(), avg0=pnl[early].mean(), avg1=pnl[~early].mean(),
                    ann0=(1 + e[:"2024"]).prod() ** (365 / len(e[:"2024"])) - 1, ann1=(1 + e["2025":]).prod() ** (365 / len(e["2025":])) - 1, dd=(1 - (1 + e).cumprod() / (1 + e).cumprod().cummax()).max(),
                    sh=e.mean() / (e.std() or 1) * 365 ** .5, worst=pnl.min(), days=days.mean(), months=(m > 0).mean()))
    t = pd.DataFrame(rows)
    print(len(t), "Einstellungen, 1x je Boerse. Rangkorrelation 23-24 -> 25-26", round(t.ann0.corr(t.ann1, method="spearman"), 2))
    for col in ("window", "enter", "leave", "places", "floor", "cost", "delay"):
        for v, q in t.groupby(col):
            print(f"  {col} {v}: Treffer {q.win0.mean():.0%}/{q.win1.mean():.0%}, je Trade {q.avg0.mean():+.2%}/{q.avg1.mean():+.2%}, Jahr {q.ann0.median():+.1%}/{q.ann1.median():+.1%}, DD {q.dd.median():.1%}, {q.days.mean():.0f}T")
    for delay in (0, 1):
        print(f"Beste nach 2023-24, Kosten 0,30 % je Seite fuer beide Boersen, Verzug {delay}")
        for _, r in t[(t.cost == .003) & (t.delay == delay)].sort_values("ann0", ascending=False).head(10).iterrows():
            e, pnl, when, days, coin = store[(r.window, r.enter, r.leave, r.places, r.floor, r.cost, r.delay)]
            print(f"  F{r.window:.0f} rein>{r.enter:.2%} raus<{r.leave:.2%} P{r.places:.0f} U>{r.floor / 1e6:.1f}M: {r.win0:.0%}/{r.win1:.0%} von {r.n:.0f}, {r.days:.0f}T, {r.avg0:+.2%}/{r.avg1:+.2%}, Jahr {r.ann0:+.0%}/{r.ann1:+.0%}, S {r.sh:.1f}, DD {r.dd:.1%}, schlechtester {r.worst:+.1%}, Monate+ {r.months:.0%} | {years(e)}")
    # detail of a middle setting
    key = (3, .001, .0002, 10, 1e6, .003, 1)
    e, pnl, when, days, coin = store[key]
    print("\nMittlere Einstellung", key, bootstrap(e))
    print("Richtung short HL:", f"{(coin < N).mean():.0%}", "Gewinn short HL", round(pnl[coin < N].sum(), 2), "short Binance", round(pnl[coin >= N].sum(), 2))
    s = pd.Series(pnl).groupby([cols[c % N] for c in coin]).agg(["sum", "count"]).sort_values("sum")
    print("beste", s.tail(8).to_dict("index"), "\nschlechteste", s.head(6).to_dict("index"))
    jump = []
    for w, k, c in zip(when, days, coin):
        side = "HA" if c < N else "HB"
        start = (d["A"] if c < N else d["B"]).iloc[w, c % N]
        jump.append(d[side].iloc[w + 1:w + k + 1, c % N].max() / start - 1)
    j = pd.Series(jump)
    print("Groesster Anstieg gegen die Short-Seite je Trade: 90 %", f"{j.quantile(.9):+.0%}", "99 %", f"{j.quantile(.99):+.0%}", "max", f"{j.max():+.0%}", "| Trades mit >40 % (Nachschuss noetig):", f"{(j > .4).mean():.0%}")
    print("letzte 15:", [(cols[c % N], "shortHL" if c < N else "shortBin", str(idx[w].date()), int(k), f"{p:+.2%}") for p, w, k, c in list(zip(pnl, when, days, coin))[-15:]])


if __name__ == "__main__":
    main(sys.argv[1])
