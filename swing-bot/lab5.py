"""Swing lab part 5 (H-048): funding harvest with real spot and perpetual prices (long spot, short perpetual).

Decision at 00:00 UTC with data of finished days, fills at that daily close, funding from the next day on.
Capital: spot is paid in full, the short needs a third of its size as margin, so 1 USD of equity carries 0.75 USD.
"""

import itertools
import warnings

import numpy as np
import pandas as pd
from numba import njit

from crypto_data import build
from lab4 import panel
from spot_data import spot

warnings.filterwarnings("ignore")
YEARS = range(2020, 2027)


@njit(cache=False)
def harvest(S, P, F, signal, ok, enter, leave, places, share, cost, max_premium):
    """Up to `places` coins, each `share` of equity (spot notional). Returns equity curve and trades."""
    T, N = S.shape
    eq = np.ones(T)
    on, size, s0, p0, got, start = np.zeros(N, np.bool_), np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N), np.zeros(N, np.int64)
    pnl = [0.0 for _ in range(0)]
    when = [0 for _ in range(0)]
    days = [0 for _ in range(0)]
    coin = [0 for _ in range(0)]
    for t in range(1, T):
        gain = 0.0
        for i in range(N):
            if on[i]:
                if np.isfinite(S[t, i]) and np.isfinite(P[t, i]):
                    g = size[i] / s0[i] * ((S[t, i] - S[t - 1, i]) - (P[t, i] - P[t - 1, i]) + F[t, i] * P[t - 1, i])
                    gain += g
                    got[i] += g
        eq[t] = eq[t - 1] + gain
        held = 0
        for i in range(N):
            if on[i]:
                gone = not (np.isfinite(S[t, i]) and np.isfinite(P[t, i])) or (t + 1 < T and not (np.isfinite(S[t + 1, i]) and np.isfinite(P[t + 1, i])))
                if gone or not signal[t, i] > leave:
                    c = cost * size[i] * (3.0 if gone else 1.0)
                    eq[t] -= c
                    pnl.append((got[i] - c) / size[i])
                    when.append(int(start[i]))
                    days.append(int(t - start[i]))
                    coin.append(int(i))
                    on[i] = False
                else:
                    held += 1
        if held < places and t + 1 < T:
            order = np.argsort(-np.where(np.isfinite(signal[t]), signal[t], -9.0))
            for i in order:
                if held >= places or not signal[t, i] > enter:
                    break
                if on[i] or not ok[t, i] or not np.isfinite(S[t, i]) or not np.isfinite(P[t, i]) or not np.isfinite(S[t + 1, i]) or not np.isfinite(P[t + 1, i]):
                    continue
                if P[t, i] / S[t, i] - 1 < -max_premium:
                    continue
                on[i], size[i], s0[i], p0[i], start[i] = True, share * eq[t], S[t, i], P[t, i], t
                c = cost * size[i]
                eq[t] -= c
                got[i] = -c
                held += 1
    return eq, np.array(pnl), np.array(when), np.array(days), np.array(coin)


def describe(eq, idx, pnl, when):
    r = eq.pct_change().fillna(0)
    m = (1 + r).resample("ME").prod() - 1
    m = m[m != 0]
    y = " ".join(f"{k % 100}:{((1 + r[str(k)]).prod() - 1) * 100:+.0f}%" for k in YEARS)
    loss = -pnl[pnl < 0].sum()
    return (f"{len(pnl)} Trades, {(pnl > 0).mean():.0%} Treffer, {pnl.mean() * 100:+.2f}% je Trade, schlechtester {pnl.min():+.0%}, PF {pnl[pnl > 0].sum() / loss if loss else 99:.1f} | "
            f"Monate+ {(m > 0).mean():.0%} | {y} | DD {(1 - eq / eq.cummax()).max():.1%} | S {r.mean() / r.std() * 365 ** .5:.1f}")


def main():
    d, s = build("crypto"), spot("crypto")
    C, F, Q, _, _ = panel(d)
    names = [n for n in C.columns if n in s]
    idx = C.index
    S = pd.DataFrame({n: s[n].close.reindex(idx) for n in names})
    SQ = pd.DataFrame({n: s[n].quote.reindex(idx) for n in names}).fillna(0)
    P, F, Q = C[names], F[names], Q[names]
    ratio = P / S
    bad = (ratio.median() > 1.2) | (ratio.median() < 0.8)
    print(len(C.columns), "Perps,", len(names), "mit Binance-Spot, davon anderer Coin/Faktor (raus):", list(bad[bad].index)[:12])
    names = [n for n in names if not bad[n]]
    S, SQ, P, F, Q = S[names], SQ[names], P[names], F[names], Q[names]
    # a relisted or swapped token shows up as a jump between spot and perpetual
    P = P.where((P / S - 1).abs() < 0.25)
    liquid = np.minimum(Q.rolling(14, min_periods=7).mean(), SQ.rolling(14, min_periods=7).mean())
    arr = lambda x: x.to_numpy(float)  # noqa: E731
    print("Durchschnitt Funding je Tag (Top 100 nach Umsatz):", " ".join(f"{y}: {np.nanmean(F.loc[str(y)].where(liquid.rank(axis=1, ascending=False).loc[str(y)] <= 100).to_numpy()) * 100:.3f}%" for y in YEARS))
    rows = []
    for window, enter, leave, places, floor, cost in itertools.product((3, 7, 14), (.0003, .0006, .001, .002), (0.0, .0001, .0003), (5, 10, 20), (1e6, 5e6, 2e7), (.002, .0035)):
        signal = F.rolling(window, min_periods=window).mean()
        eq, pnl, when, days, coin = harvest(arr(S), arr(P), arr(F.fillna(0)), arr(signal), (liquid > floor).to_numpy(), enter, leave, places, .75 / places, cost, .02)
        e = pd.Series(eq, index=idx)
        if len(pnl) < 30:
            continue
        row = dict(window=window, enter=enter, leave=leave, places=places, floor=floor, cost=cost, n=len(pnl), win=(pnl > 0).mean(), avg=pnl.mean(), worst=pnl.min(), days=days.mean(), dd=(1 - e / e.cummax()).max())
        for y in YEARS:
            q = e[str(y)]
            row[f"y{y}"] = q.iloc[-1] / q.iloc[0] - 1
        rows.append(row)
    t = pd.DataFrame(rows)
    ys = [f"y{y}" for y in YEARS]
    print(f"{len(t)} Einstellungen; Mittel je Einstellung: Treffer, Schnitt je Trade, Haltetage, Jahre")
    for col in ("window", "enter", "leave", "places", "floor", "cost"):
        for v, q in t.groupby(col):
            print(f"  {col} {v}: {q.win.mean():.0%} {q.avg.mean() * 100:+.2f}% {q.days.mean():.0f}T | " + " ".join(f"{q[y].mean() * 100:+.1f}" for y in ys) + f" | DD {q.dd.mean():.1%}")
    print("\nAuswahl nur mit 2020-2023, Kosten 0,35 % je Seite, dann 2024-2026")
    q = t[t.cost == .0035].copy()
    q["a"], q["b"] = q[ys[:4]].mean(axis=1), q[ys[4:]].mean(axis=1)
    print("Rangkorrelation", round(q.a.corr(q.b, method="spearman"), 2))
    for _, r in q.sort_values("a", ascending=False).head(12).iterrows():
        print(f"  Fenster{r.window:.0f} rein>{r.enter:.2%} raus<{r.leave:.2%} Plaetze{r.places:.0f} Umsatz>{r.floor / 1e6:.0f}M: {r.win:.0%} von {r.n:.0f}, {r.avg * 100:+.2f}%, schlechtester {r.worst:+.0%}, {r.days:.0f}T | " + " ".join(f"{r[y] * 100:+.0f}" for y in ys) + f" | DD {r.dd:.1%}")
    print("\nBeste 2024-2026 zum Vergleich")
    for _, r in q.sort_values("b", ascending=False).head(6).iterrows():
        print(f"  Fenster{r.window:.0f} rein>{r.enter:.2%} raus<{r.leave:.2%} Plaetze{r.places:.0f} Umsatz>{r.floor / 1e6:.0f}M: {r.win:.0%} von {r.n:.0f}, {r.avg * 100:+.2f}%, {r.days:.0f}T | " + " ".join(f"{r[y] * 100:+.0f}" for y in ys) + f" | DD {r.dd:.1%}")
    print("\nEinzeln: BTC/ETH dauernd")
    for n in ("BTCUSDT", "ETHUSDT"):
        r = ((S[n].diff() - P[n].diff() + F[n] * P[n].shift(1)) / S[n].shift(1) * .75).fillna(0)
        print(n, describe((1 + r).cumprod(), idx, np.array([.01]), None).split("|", 1)[1])
    # crypto momentum with neighbours
    print("\n== Krypto-Momentum je Vola, Nachbarschaft (woechentlich long/short), Kosten 0,10 % je Seite; Sharpe 20-22 / 23-24 / 25-26")
    from lab4 import PER, portfolio
    C, F, Q, _, _ = panel(d)
    ret = C.pct_change(fill_method=None).clip(upper=5)
    rank = Q.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
    age = C.notna().cumsum()
    vol = ret.rolling(30, min_periods=20).std()
    for n, top, cut in itertools.product((14, 21, 30, 45, 60), (30, 50, 100), (.1, .2, .33)):
        cells = []
        for wd in (0, 3):
            f = (C / C.shift(n) - 1) / vol
            z = f.where((rank <= top) & (age > 60) & C.notna()).rank(axis=1, pct=True)
            w = (z > 1 - cut).astype(float).div((z > 1 - cut).sum(axis=1).clip(lower=1), axis=0) * .5 - (z <= cut).astype(float).div((z <= cut).sum(axis=1).clip(lower=1), axis=0) * .5
            w = w.where(pd.Series(idx.weekday == wd, index=idx), np.nan).ffill(limit=7).where(C.notna(), 0)
            r = portfolio(w, ret, F, .001)
            cells.append(" ".join(f"{r[a:b].mean() / r[a:b].std() * 365 ** .5:+.2f}" for a, b in PER) + f" DD {(1 - (1 + r).cumprod() / (1 + r).cumprod().cummax()).max():.0%}")
        print(f"  {n}T Top{top} {cut:.0%}: Montag {cells[0]} | Donnerstag {cells[1]}")


if __name__ == "__main__":
    main()
