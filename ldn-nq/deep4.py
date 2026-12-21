"""Deep lab part 4: honest choice of better claude settings and a night position as a second leg.

Settings are chosen by the average of a whole neighbourhood of settings (a plateau, not a peak),
using only years before the test year. The night leg holds NQ long from 16:00 to 09:30 New York
time while the last close is above its 200-day average; futures financing is deducted.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

from deep_core import INDICES, NQ, Market, allow_trend, noise, run, show, stats

warnings.filterwarnings("ignore")
# approximate yearly short-term US rate minus index dividend yield: what a long future costs per year
CARRY = {2012: -.012, 2013: -.011, 2014: -.011, 2015: -.009, 2016: -.007, 2017: -.001, 2018: .009, 2019: .012, 2020: -.004,
         2021: -.006, 2022: .009, 2023: .043, 2024: .045, 2025: .035, 2026: .032}
LOOK, MULT, STEP = (10, 14, 20, 30, 45, 60, 90), (0.8, 1.0, 1.25, 1.5, 1.75), (15, 30, 60)
EXIT, STOP = ("both", "vwap", "band"), (0.25, 0.35, 0.5, 0.75)
PERIODS = ((2012, 2018), (2019, 2022), (2023, 2026))


def cells(m, r):
    return " | ".join(f"{(s := stats(r[(m.years >= a) & (m.years <= b)]))['sharpe']:+.2f} {s['sum']:+4.0f}R" for a, b in PERIODS)


def yearly(m, r):
    return " ".join(f"{str(y)[2:]}:{r[m.years == y].sum():+.0f}" for y in np.unique(m.years))


def night(m, rule):
    """Net R per day of holding from yesterday's close to today's open."""
    gain = np.concatenate([[0], m.open[1:] - m.last[:-1]])
    dates = pd.to_datetime(m.days)
    span = np.concatenate([[1], (dates[1:] - dates[:-1]).days])
    carry = np.array([CARRY[y] for y in m.years]) / 365 * span * m.prev
    cost = 2 * m.cost / 1e4 * m.prev
    with np.errstate(all="ignore"):
        r = np.where((m.unit > 0) & rule & (span <= 5), (gain - np.nan_to_num(carry) - cost) / m.unit, 0)
    return np.nan_to_num(r)


def sharpe(r, mask):
    part = r[..., mask]
    return part.mean(-1) / np.maximum(part.std(-1, ddof=1), 1e-9) * np.sqrt(252)


def smooth(grid):
    """Mean over the neighbouring settings in look-back, threshold and stop."""
    total, count = np.zeros_like(grid), np.zeros_like(grid)
    for a, b, c in itertools.product((-1, 0, 1), repeat=3):
        for i, j, s in itertools.product(range(grid.shape[0]), range(grid.shape[1]), range(grid.shape[4])):
            if 0 <= i + a < grid.shape[0] and 0 <= j + b < grid.shape[1] and 0 <= s + c < grid.shape[4]:
                total[i, j, :, :, s] += grid[i + a, j + b, :, :, s + c]
                count[i, j, :, :, s] += 1
    return total / count


def account(m, legs, first, start=25_000.0, share=0.01):
    """Whole MNQ contracts: 1 % of the account per average daily move, at least one contract up to 3 %."""
    equity, peak, dd, worst, curve = start, start, 0.0, 0.0, []
    for d in np.where(m.years >= first)[0]:
        dollars = m.unit[d] * 2
        if not dollars > 0:
            continue
        q = 0 if dollars > 0.03 * equity else min(20, max(1, int(share * equity / dollars)))
        day = sum(leg[d] for leg in legs) * dollars * q
        equity += day
        worst = min(worst, day)
        peak = max(peak, equity)
        dd = max(dd, 1 - equity / peak)
        curve.append(equity)
    years = len(curve) / 251
    return f"{equity / start - 1:+7.0%} ({(max(equity, 1) / start) ** (1 / years) - 1:+.1%}/Jahr) Rueckgang {dd:.1%} schlechtester Tag {worst:+,.0f} USD"


def main(folder):
    m = Market(NQ, folder)
    base, base_n = run(m, noise(m))
    shape = (len(LOOK), len(MULT), len(STEP), len(EXIT), len(STOP))
    variants = {}
    for side in ("beide", "nur Long", "Trend50", "Trend200"):
        allow = {"beide": None, "nur Long": np.full(m.D, 1, np.int64)}.get(side) if side in ("beide", "nur Long") \
            else allow_trend(m.trend(int(side[5:])))
        R = np.zeros(shape + (m.D,), np.float32)
        for idx in np.ndindex(*shape):
            i, j, k, e, s = idx
            R[idx] = run(m, noise(m, LOOK[i], MULT[j], STEP[k], EXIT[e]), allow, stop=STOP[s])[0]
        variants[side] = R
        print(f"{side:9s} {np.prod(shape)} Einstellungen: im Plus 12-18 {(R[..., m.years <= 2018].sum(-1) > 0).mean():.0%}, "
              f"19-22 {(R[..., (m.years > 2018) & (m.years <= 2022)].sum(-1) > 0).mean():.0%}, 23-26 {(R[..., m.years > 2022].sum(-1) > 0).mean():.0%}; "
              f"mittlere Sharpe {sharpe(R, m.years <= 2018).mean():+.2f} {sharpe(R, (m.years > 2018) & (m.years <= 2022)).mean():+.2f} {sharpe(R, m.years > 2022).mean():+.2f}", flush=True)

    def text(idx):
        i, j, k, e, s = idx
        return f"Tage{LOOK[i]} x{MULT[j]} alle{STEP[k]} raus={EXIT[e]} Stop{STOP[s]}"

    print("\n== Marginal: mittlere Sharpe je Einstellung (beide Richtungen) 12-18 | 19-22 | 23-26")
    R = variants["beide"]
    for axis, (title, values) in enumerate((("Tage", LOOK), ("Schwelle", MULT), ("Takt", STEP), ("Ausstieg", EXIT), ("Stop", STOP))):
        for v, value in enumerate(values):
            part = np.take(R, v, axis)
            print(f"{title} {value}: " + " ".join(f"{sharpe(part, (m.years >= a) & (m.years <= b)).mean():+.2f}" for a, b in PERIODS))

    print("\n== Vorwaerts-Test der Auswahl nach Plateau, 2015-2026 (jedes Jahr nur mit Vorjahren)")
    test = m.years >= 2015
    forward = {}
    for side, R in variants.items():
        for window in (4, 99):
            r, picks = np.zeros(m.D), []
            for y in range(2015, 2027):
                past = (m.years < y) & (m.years >= y - window)
                grid = smooth(sharpe(R, past))
                idx = np.unravel_index(grid.argmax(), shape)
                r[m.years == y] = R[idx][m.years == y]
                picks.append(text(idx))
            forward[(side, window)] = r
            print(f"{side:9s} Fenster {window if window < 99 else 'alle'}: {show(r[test])} | {yearly(m, r * test)}")
            if window == 99:
                print("     gewaehlt: " + "; ".join(picks[-4:]))
    print(f"claude fix:            {show(base[test])}")
    print("\n== Wahl mit allen Daten bis heute (das waere live)")
    for side, R in variants.items():
        for window in (4, 99):
            grid = smooth(sharpe(R, m.years >= 2027 - window))
            idx = np.unravel_index(grid.argmax(), shape)
            print(f"{side:9s} Fenster {window if window < 99 else 'alle'}: {text(idx)} | {cells(m, R[idx])} | t={stats(R[idx])['t']:.2f} DD={stats(R[idx])['dd']:.1f}R")

    print("\n== Nacht-Position nach Finanzierung und Kosten")
    sma = {n: m.trend(n) > 0 for n in (50, 100, 200)}
    prev_range = np.concatenate([[0.5], ((m.last - m.L.min(1)) / (m.H.max(1) - m.L.min(1)))[:-1]])
    rules = {"immer": np.ones(m.D, bool), "ueber SMA50": sma[50], "ueber SMA100": sma[100], "ueber SMA200": sma[200],
             "ueber SMA200, Schluss schwach (<0,3)": sma[200] & (prev_range < 0.3), "ueber SMA200, Schluss nicht schwach": sma[200] & (prev_range >= 0.3),
             "unter SMA200": ~sma[200] & (m.trend(200) != 0)}
    nights = {k: night(m, v) for k, v in rules.items()}
    for k, r in nights.items():
        print(f"{k:38s} {cells(m, r)} | t={stats(r)['t']:+.2f} DD={stats(r)['dd']:.1f}R schlechteste Nacht {r.min():+.1f}R | {yearly(m, r)}")
    for name in INDICES[1:3]:
        o = Market(name, folder)
        print(f"  {name} ueber SMA200: {cells(o, night(o, o.trend(200) > 0))}")

    print("\n== Zusammen (Tag + Nacht, nie gleichzeitig)")
    N = nights["ueber SMA200"]
    combos = {"claude": [base], "Nacht": [N], "claude + Nacht": [base, N],
              "Vorwaerts beide(alle) + Nacht": [forward[("beide", 99)], N], "Vorwaerts Long(alle) + Nacht": [forward[("nur Long", 99)], N],
              "Vorwaerts Trend200(alle) + Nacht": [forward[("Trend200", 99)], N]}
    print(f"Gleichlauf claude/Nacht {np.corrcoef(base, N)[0, 1]:+.2f}")
    for k, legs in combos.items():
        r = sum(legs)
        print(f"{k:34s} 2015-26: {show(r[test])} | {cells(m, r)} | {yearly(m, r)}")
        for first in (2015, 2021):
            print(f"      Konto 25'000 ab {first}: {account(m, legs, first)}")
    print("\n== Zum Vergleich: Nasdaq halten mit gleicher Rechnung")
    hold = np.nan_to_num(np.concatenate([[0], np.diff(m.last)]) / m.unit)
    print(f"{show(hold[test])} | {cells(m, hold)}; 1:1 halten 2015-26 {m.last[-1] / m.last[test][0] - 1:+.0%}, 2021-26 {m.last[-1] / m.last[m.years >= 2021][0] - 1:+.0%}")

    print("\n== Echte NQ-Futures (Yahoo, Stundenkerzen, letzte 2 Jahre): Nacht 16:00 bis 09:30")
    try:
        import yfinance as yf
        h = yf.download("NQ=F", interval="60m", period="729d", auto_adjust=False, prepost=True, progress=False, threads=False)
        if isinstance(h.columns, pd.MultiIndex):
            h.columns = h.columns.get_level_values(0)
        h.index = h.index.tz_convert("America/New_York")
        close = h[(h.index.hour == 15) & (h.index.weekday < 5)]["Close"]
        early = h[(h.index.hour == 9) & (h.index.weekday < 5)]["Open"]  # 09:00, the hourly bars have no 09:30
        close.index, early.index = close.index.strftime("%Y-%m-%d"), early.index.strftime("%Y-%m-%d")
        frame = pd.DataFrame({"close": close, "early": early})
        frame["prev"] = frame.close.ffill().shift(1)
        day = pd.to_datetime(frame.index)
        roll = ((day.month % 3 == 0) & (day.day >= 11) & (day.day <= 22))
        idx = pd.DataFrame({"iprev": m.prev, "iopen": m.open}, index=m.days)
        both = frame.join(idx, how="inner").dropna()
        roll = roll[np.isin(frame.index, both.index)]
        fut, ind = (both.early / both.prev - 1) * 1e4, (both.iopen / both.iprev - 1) * 1e4
        print(f"{len(both)} Naechte, ohne Rollwochen {(~roll).sum()}: Futures bis 09:00 {fut[~roll].mean():+.2f} Bp/Nacht, Index bis 09:30 {ind[~roll].mean():+.2f} Bp/Nacht, "
              f"Gleichlauf {np.corrcoef(fut[~roll], ind[~roll])[0, 1]:.2f}; mit Rollwochen {fut.mean():+.2f} / {ind.mean():+.2f}")
    except Exception as error:  # noqa: BLE001
        print("Yahoo nicht verfuegbar:", error)


if __name__ == "__main__":
    main(sys.argv[1])
