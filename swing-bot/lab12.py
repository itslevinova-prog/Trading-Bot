"""Swing lab part 12 (H-048): can the bot fill it, and which honest mix earns most?

A) Nasdaq minutes: the signal uses the official 16:00 close, the fill is minutes later (as the live bot does it).
B) Mixes with real capital use (sum of margin and paid spot <= 100 % of the account), chosen on 2020-07..2023,
   checked on 2024..2026, next to simple fixed mixes. Leverage is limited by the 1987 day as stress.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

import sleeves as sl
from crypto_data import build
from data import load
from lab1 import rules
from lab4 import panel
from lab7 import ladder
from lab9 import bootstrap, hl_panel, years
from lab11 import dips, month_turn, nights

warnings.filterwarnings("ignore")


def minutes(path="history/usatechidxusd.csv.gz"):
    f = pd.read_csv(path, header=None, names=["t", "o", "h", "l", "c", "v"])
    f.index = pd.to_datetime(f.t, unit="s", utc=True).dt.tz_convert("America/New_York")
    f["day"], f["m"] = f.index.date, f.index.hour * 60 + f.index.minute
    return f


def part_a(data):
    f = minutes()
    print("Minuten je Stunde (New York), Anteil Tage mit Daten:", {int(h): round(v, 2) for h, v in (f.groupby([f.m // 60, "day"]).size().groupby(level=0).size() / f.day.nunique()).items()})
    at = lambda a, b, col: f[(f.m >= a) & (f.m < b)].groupby("day")[col]  # noqa: E731
    rth = f[(f.m >= 570) & (f.m < 960)].groupby("day").agg(Open=("o", "first"), High=("h", "max"), Low=("l", "min"), Close=("c", "last"), n=("c", "size"))
    rth = rth[rth.n > 300]
    rth.index = pd.to_datetime(rth.index)
    px = {"15:45": at(945, 950, "o").first(), "15:55": at(955, 960, "o").first(), "16:05": at(965, 974, "o").first(), "16:10": at(970, 975, "o").first(), "18:05": at(1085, 1100, "o").first(), "9:31": at(571, 580, "o").first()}
    px = {k: v.set_axis(pd.to_datetime(v.index)).reindex(rth.index) for k, v in px.items()}
    print("Tage", len(rth), "| Kurs 16:05 vorhanden", f"{px['16:05'].notna().mean():.0%}", "18:05", f"{px['18:05'].notna().mean():.0%}")
    entry, regime, exits = rules(rth)
    for k in ("Schluss", "15:45", "15:55", "16:05", "16:10", "18:05"):
        p = rth.Close if k == "Schluss" else px[k].fillna(rth.Close)
        runs, wins, avg = [], [], []
        for e, g, x in itertools.product(("RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25", "RSI2<10+IBS<0.3"), ("immer", ">SMA200"), ("ueber Vortageshoch", "ueber SMA5", "RSI2>70")):
            ret, _, out, _, _ = ladder(p.to_numpy(float)[:, None], (entry[e] & regime[g]).to_numpy()[:, None], exits[x].to_numpy()[:, None], 4, .01, 10, .0002, 0)
            runs.append(ret); wins.append((out > 0).mean()); avg.append(out.mean())
        r = pd.Series(np.mean(runs, 0), rth.index)
        ibs = (rth.Close - rth.Low) / (rth.High - rth.Low)
        on = ((rth.Close > rth.Close.rolling(200).mean()) & (ibs < .3)).shift(1, fill_value=False)
        n = (px["9:31"] / p.shift(1) - 1 - .0002).where(on & (p.index.to_series().diff().dt.days <= 5)).dropna()
        print(f"  Kauf/Verkauf um {k:8s} Dips NDX: Treffer {np.mean(wins):.0%}, {(1 + r).prod() ** (252 / len(r)) - 1:+.1%}/J, S {r.mean() / r.std() * 252 ** .5:.2f} | Nacht: {len(n)} Naechte, Treffer {(n > 0).mean():.0%}, {n.mean() * 1e4:+.1f} bp, t {n.mean() / n.std() * len(n) ** .5:.1f}")


def show(name, r, margin):
    c, m = (1 + r).cumprod(), (1 + r).resample("ME").prod() - 1
    print(f"{name} Kapital {margin:.0%} | {years(r)} | {c.iloc[-1] ** (365 / len(r)) - 1:+.0%}/J, S {r.mean() / r.std() * 365 ** .5:.2f}, DD {(1 - c / c.cummax()).max():.0%}, Monate+ {(m > 0).mean():.0%}, schlechtester Monat {m.min():+.0%}\n      {bootstrap(r)}", flush=True)


def main(folder):
    data = load(folder)
    part_a(data)
    C, F, Q, H, L = panel(build("crypto"))
    ret = C.pct_change(fill_method=None).clip(upper=5)
    hC, hF, hQ, hH, hL = hl_panel()
    hret = hC.pct_change(fill_method=None).clip(upper=5)
    idx = pd.date_range("2020-07-01", "2026-11-30")
    g = lambda r: r[~r.index.duplicated()].reindex(idx).fillna(0)  # noqa: E731
    X = pd.DataFrame({"Dips": g(dips(data, ["SPY", "QQQ", "DIA", "IWM"])[0]), "Nacht": g(nights(data)[0]), "Monat": g(month_turn(data)[0]), "Momentum": g(sl.crypto_momentum(C, F, Q, ret)[0]),
                      "KDips": g(sl.crypto_dips(C, F, Q, H, L)[0]), "Funding": g(sl.funding(C, F)[0]), "Claude": g(sl.intraday())})
    X.loc["2023-08":, "Momentum"] = sl.crypto_momentum(hC, hF, hQ, hret)[0].reindex(idx)["2023-08":].fillna(0)
    X.loc["2023-08":, "KDips"] = sl.crypto_dips(hC, hF, hQ, hH, hL)[0].reindex(idx)["2023-08":].fillna(0)
    print("\nBausteine 1x:", {c: f"{X[c].mean() * 365:+.1%}/J S {X[c].mean() / X[c].std() * 365 ** .5:.2f}" for c in X})
    print(X.resample("W").sum().corr().round(2).to_string())
    need = np.array([.10, .10, .10, .34, .34, 1., .10])
    shock = np.array([.0, .20, .20, 0, 0, 0, 0])  # exposure can be full on a crash day

    print("\n== Feste Mischungen (Dips, Nacht, Monat, Momentum, KDips, Funding, Claude)")
    for mix in ((3, 0, 0, 0, 0, .7, 0), (4, 0, 0, 0, 0, .6, 0), (3, 2, 0, 0, 0, .5, 0), (3, 2, 0, 0, 0, .4, 2), (3, 2, 1, .5, 0, .2, 2), (3, 2, 0, 1, 0, .1, 2), (4, 3, 0, .5, .25, .1, 2), (4, 3, 1, .5, 0, 0, 3), (5, 3, 0, .7, 0, 0, 2)):
        w = np.array(mix, float)
        show(str(mix), X @ w - max(w[:3].sum() * .2 - .4, 0) * .05 / 365, float(need @ w))

    print("\n== Suche: alle Mischungen mit Kapital <= 100 %, Hebel US <= 5 zusammen; Ziel hoechste Rendite 2020-07..2023 bei Einbruch <= 25 %")
    grid = np.array([m for m in itertools.product((0, 1, 2, 3, 4), (0, 1, 2, 3), (0, 1), (0, .25, .5, 1), (0, .25, .5), (0, .2, .4, .6, .8), (0, 1, 2, 3)) if m[0] + m[1] <= 6 and np.dot(need, m) <= 1.0 and sum(m) > 0], float)
    V = X.to_numpy()
    cut = (idx < "2024").sum()
    out = []
    for w in grid:
        r = V @ w
        c = np.cumprod(1 + r)
        a = c[:cut]
        dd0 = (1 - a / np.maximum.accumulate(a)).max()
        b = c[cut:] / c[cut - 1]
        dd1 = (1 - b / np.maximum.accumulate(b)).max()
        out.append((a[-1] ** (365 / cut) - 1, dd0, b[-1] ** (365 / len(b)) - 1, dd1, r[:cut].mean() / r[:cut].std() * 365 ** .5, r[cut:].mean() / r[cut:].std() * 365 ** .5))
    t = pd.DataFrame(out, columns=["ann0", "dd0", "ann1", "dd1", "s0", "s1"])
    print(len(t), "Mischungen, im Plus 2024-26", f"{(t.ann1 > 0).mean():.0%}", "Rangkorrelation Rendite", round(t.ann0.corr(t.ann1, method="spearman"), 2), "Median 24-26", f"{t.ann1.median():+.0%}")
    for limit in (.15, .25, .35):
        q = t[t.dd0 <= limit].sort_values("ann0", ascending=False).head(5)
        print(f"Einbruch <= {limit:.0%} in der Suche:")
        for i, r in q.iterrows():
            print(f"  {grid[i].tolist()} Suche {r.ann0:+.0%} DD {r.dd0:.0%} -> Pruefung 2024-26 {r.ann1:+.0%} DD {r.dd1:.0%}, S {r.s0:.1f}->{r.s1:.1f}")


if __name__ == "__main__":
    main(sys.argv[1])
