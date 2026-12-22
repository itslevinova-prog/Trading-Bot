"""Swing lab part 8 (H-048): all building blocks, their correlation, and portfolios with a volatility target."""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

from sleeves import all_sleeves

warnings.filterwarnings("ignore")
PER = (("2020-07", "2022"), ("2023", "2024"), ("2025", "2026"))


def line(name, r, per=365, extra=""):
    parts = []
    for a, b in PER:
        q = r[a:b]
        c = (1 + q).cumprod()
        parts.append(f"{(c.iloc[-1] ** (per / len(q)) - 1) * 100:+.0f}% S{q.mean() / (q.std() or 1) * per ** .5:+.2f}")
    q = r["2020-07":]
    c = (1 + q).cumprod()
    w, m = (1 + q).resample("W").prod() - 1, (1 + q).resample("ME").prod() - 1
    print(f"{name:34s} {' | '.join(parts)} || gesamt {(c.iloc[-1] ** (per / len(q)) - 1) * 100:+.0f}%/J, S {q.mean() / q.std() * per ** .5:.2f}, DD {(1 - c / c.cummax()).max():.0%}, "
          f"Wochen+ {(w > 0).mean():.0%}, Monate+ {(m > 0).mean():.0%}, schlechtester Monat {m.min():+.0%}{extra}", flush=True)


def scaled(x, target, window=60, cap=6.):
    """Each block to the same past volatility, using only days before the trade."""
    vol = x.ewm(halflife=window, min_periods=40).std() * 365 ** .5
    return x * (target / vol).clip(upper=cap).shift(1).fillna(0), (target / vol).clip(upper=cap).shift(1)


def combine(X, names, target, caps, cap=3.):
    s = pd.concat({n: scaled(X[n], .10, cap=caps.get(n, 6.))[0] for n in names}, axis=1)
    p = s.mean(axis=1)
    vol = p.ewm(halflife=60, min_periods=40).std() * 365 ** .5
    k = (target / vol).clip(upper=cap * len(names) / 2).shift(1).fillna(0)
    return p * k


def main(folder):
    sleeves, note = all_sleeves(folder)
    print("Treffer je Trade:", {k: f"{v:.0%}" for k, v in note.items()})
    for n in ("US-Ruecksetzer", "US-Nacht", "US-Trend", "Claude Regel"):
        if n in sleeves:
            r = sleeves[n]
            r = r[r.index.year < 2027]
            print(n, "Sharpe je 5 Jahre:", " ".join(f"{y}:{q.mean() / q.std() * 252 ** .5:+.2f}" for y, q in r.groupby(r.index.year // 5 * 5) if q.std() > 0))
    idx = pd.date_range("2020-01-01", "2026-11-30")
    X = pd.concat({k: v[~v.index.duplicated()].reindex(idx).fillna(0) for k, v in sleeves.items()}, axis=1)
    X.to_pickle("daily/sleeves.pkl")
    print("\n== Bausteine einzeln, ohne Hebel")
    for n in X:
        line(n, X[n])
    print("\n== Korrelation (Wochen)")
    print(((1 + X).resample("W").prod() - 1)["2020-07":].corr().round(2).to_string())
    caps = {"Funding": 2.0}
    print("\n== Kombinationen, gleiches Risiko je Baustein, Ziel-Schwankung 20 % pro Jahr")
    names = list(X)
    rows = []
    for k in range(2, len(names) + 1):
        for c in itertools.combinations(names, k):
            r = combine(X, c, .20, caps)["2020-07":]
            m = (1 + r).resample("ME").prod() - 1
            sh = [r[a:b].mean() / r[a:b].std() * 365 ** .5 for a, b in PER]
            rows.append((c, r.mean() / r.std() * 365 ** .5, *sh, (m > 0).mean()))
    t = pd.DataFrame(rows, columns=["c", "s", "s0", "s1", "s2", "m"])
    print(len(t), "Kombinationen; Mittel der Sharpe nach Anzahl Bausteine", t.groupby(t.c.map(len))[["s", "s0", "s1", "s2", "m"]].mean().round(2).to_string())
    for n in names:
        q = t.c.map(lambda c: n in c)
        print(f"  mit {n:24s} S {t[q].s.mean():.2f} ohne {t[~q].s.mean():.2f}")
    for title, key in (("gewaehlt 2020-24", (t.s0 + t.s1) / 2), ("alle Jahre", t.s)):
        print("Beste,", title)
        for i in key.sort_values(ascending=False).head(8).index:
            line(" ", combine(X, t.c[i], .20, caps), extra=" " + ", ".join(t.c[i]))
    print("\n== Alle Bausteine, verschiedene Ziel-Schwankung")
    for target in (.1, .2, .3, .4, .6, .8):
        line(f"Ziel {target:.0%}", combine(X, names, target, caps, 8.))


if __name__ == "__main__":
    main(sys.argv[1])
