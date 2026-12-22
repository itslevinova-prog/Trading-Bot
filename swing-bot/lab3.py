"""Swing lab part 3 (H-048): volatility premium, calendar effects, leveraged trend. Daily data, costs included."""

import sys
import warnings

import numpy as np
import pandas as pd

from data import load

warnings.filterwarnings("ignore")


def runs(pos, ret):
    """Compounded result of every uninterrupted holding period."""
    held = pos != 0
    block = (held != held.shift(1)).cumsum()[held]
    return ((1 + ret[held]).groupby(block).prod() - 1).to_numpy()


def line(name, pos, ret, cost, periods, extra=0.0):
    """pos[t] is decided at the close of t-1 or earlier; ret[t] is the return of day t."""
    pos = pos.reindex(ret.index).fillna(0.0)
    r = pos * ret - pos.diff().abs().fillna(0) * cost - (pos != 0) * extra / 252
    cells = []
    for a, b in periods:
        q, p = r[a:b], pos[a:b]
        if len(q) < 100:
            continue
        c = (1 + q).cumprod()
        t = runs(p, q)
        m = (1 + q).resample("ME").prod() - 1
        active = m[(p != 0).resample("ME").sum() > 0]
        cells.append(f"{(t > 0).mean() if len(t) else 0:.0%} von {len(t)}, Monate+ {(active > 0).mean():.0%}, {(c.iloc[-1] ** (252 / len(q)) - 1) * 100:+.1f}%/J, DD {(1 - c / c.cummax().clip(lower=1)).max():.0%}, S {q.mean() / (q.std() or 1) * 252 ** .5:.2f}")
    print(f"{name:52s} " + " || ".join(cells), flush=True)
    return r


def main(folder):
    d = load(folder)
    vix, vix3 = d["^VIX"].Close, d["^VIX3M"].Close
    vixy = d["VIXY"].Close.pct_change()
    ratio = (vix / vix3).dropna()
    per = (("2011", "2017"), ("2018", "2021"), ("2022", "2026"))
    print("== Volatilitaet verkaufen: Short VIXY mit 30 % des Kapitals (Signal vom Vortag, 3 % Leihgebuehr)")
    w = 0.3
    ones = pd.Series(1.0, index=vixy.index)
    signals = {"immer": ones > 0, "VIX<VIX3M": ratio < 1, "VIX<0,95 VIX3M": ratio < .95, "VIX<0,90 VIX3M": ratio < .9, "VIX<0,85 VIX3M": ratio < .85,
               "VIX<VIX3M und VIX unter 10T-Schnitt": (ratio < 1) & (vix < vix.rolling(10).mean()), "VIX<20": vix < 20, "VIX 15-30 und Contango": (vix > 15) & (vix < 30) & (ratio < .95),
               "nach Spitze: VIX>25 und faellt": (vix > 25) & (vix < vix.rolling(5).mean()), "SPY>SMA200 und Contango": (d["SPY"].Close > d["SPY"].Close.rolling(200).mean()) & (ratio < .95)}
    out = {}
    for k, s in signals.items():
        pos = -w * s.reindex(vixy.index).fillna(False).astype(float).shift(1)
        out[k] = line(k, pos, vixy, 0.001, per, extra=0.03 * w)
        print(" " * 53 + "schlechteste Tage " + ", ".join(f"{i:%Y-%m-%d} {v:.0%}" for i, v in out[k].nsmallest(3).items()))
    print("Long SVXY (heute halber Hebel):")
    sv = d["SVXY"].Close.pct_change()
    for k in ("VIX<VIX3M", "VIX<0,95 VIX3M", "SPY>SMA200 und Contango"):
        line("SVXY " + k, signals[k].reindex(sv.index).fillna(False).astype(float).shift(1), sv, 0.0005, (("2011", "2018-02"), ("2018-03", "2021"), ("2022", "2026")))

    print("\n== Kalender (S&P 500 ab 1950, Nasdaq 100 ab 1985)")
    for name in ("^GSPC", "^NDX"):
        c = d[name].Close["1950":]
        r = c.pct_change()
        idx = r.index
        month = pd.Series(idx.month, index=idx)
        first = month != month.shift(1)
        day = first.groupby(first.cumsum()).cumcount()          # 0 = first trading day
        left = pd.Series(range(len(idx)), index=idx)[::-1].groupby(first.cumsum()[::-1]).cumcount()[::-1]  # 0 = last trading day
        gap = pd.Series(idx, index=idx).diff().shift(-1).dt.days
        holiday = ((gap == 4) & (idx.weekday == 4)) | ((gap == 2) & (idx.weekday < 4)) | ((gap == 5))
        p = (("1950", "1984"), ("1985", "2005"), ("2006", "2015"), ("2016", "2026"))
        sets = {"Monatswechsel -1 bis +3": (left == 0) | (day <= 2), "Monatswechsel -4 bis +2": (left <= 3) | (day <= 1), "Vor Feiertag": holiday,
                "Jahresende 20.12.-5.1.": ((idx.month == 12) & (idx.day >= 20)) | ((idx.month == 1) & (idx.day <= 5)), "Nov-April": pd.Series(np.isin(idx.month, (11, 12, 1, 2, 3, 4)), index=idx),
                "Dienstag nach Minus-Montag": pd.Series(idx.weekday == 1, index=idx) & (r.shift(1) < 0), "Mitte des Monats (Rest)": ~((left <= 3) | (day <= 2))}
        for k, s in sets.items():
            line(f"{name} {k}", pd.Series(np.asarray(s, float), index=idx), r, 0.0002, p)
    print("\n== Nacht und Tag bei ETFs (Eroeffnung/Schluss)")
    for n in ("SPY", "QQQ", "SMH", "IWM", "GLD", "TLT"):
        f = d[n]
        night = f.Open / f.Close.shift(1) - 1
        day_ = f.Close / f.Open - 1
        p = (("2000", "2009"), ("2010", "2017"), ("2018", "2026"))
        for lab, q in (("Nacht", night), ("Tag", day_)):
            q = q.dropna() - 0.0002
            print(f"{n} {lab}: " + " || ".join(f"{(q[a:b] > 0).mean():.0%} Treffer, {q[a:b].mean() * 252 * 100:+.1f}%/J, S {q[a:b].mean() / q[a:b].std() * 252 ** .5:.2f}" for a, b in p))
        up = (f.Close > f.Close.rolling(200).mean()).shift(1).fillna(False)
        weak = ((f.Close - f.Low) / (f.High - f.Low) < .3).shift(1).fillna(False)
        for lab, s in (("Nacht ueber SMA200", up), ("Nacht nach schwachem Schluss", weak), ("beides", up & weak)):
            q = (night - 0.0002)[s].dropna()
            print(f"   {lab}: " + " || ".join(f"{(q[a:b] > 0).mean():.0%} Treffer, {q[a:b].mean() * 1e4:+.1f} Bp je Nacht, t {q[a:b].mean() / q[a:b].std() * len(q[a:b]) ** .5:.1f}" for a, b in p))

    print("\n== Hebel mit Trendfilter auf Nasdaq 100 (synthetisch ab 1986, inkl. Zinsen und Gebuehr)")
    ndx = d["^NDX"].Close
    r = ndx.pct_change()
    rf = (d["^IRX"].Close / 100).reindex(r.index).ffill().fillna(0.03)
    vol = r.rolling(20).std() * 252 ** .5
    p = (("1986", "1999"), ("2000", "2009"), ("2010", "2017"), ("2018", "2026"))
    sma = {n: ndx > ndx.rolling(n).mean() for n in (100, 150, 200, 250)}
    mom = ndx > ndx.shift(252)
    variants = {"immer 1x": 1 + 0 * r, "immer 3x": 3 + 0 * r}
    for n in sma:
        variants[f"3x ueber SMA{n}"] = 3.0 * sma[n]
    variants |= {"3x ueber SMA200 und Vola<25 %": 3.0 * (sma[200] & (vol < .25)), "Vola-Ziel 30 % ueber SMA200 (max 3x)": (0.30 / vol).clip(upper=3) * sma[200],
                 "Vola-Ziel 40 % ueber SMA200 (max 4x)": (0.40 / vol).clip(upper=4) * sma[200], "3x Momentum12M": 3.0 * mom, "2x ueber SMA200": 2.0 * sma[200]}
    for k, lev in variants.items():
        lev = lev.astype(float).shift(1)
        net = lev * r - (lev - 1).clip(lower=0) * (rf + 0.005) / 252 - (lev > 0) * 0.0095 / 252 + (lev == 0) * rf / 252
        line(k, (lev > 0).astype(float), net, 0.0005, p)


if __name__ == "__main__":
    main(sys.argv[1])
