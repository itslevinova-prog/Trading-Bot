"""Swing lab part 2 (H-048): turning the dip rule into money - many ETFs, slots, leverage, real leveraged ETFs."""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd
from numba import njit

from data import load
from lab1 import rules

warnings.filterwarnings("ignore")
US = ["SPY", "QQQ", "IWM", "DIA", "MDY"]
SECTORS = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IBB", "XBI", "KRE", "ITB", "VNQ"]
WORLD = ["EEM", "EFA", "EWJ", "EWG", "EWZ", "FXI"]
UNIVERSES = {"SPY+QQQ": ["SPY", "QQQ"], "US-Indizes": US, "US+Sektoren": US + SECTORS, "alles": US + SECTORS + WORLD}
PERIODS = (("2000", "2009"), ("2010", "2017"), ("2018", "2026"))


@njit(cache=False)
def book(O, C, entry, exit_, score, slots, weight, max_hold, stop, cost, rf, at_open):
    """Portfolio of up to `slots` positions, each `weight` of equity at entry. Signals from the close of day t are
    filled at the open of t+1 (at_open) or at the same close. Financing above 100 % and interest on nothing."""
    T, K = C.shape
    cash, curve = 1.0, np.ones(T)
    units, base, since = np.zeros(K), np.zeros(K), np.zeros(K, np.int64)
    rets, when, which = [], [], []
    for t in range(1, T):
        fills = [t - 1] if at_open else [t]
        if not at_open:
            pass
        price_in = O if at_open else C
        s = fills[0]
        held = 0
        for k in range(K):
            if units[k] > 0:
                c_now = C[s, k]
                if np.isfinite(price_in[t, k]) and (exit_[s, k] or t - since[k] >= max_hold or c_now / base[k] - 1 <= -stop):
                    if t > since[k]:
                        p = price_in[t, k]
                        cash += units[k] * p * (1 - cost)
                        rets.append(p / base[k] * (1 - cost) ** 2 - 1)
                        when.append(since[k])
                        which.append(k)
                        units[k] = 0
                        continue
                held += 1
        if held < slots:
            equity = cash
            for k in range(K):
                if units[k] > 0:
                    equity += units[k] * (price_in[t, k] if np.isfinite(price_in[t, k]) else C[t - 1, k])
            order = np.argsort(score[s])
            for k in order:
                if held >= slots:
                    break
                if units[k] == 0 and entry[s, k] and np.isfinite(price_in[t, k]) and np.isfinite(C[t, k]):
                    amount = equity * weight
                    if amount <= 0:
                        break
                    units[k] = amount * (1 - cost) / price_in[t, k]
                    cash -= amount
                    base[k], since[k] = price_in[t, k], t
                    held += 1
        value = cash
        for k in range(K):
            if units[k] > 0:
                value += units[k] * (C[t, k] if np.isfinite(C[t, k]) else C[t - 1, k])
        if cash < 0:
            cash += cash * (rf[t] + 0.01) / 252
        curve[t] = value
        if value <= 0.02:
            curve[t:] = 0.02
            break
    return curve, np.array(rets), np.array(when), np.array(which)


def panel(data, names, start="1999-06-01"):
    index = data["SPY"].index[data["SPY"].index >= start]
    O = pd.DataFrame({n: data[n].Open.reindex(index) for n in names})
    C = pd.DataFrame({n: data[n].Close.reindex(index) for n in names}).ffill(limit=3)
    sig = {n: rules(data[n]) for n in names}
    take = lambda part, key: pd.DataFrame({n: sig[n][part][key].reindex(index) for n in names}).fillna(False).to_numpy(bool)  # noqa: E731
    from lab1 import rsi
    score = pd.DataFrame({n: rsi(data[n].Close, 3).reindex(index) for n in names}).fillna(999).to_numpy()
    return index, O.to_numpy(float), C.to_numpy(float), take, score


def measure(curve, index, rets, when, a, b):
    mask = (index.year >= int(a)) & (index.year <= int(b))
    c = curve[mask]
    daily = c[1:] / c[:-1] - 1
    years = len(c) / 252
    r = rets[mask[when]] if len(when) else rets
    loss = -r[r < 0].sum() if len(r) else 0
    return dict(cagr=(c[-1] / c[0]) ** (1 / years) - 1, dd=(1 - c / np.maximum.accumulate(c)).max(), sharpe=daily.mean() / (daily.std() or 1) * 252 ** .5,
                n=len(r) / years, win=(r > 0).mean() if len(r) else np.nan, avg=r.mean() if len(r) else np.nan, pf=r[r > 0].sum() / loss if loss else 99,
                worst=r.min() if len(r) else np.nan)


def cell(m):
    return f"{m['win']:.0%} Treffer, {m['n']:.0f} Tr/J, {m['avg'] * 100:+.2f}%, PF {m['pf']:.2f}, {m['cagr'] * 100:+.1f}%/J, DD {m['dd'] * 100:.0f}%, S {m['sharpe']:.2f}"


ENTRIES = ["RSI3<20", "RSI2<10", "RSI2<5", "RSI4<25", "3 Minustage", "RSI2<10+IBS<0.3"]
REGIMES = ["immer", ">SMA200", "SMA50>SMA200", ">SMA100"]
EXITS = ["ueber Vortageshoch", "ueber SMA5", "RSI2>70", "ueber SMA10"]


def main(folder):
    data = load(folder)
    rf_all = data["^IRX"].Close / 100
    rows = []
    for uni, names in UNIVERSES.items():
        index, O, C, take, score = panel(data, names)
        rf = rf_all.reindex(index).ffill().fillna(0).to_numpy()
        for e, g, x in itertools.product(ENTRIES, REGIMES, EXITS):
            entry, exit_ = take(0, e) & take(1, g), take(2, x)
            for hold, slots, at_open in itertools.product((5, 10, 25), (1, 2, 4), (True, False)):
                if slots > len(names):
                    continue
                curve, r, w, _ = book(O, C, entry, exit_, score, slots, 1.0 / slots, hold, 9.0, 0.0003, rf, at_open)
                row = dict(uni=uni, e=e, g=g, x=x, hold=hold, slots=slots, open=at_open)
                for k, (a, b) in enumerate(PERIODS):
                    row |= {f"{q}{k}": v for q, v in measure(curve, index, r, w, a, b).items()}
                rows.append(row)
    t = pd.DataFrame(rows)
    print(f"{len(t)} Portfolios ohne Hebel. SPY / QQQ halten:")
    for n in ("SPY", "QQQ"):
        s = data[n].Close
        out = []
        for a, b in PERIODS:
            q = s[a:b]
            out.append(f"{((q.iloc[-1] / q.iloc[0]) ** (252 / len(q)) - 1) * 100:+.1f}%/J DD {(1 - q / q.cummax()).max():.0%}")
        print("  ", n, " | ".join(out))
    print(f"Sharpe Suche->Pruefung Rangkorrelation {t.sharpe0.corr(t.sharpe1, method='spearman'):.2f} / {t.sharpe0.corr(t.sharpe2, method='spearman'):.2f}")
    print("Mittel je Einstellung: Treffer, Sharpe je Zeitraum, CAGR je Zeitraum")
    for col in ("uni", "e", "g", "x", "hold", "slots", "open"):
        for v, q in t.groupby(col):
            print(f"  {col} {v}: {q.win0.mean():.0%} {q.win1.mean():.0%} {q.win2.mean():.0%} | S {q.sharpe0.mean():.2f} {q.sharpe1.mean():.2f} {q.sharpe2.mean():.2f} | {q.cagr0.mean() * 100:+.1f} {q.cagr1.mean() * 100:+.1f} {q.cagr2.mean() * 100:+.1f} | DD {q.dd0.mean():.0%} {q.dd1.mean():.0%} {q.dd2.mean():.0%}")
    for title, key in (("Sharpe", "sharpe0"), ("Rendite", "cagr0")):
        print(f"\nBeste nach {title} 2000-2009 mit Trefferquote >= 70 %, realistisch (Kauf zur naechsten Eroeffnung)")
        for _, r in t[t.open & (t.win0 >= .7) & (t.n0 >= 6)].sort_values(key, ascending=False).head(12).iterrows():
            print(f"  {r.uni} {r.e} {r.g} raus {r.x} max{r.hold} Plaetze{r.slots}\n     " + " || ".join(cell({q: r[f'{q}{k}'] for q in ('win', 'n', 'avg', 'pf', 'cagr', 'dd', 'sharpe')}) for k in range(3)))

    print("\n== Echte 3x-ETFs statt Hebel: Signal auf dem Basis-ETF, Kauf im Hebel-ETF")
    pairs = {"QQQ": "TQQQ", "SPY": "UPRO", "SMH": "SOXL", "XLK": "TECL", "IWM": "TNA", "DIA": "UDOW"}
    for base, lev in pairs.items():
        frame = data[lev]
        index = frame.index
        en, rg, ex = rules(data[base])
        for e, g, x, hold in (("RSI3<20", "immer", "ueber Vortageshoch", 10), ("RSI2<10", "immer", "ueber SMA10", 10), ("RSI2<10", ">SMA200", "ueber SMA5", 10), ("RSI3<20", "SMA50>SMA200", "ueber SMA10", 10)):
            entry = (en[e] & rg[g]).reindex(index).fillna(False).to_numpy(bool)[:, None]
            exit_ = ex[x].reindex(index).fillna(False).to_numpy(bool)[:, None]
            res = []
            for at_open in (True, False):
                curve, r, w, _ = book(frame.Open.to_numpy(float)[:, None], frame.Close.to_numpy(float)[:, None], entry, exit_, np.zeros((len(index), 1)), 1, 1.0, hold, 9.0, 0.0005, np.zeros(len(index)), at_open)
                res += [cell(measure(curve, index, r, w, a, b)) for a, b in PERIODS[1:]] if at_open else [f"Schlusskurs: {cell(measure(curve, index, r, w, '2010', '2026'))}"]
            print(f"  {lev}: {e} {g} raus {x} max{hold}\n     " + " || ".join(res))
        c = frame.Close
        print(f"     {lev} halten seit {index[0].year}: {((c.iloc[-1] / c.iloc[0]) ** (252 / len(c)) - 1) * 100:+.1f}%/J, DD {(1 - c / c.cummax()).max():.0%}")


if __name__ == "__main__":
    main(sys.argv[1])
