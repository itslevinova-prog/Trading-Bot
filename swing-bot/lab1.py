"""Swing lab part 1 (H-048): buy weakness, sell strength. High hit rate, but does it earn on unseen years?

Long only, one position, signal on the daily close. Search until 2005, validation
2006-2015, final check 2016-2026. All rules are listed here before the run.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd
from numba import njit

from data import load

warnings.filterwarnings("ignore")
PERIODS = {"Suche bis 2005": ("1900", "2005"), "Valid. 06-15": ("2006", "2015"), "Schluss 16-26": ("2016", "2099")}


def rsi(close, n):
    d = close.diff()
    up = d.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    down = (-d.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return (100 * up / (up + down)).fillna(50)


@njit(cache=False)
def trades(price, entry, exit_, max_hold, stop, cost, delay):
    """Fill at the close `delay` days after the signal. Returns daily returns and trade returns with entry index."""
    n = len(price)
    daily = np.zeros(n)
    out, when = [], []
    i, pos, base, start = 0, False, 0.0, 0
    pending_in = pending_out = -1
    for i in range(n):
        if pos:
            daily[i] = price[i] / price[i - 1] - 1
        if pos and pending_out == i:
            daily[i] = (1 + daily[i]) * (1 - cost) - 1
            out.append(price[i] / base * (1 - cost) * (1 - cost) - 1)
            when.append(start)
            pos, pending_out = False, -1
        elif not pos and pending_in == i:
            pos, base, start, pending_in = True, price[i], i, -1
            daily[i] = -cost
        if pos and pending_out < 0 and i > start - 1:
            if (i > start and (exit_[i] or i - start >= max_hold or price[i] / base - 1 <= -stop)):
                if delay == 0:
                    daily[i] = (1 + daily[i]) * (1 - cost) - 1
                    out.append(price[i] / base * (1 - cost) * (1 - cost) - 1)
                    when.append(start)
                    pos = False
                else:
                    pending_out = i + delay
        if not pos and pending_in < 0 and entry[i] and i < n - 1:
            if delay == 0:
                pos, base, start = True, price[i], i
                daily[i] = (1 + daily[i]) * (1 - cost) - 1
            else:
                pending_in = i + delay
    return daily, np.array(out), np.array(when)


def rules(frame):
    c, h, l = frame.Close, frame.High.fillna(frame.Close), frame.Low.fillna(frame.Close)
    spread = (h - l).replace(0, np.nan)
    ibs = ((c - l) / spread).fillna(0.5)
    r2, r3, r4 = rsi(c, 2), rsi(c, 3), rsi(c, 4)
    down = c < c.shift(1)
    mid, sd = c.rolling(20).mean(), c.rolling(20).std()
    vol = c.pct_change().rolling(20).std()
    entry = {f"RSI2<{x}": r2 < x for x in (2, 5, 10, 15, 20, 30)}
    entry |= {f"RSI3<{x}": r3 < x for x in (10, 20)} | {f"RSI4<{x}": r4 < x for x in (15, 25, 30)}
    entry |= {f"IBS<{x}": ibs < x for x in (0.1, 0.2, 0.3)}
    entry |= {"RSI2<10+IBS<0.3": (r2 < 10) & (ibs < 0.3), "RSI2<20+IBS<0.2": (r2 < 20) & (ibs < 0.2)}
    entry |= {"2 Minustage": down & down.shift(1), "3 Minustage": down & down.shift(1) & down.shift(2),
              "4 Minustage": down & down.shift(1) & down.shift(2) & down.shift(3)}
    entry |= {f"unter Band{k}": c < mid - k * sd for k in (1, 1.5, 2, 2.5)}
    entry |= {f"Tagessturz>{k}Sigma": c.pct_change() < -k * vol.shift(1) for k in (1, 1.5, 2)}
    entry |= {f"tiefster Schluss {n}T": c <= c.rolling(n).min() for n in (5, 7, 10, 20)}
    regime = {"immer": c > 0, ">SMA200": c > c.rolling(200).mean(), ">SMA100": c > c.rolling(100).mean(),
              "SMA50>SMA200": c.rolling(50).mean() > c.rolling(200).mean(), "<SMA200": c < c.rolling(200).mean()}
    exits = {"ueber SMA5": c > c.rolling(5).mean(), "ueber SMA10": c > c.rolling(10).mean(), "ueber Vortageshoch": c > h.shift(1),
             "RSI2>50": r2 > 50, "RSI2>70": r2 > 70, "RSI2>90": r2 > 90, "IBS>0.8": ibs > 0.8, "Plustag": ~down,
             "hoechster Schluss 5T": c >= c.rolling(5).max(), "nur Zeit": c < 0}
    return entry, regime, exits


def summary(daily, out, years):
    n = len(out)
    if n < 5:
        return None
    curve = np.cumprod(1 + daily)
    dd = (1 - curve / np.maximum.accumulate(np.maximum(curve, 1))).max()
    loss = -out[out < 0].sum()
    return dict(n=n, win=(out > 0).mean(), avg=out.mean(), pf=out[out > 0].sum() / loss if loss else 99, cagr=curve[-1] ** (1 / years) - 1,
                dd=dd, sharpe=daily.mean() / (daily.std() or 1) * 252 ** 0.5, share=(daily != 0).mean(), worst=out.min())


def grid(frame, cost=0.0002, delay=0):
    entry, regime, exits = rules(frame)
    price = frame.Close.to_numpy(float)
    year = frame.index.year.to_numpy()
    rows = []
    for (e, ev), (g, gv), (x, xv), hold, stop in itertools.product(entry.items(), regime.items(), exits.items(), (3, 5, 10, 25), (0.05, 0.1, 9)):
        if x == "nur Zeit" and hold == 25:
            continue
        daily, out, when = trades(price, (ev & gv).to_numpy(), xv.to_numpy(), hold, stop, cost, delay)
        row = dict(entry=e, regime=g, exit=x, hold=hold, stop=stop)
        for k, (a, b) in enumerate(PERIODS.values()):
            mask = (year >= int(a)) & (year <= int(b))
            pick = mask[when] if len(when) else np.zeros(0, bool)
            s = summary(daily[mask], out[pick], max(mask.sum() / 252, 1)) if mask.sum() > 250 else None
            for key in ("n", "win", "avg", "pf", "cagr", "dd", "sharpe", "share", "worst"):
                row[f"{key}{k}"] = s[key] if s else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def text(r):
    return f"{r.entry} | {r.regime} | raus: {r.exit}, max {r.hold}T, Stop {'kein' if r.stop > 1 else f'{r.stop:.0%}'}"


def period(r, k):
    return (f"{r[f'win{k}']:.0%} von {r[f'n{k}']:.0f}, {r[f'avg{k}'] * 100:+.2f}%/T, PF {r[f'pf{k}']:.2f}, {r[f'cagr{k}'] * 100:+.1f}%/J, DD {r[f'dd{k}'] * 100:.0f}%, S {r[f'sharpe{k}']:.2f}")


def main(folder):
    data = load(folder)
    for k, v in data.items():
        print(f"{k}:{v.index[0].year}", end=" ")
    print()
    grids = {}
    for name in ("^GSPC", "^NDX", "^DJI", "^RUT", "^GDAXI", "^FTSE", "^N225", "^SSMI", "^HSI", "^AXJO", "^GSPTSE", "^FCHI"):
        frame = data[name]
        frame = frame[frame.index.year >= 1985]
        g = grids[name] = grid(frame)
        hold = [(frame.Close[(frame.index.year >= int(a)) & (frame.index.year <= int(b))]) for a, b in PERIODS.values()]
        bh = " | ".join(f"{((h.iloc[-1] / h.iloc[0]) ** (252 / len(h)) - 1) * 100:+.1f}%/J" if len(h) > 250 else "-" for h in hold)
        ok = g[(g.n0 >= 40) & (g.win0 >= 0.7)] if g.n0.notna().any() else g[:0]
        print(f"\n### {name} ab {frame.index[0].year}: {len(g)} Regeln, halten {bh}")
        print(f"  Regeln mit Trefferquote >=70 % in der Suche: {len(ok)}; davon >=70 % auch 06-15: {(ok.win1 >= .7).mean():.0%}, 16-26: {(ok.win2 >= .7).mean():.0%}, in beiden im Plus: {((ok.cagr1 > 0) & (ok.cagr2 > 0)).mean():.0%}")
        for _, r in ok.sort_values("sharpe0", ascending=False).head(4).iterrows():
            print(f"   {text(r)}\n      " + " || ".join(period(r, k) for k in range(3)))
    main_ = [grids[k] for k in ("^GSPC", "^NDX", "^DJI", "^GDAXI", "^FTSE", "^SSMI", "^FCHI", "^GSPTSE", "^AXJO", "^HSI", "^N225", "^RUT")]
    base = main_[0][["entry", "regime", "exit", "hold", "stop"]].copy()
    for k in range(3):
        for key in ("win", "avg", "sharpe", "cagr", "pf", "n", "dd"):
            base[f"{key}{k}"] = np.nanmean([g[f"{key}{k}"].to_numpy(float) for g in main_], axis=0)
        base[f"plus{k}"] = np.nanmean([np.where(g[f"cagr{k}"].isna(), np.nan, g[f"cagr{k}"] > 0) for g in main_], axis=0)
    print("\n### Gemeinsam ueber 12 Laender-Indizes (Mittelwerte), beste nach Suche mit Trefferquote >= 70 %")
    ok = base[(base.win0 >= 0.7) & (base.n0 >= 40)].sort_values("sharpe0", ascending=False)
    print(f"{len(ok)} Regeln; Korrelation Sharpe Suche->06-15 {base.sharpe0.corr(base.sharpe1, method='spearman'):.2f}, ->16-26 {base.sharpe0.corr(base.sharpe2, method='spearman'):.2f}")
    for _, r in ok.head(15).iterrows():
        print(f"   {text(r)}\n      " + " || ".join(f"{r[f'win{k}']:.0%}, {r[f'avg{k}'] * 100:+.2f}%/T, S {r[f'sharpe{k}']:.2f}, {r[f'cagr{k}'] * 100:+.1f}%/J, Laender im Plus {r[f'plus{k}']:.0%}" for k in range(3)))
    us = grids["^NDX"].copy()
    for k in range(3):
        us[f"min{k}"] = np.minimum(grids["^NDX"][f"sharpe{k}"], grids["^GSPC"][f"sharpe{k}"])
    print("\n### Nasdaq 100 und S&P 500 zusammen (schlechterer der beiden zaehlt), Trefferquote >= 70 % in der Suche")
    ok = us[(us.win0 >= .7) & (grids["^GSPC"].win0 >= .7) & (us.n0 >= 50)].sort_values("min0", ascending=False)
    for i, r in ok.head(20).iterrows():
        q = grids["^GSPC"].loc[i]
        print(f"   {text(r)}\n      NDX " + " || ".join(period(r, k) for k in range(3)) + "\n      SPX " + " || ".join(period(q, k) for k in range(3)))


if __name__ == "__main__":
    main(sys.argv[1])
