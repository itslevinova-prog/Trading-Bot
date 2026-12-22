"""Swing lab part 7 (H-048): dips with laddered buying and leverage, incl. 1987, 2000, 2008 and 2020.

Rule and leverage are chosen on data until 2009 only (draw-down limit), then checked on 2010-2017 and 2018-2026.
Fills at the signal close (the live bot decides minutes before the close); one variant fills a day later.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd
from numba import njit

from data import load
from lab1 import rules

warnings.filterwarnings("ignore")
PERIODS = (("1985", "2009"), ("2010", "2017"), ("2018", "2026"))
ENTRIES = ["RSI2<5", "RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25", "IBS<0.2", "RSI2<10+IBS<0.3", "3 Minustage"]
REGIMES = ["immer", ">SMA200"]
EXITS = ["ueber Vortageshoch", "ueber SMA5", "ueber SMA10", "RSI2>70", "Plustag"]
BASKETS = {"NDX": ["^NDX"], "SPX": ["^GSPC"], "SPX+NDX": ["^GSPC", "^NDX"], "4 US": ["^GSPC", "^NDX", "^DJI", "^RUT"]}


@njit(cache=False)
def ladder(C, entry, exit_, steps, gap, hold, cost, delay):
    """Per asset up to `steps` equal units (1/steps of the asset's share each). A further unit is bought when the close
    is `gap` below the last fill. Returns the daily return and exposure at total share 1 plus the trades."""
    T, K = C.shape
    ret, expo = np.zeros(T), np.zeros(T)
    out = [0.0 for _ in range(0)]
    when = [0 for _ in range(0)]
    low = [0.0 for _ in range(0)]
    share = 1.0 / K / steps
    for k in range(K):
        n, last, start, pnl, worst = 0, 0.0, 0, 0.0, 0.0
        for t in range(1, T):
            if not (np.isfinite(C[t, k]) and np.isfinite(C[t - 1, k])):
                continue
            r = C[t, k] / C[t - 1, k] - 1
            if n:
                ret[t] += n * share * r
                expo[t] += n * share
                pnl += n * r / steps
                worst = min(worst, pnl)
            s = t - delay
            if s < 1:
                continue
            if n:
                if exit_[s, k] or t - start >= hold or t == T - 1:
                    ret[t] -= n * share * cost
                    pnl -= n * cost / steps
                    out.append(pnl)
                    when.append(start)
                    low.append(worst)
                    n = 0
                elif n < steps and C[t, k] < last * (1 - gap):
                    n += 1
                    last = C[t, k]
                    ret[t] -= share * cost
                    pnl -= cost / steps
            elif entry[s, k]:
                n, last, start, pnl, worst = 1, C[t, k], t, -cost / steps, 0.0
                ret[t] -= share * cost
    return ret, expo, np.array(out), np.array(when), np.array(low)


def equity(ret, expo, rf, lev):
    r = lev * ret - np.maximum(lev * expo - 1, 0) * (rf + .015) / 252
    return np.cumprod(1 + np.maximum(r, -1))


def stats(curve, year, a, b, per=252):
    c = curve[(year >= int(a)) & (year <= int(b))]
    if c[-1] <= 1e-9:
        return -1.0, 1.0
    return (c[-1] / c[0]) ** (per / len(c)) - 1, (1 - c / np.maximum.accumulate(c)).max()


def frame_of(data, names, start):
    index = data[names[0]].index
    index = index[index >= start]
    C = pd.DataFrame({n: data[n].Close.reindex(index) for n in names}).ffill(limit=3)
    sig = {n: rules(data[n]) for n in names}
    take = lambda part, key: pd.DataFrame({n: sig[n][part][key].reindex(index) for n in names}).fillna(False).to_numpy(bool)  # noqa: E731
    return index, C.to_numpy(float), take


def grid(data, baskets, start, rf_all, cost, periods, limit, per=252, levels=np.arange(.5, 10.01, .25)):
    rows = []
    for name, names in baskets.items():
        index, C, take = frame_of(data, names, start)
        rf = rf_all.reindex(index, method="ffill").fillna(0).to_numpy()
        year = index.year.to_numpy()
        for e, g, x in itertools.product(ENTRIES, REGIMES, EXITS):
            en, ex = take(0, e) & take(1, g), take(2, x)
            for (steps, gap), hold, delay in itertools.product(((1, 0.), (2, 0.), (2, .02), (4, 0.), (4, .01), (4, .03)), (5, 10, 25), (0, 1)):
                ret, expo, out, when, low = ladder(C, en, ex, steps, gap, hold, cost, delay)
                if len(out) < 40:
                    continue
                best = 0.
                for lev in levels:
                    if stats(equity(ret, expo, rf, lev), year, *periods[0], per)[1] > limit:
                        break
                    best = lev
                if not best:
                    continue
                curve = equity(ret, expo, rf, best)
                row = dict(basket=name, e=e, g=g, x=x, steps=steps, gap=gap, hold=hold, delay=delay, lev=best)
                for k, (a, b) in enumerate(periods):
                    m = (year[when] >= int(a)) & (year[when] <= int(b))
                    row[f"ann{k}"], row[f"dd{k}"] = stats(curve, year, a, b, per)
                    row[f"win{k}"], row[f"n{k}"] = (out[m] > 0).mean() if m.any() else np.nan, m.sum()
                    row[f"avg{k}"] = out[m].mean() if m.any() else np.nan
                    row[f"low{k}"] = low[m].min() if m.any() else np.nan
                rows.append(row)
    return pd.DataFrame(rows)


def show(t, limit, title):
    print(f"\n=== {title}: {len(t)} Einstellungen, Hebel je Regel so, dass der Rueckgang im Suchzeitraum <= {limit:.0%} bleibt")
    print("Rangkorrelation Rendite Suche -> Pruefung 1/2:", round(t.ann0.corr(t.ann1, method="spearman"), 2), round(t.ann0.corr(t.ann2, method="spearman"), 2))
    for col in ("basket", "e", "g", "x", "steps", "gap", "hold", "delay"):
        for v, q in t.groupby(col):
            print(f"  {col} {v}: Treffer {q.win0.mean():.0%}/{q.win1.mean():.0%}/{q.win2.mean():.0%}, Jahr {q.ann0.median() * 100:+.0f}/{q.ann1.median() * 100:+.0f}/{q.ann2.median() * 100:+.0f}%, DD {q.dd0.median():.0%}/{q.dd1.median():.0%}/{q.dd2.median():.0%}, Hebel {q.lev.median():.1f}")
    for delay in (0, 1):
        print(f"Beste im Suchzeitraum mit Treffer >= 70 %, Verzug {delay}")
        for _, r in t[(t.win0 >= .7) & (t.delay == delay)].sort_values("ann0", ascending=False).head(12).iterrows():
            print(f"  {r.basket} {r.e} {r.g} raus {r.x} max{r.hold} Stufen{r.steps}/{r.gap:.0%} Hebel{r.lev:.2f}: " + " || ".join(
                f"{r[f'win{k}']:.0%} von {r[f'n{k}']:.0f}, {r[f'ann{k}'] * 100:+.0f}%/J, DD {r[f'dd{k}']:.0%}" for k in range(3)))


def main(folder):
    data = load(folder)
    rf = data["^IRX"].Close / 100
    for limit in (.35, .5):
        show(grid(data, BASKETS, "1985-01-01", rf, .0002, PERIODS, limit), limit, "US-Indizes")
    s = pd.read_pickle("crypto/perps.pkl")
    first = next(iter(s.values()))
    first = first[0] if isinstance(first, tuple) else first
    print("Felder", list(first.columns))
    coins = {}
    for n in ("BTCUSDT", "ETHUSDT", "BNBUSDT", "XRPUSDT", "SOLUSDT", "DOGEUSDT", "ADAUSDT", "LINKUSDT", "LTCUSDT"):
        f = s[n][0] if isinstance(s[n], tuple) else s[n]
        coins[n] = f.rename(columns=str.capitalize)
    per = (("2020", "2022"), ("2023", "2024"), ("2025", "2026"))
    names = list(coins)
    t = grid(coins, {"BTC": names[:1], "BTC+ETH": names[:2], "9 grosse (heutige Auswahl!)": names}, "2020-01-01", rf * 0 + .08, .0007, per, .5, 365)
    show(t, .5, "Krypto-Ruecksetzer")


if __name__ == "__main__":
    main(sys.argv[1])
