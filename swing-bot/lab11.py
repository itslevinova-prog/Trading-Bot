"""Swing lab part 11 (H-048): the American core over 25 years - dips, weak-close nights, turn of the month.

Everything is averaged over neighbouring settings. Position sizes use past volatility only. Yahoo daily bars.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

import sleeves as sl
from data import load
from lab1 import rules
from lab7 import ladder
from lab9 import bootstrap, years

warnings.filterwarnings("ignore")
SETS = {"4 US-Indizes": ["SPY", "QQQ", "DIA", "IWM"], "SPY+QQQ": ["SPY", "QQQ"], "+Sektoren": ["SPY", "QQQ", "DIA", "IWM", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH"],
        "Gold Bonds": ["GLD", "TLT", "IEF", "HYG"], "Welt": ["EEM", "EFA", "EWJ", "EWG", "FXI", "EWZ"]}


def dips(data, names, delay=0, cost=.0002, steps=4, detail=False):
    index = data["SPY"].index
    C = pd.DataFrame({n: data[n].Close.reindex(index) for n in names})
    sig = {n: rules(data[n]) for n in names}
    take = lambda part, key: pd.DataFrame({n: sig[n][part][key].reindex(index) for n in names}).fillna(False).to_numpy(bool)  # noqa: E731
    runs, expo, wins, count = [], [], [], []
    for e, g, x in itertools.product(("RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25", "RSI2<10+IBS<0.3"), ("immer", ">SMA200"), ("ueber Vortageshoch", "ueber SMA5", "RSI2>70")):
        ret, ex, out, when, _ = ladder(C.to_numpy(float), take(0, e) & take(1, g), take(2, x), steps, .01, 10, cost, delay)
        runs.append(ret)
        expo.append(ex)
        late = index.year.to_numpy()[when] >= 2018
        wins.append(((out > 0).mean(), (out[late] > 0).mean()))
        count.append(len(out) / (len(index) / 252))
    return pd.Series(np.mean(runs, 0), index), pd.Series(np.mean(expo, 0), index), np.mean(wins, 0), np.mean(count)


def nights(data, names=("SPY", "QQQ", "IWM", "DIA"), cost=.0001):
    out, hits = [], []
    for n, limit, ma in itertools.product(names, (.2, .3, .4), (100, 200)):
        f = data[n]
        ibs = (f.Close - f.Low) / (f.High - f.Low)
        on = ((f.Close > f.Close.rolling(ma).mean()) & (ibs < limit)).shift(1, fill_value=False)
        r = (f.Open / f.Close.shift(1) - 1 - 2 * cost).where(on)
        hits.append([(r[a:b].dropna() > 0).mean() for a, b in (("2000", "2009"), ("2010", "2017"), ("2018", "2026"))])
        out.append(r.fillna(0))
    return pd.concat(out, axis=1).reindex(data["SPY"].index).fillna(0).mean(axis=1), np.mean(hits, 0)


def month_turn(data, names=("SPY", "QQQ", "IWM", "DIA"), cost=.0002):
    index = data["SPY"].index
    month = pd.Series(index.to_period("M"), index)
    first = pd.Series(np.arange(len(index)), index).groupby(month.values).transform(lambda v: v - v.iloc[0]) + 1
    last = pd.Series(np.arange(len(index)), index).groupby(month.values).transform(lambda v: v.iloc[-1] - v)
    out, hits = [], []
    r = pd.concat([data[n].Close.reindex(index).pct_change() for n in names], axis=1).mean(axis=1).fillna(0)
    for before, after in ((1, 2), (1, 3), (2, 3), (3, 3), (4, 3)):
        on = (last < before) | (first <= after)
        on.iloc[-5:] = False
        change = on.astype(int).diff().abs().fillna(0)
        x = r.where(on, 0) - change * cost
        out.append(x)
        block = (on != on.shift()).cumsum()
        t = (1 + x[on]).groupby(block[on]).prod() - 1
        hits.append([(t[t.index.map(lambda k: str(a) <= str(block[block == k].index[0].year) <= str(b))] > 0).mean() for a, b in ((2000, 2009), (2010, 2017), (2018, 2026))])
    return pd.concat(out, axis=1).mean(axis=1), np.mean(hits, 0)


def report(name, r):
    r = r["2000":]
    cells = []
    for a, b in (("2000", "2004"), ("2005", "2009"), ("2010", "2014"), ("2015", "2019"), ("2020", "2023"), ("2024", "2026")):
        q = r[a:b]
        cells.append(f"{((1 + q).prod() ** (252 / len(q)) - 1) * 100:+.0f}%/{q.mean() / (q.std() or 1) * 252 ** .5:+.1f}")
    c, m = (1 + r).cumprod(), (1 + r).resample("ME").prod() - 1
    y = (1 + r).resample("YE").prod() - 1
    print(f"{name:34s} {' '.join(cells)} || {(c.iloc[-1] ** (252 / len(r)) - 1) * 100:+.1f}%/J S {r.mean() / r.std() * 252 ** .5:.2f} DD {(1 - c / c.cummax()).max():.0%} Monate+ {(m > 0).mean():.0%} Jahre+ {(y > 0).mean():.0%} schlechtester Tag {r.min():.1%} Monat {m.min():.1%}", flush=True)


def main(folder):
    data = load(folder)
    blocks = {}
    for label, names in SETS.items():
        r, ex, w, n = dips(data, [x for x in names if x in data])
        blocks[label] = r
        report(f"Dips {label}", r)
        print(f"      Treffer {w[0]:.0%} (ab 2018 {w[1]:.0%}), {n:.0f} Trades/Jahr, Einsatz im Schnitt {ex['2000':].mean():.0%}, max {ex.max():.0%}; 1 Tag spaeter Treffer {dips(data, [x for x in names if x in data], 1)[2][0]:.0%}")
    for steps in (1, 2):
        r, ex, w, n = dips(data, SETS["4 US-Indizes"], steps=steps)
        report(f"Dips 4 US, Stufen {steps}", r)
        print(f"      Treffer {w[0]:.0%}/{w[1]:.0%}, Einsatz {ex['2000':].mean():.0%}")
    blocks["Nacht"], hits = nights(data)
    report("Nacht nach schwachem Schluss", blocks["Nacht"])
    print("      Treffer 00-09/10-17/18-26", [f"{h:.0%}" for h in hits])
    blocks["Monat"], hits = month_turn(data)
    report("Monatswechsel", blocks["Monat"])
    print("      Treffer 00-09/10-17/18-26", [f"{h:.0%}" for h in hits])
    X = pd.DataFrame(blocks)["2000":].fillna(0)
    print(X.resample("ME").sum().corr().round(2).to_string())
    X.to_pickle("daily/us_blocks.pkl")
    print("\n== US-Kern: feste Vielfache des Kontos (4-US-Dips, Nacht, Monatswechsel)")
    for d, n, m in ((1, 1, 1), (3, 0, 0), (3, 2, 0), (3, 2, 1), (4, 3, 1), (5, 4, 1), (5, 4, 2), (6, 5, 2), (8, 6, 2)):
        r = d * X["4 US-Indizes"] + n * X["Nacht"] + m * X["Monat"] - max(d * .2 + m * .2 - .5, 0) * .05 / 252
        report(f"Dips x{d} Nacht x{n} Monat x{m}", r)
        print("      ", years(r["2015":]), "|", bootstrap(r, 252))


if __name__ == "__main__":
    main(sys.argv[1])
