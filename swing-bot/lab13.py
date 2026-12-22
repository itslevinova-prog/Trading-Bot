"""Swing lab part 13 (H-049): one bot for the Nasdaq only, one for crypto only, both with a high hit rate.

Averages over neighbouring rules again. Nasdaq: daily and intraday dips. Crypto: dips in up-trends and rallies sold
in down-trends, funding paid and received, universe by the volume known at that time. A same-size trade counts once.
"""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd
from numba import njit

from crypto_data import build
from data import load
from lab1 import rules
from lab4 import panel
from lab12 import minutes

warnings.filterwarnings("ignore")
ENTRIES = ("RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25")
EXITS = ("ueber Vortageshoch", "ueber SMA5", "RSI2>70")


@njit(cache=False)
def ladder(C, F, entry, exit_, steps, gap, hold, cost, sign, stop, flat_at_end, last_bar):
    """Like lab7.ladder, with funding, a side, an optional stop on the average price and an optional daily close-out."""
    T, K = C.shape
    ret, expo = np.zeros(T), np.zeros(T)
    out = [0.0 for _ in range(0)]
    when = [0 for _ in range(0)]
    for k in range(K):
        n, last, start, pnl = 0, 0.0, 0, 0.0
        for t in range(1, T):
            if not (np.isfinite(C[t, k]) and np.isfinite(C[t - 1, k])):
                continue
            if n:
                g = n / steps * sign * (C[t, k] / C[t - 1, k] - 1 - F[t, k])
                ret[t] += g / K
                pnl += g
                expo[t] += n / steps / K
            end = flat_at_end and last_bar[t]
            if n:
                if exit_[t, k] or t - start >= hold or end or pnl < -stop or t == T - 1:
                    ret[t] -= n / steps * cost / K
                    out.append(pnl - n / steps * cost)
                    when.append(start)
                    n = 0
                elif n < steps and sign * (C[t, k] / last - 1) < -gap:
                    n += 1
                    last = C[t, k]
                    ret[t] -= cost / steps / K
                    pnl -= cost / steps
            elif entry[t, k] and not end:
                n, last, start, pnl = 1, C[t, k], t, -cost / steps
                ret[t] -= cost / steps / K
    return ret, expo, np.array(out), np.array(when)


def line(name, r, per, wins, count, expo, periods):
    cells = []
    for a, b in periods:
        q = r[a:b]
        cells.append(f"{(1 + q).prod() ** (per / len(q)) - 1:+.1%}/{q.mean() / (q.std() or 1) * per ** .5:+.2f}")
    c, m = (1 + r).cumprod(), (1 + r).resample("ME").prod() - 1
    print(f"{name:46s} Treffer {'/'.join(f'{w:.0%}' for w in wins)} {count:.0f}/J | {' '.join(cells)} | DD {(1 - c / c.cummax()).max():.0%} Monate+ {(m > 0).mean():.0%} schlechtester Tag {r.min():.1%} Einsatz {expo:.0%}", flush=True)


def ensemble(C, F, entries, exits, gates, idx, per, periods, name, steps=4, gap=.01, hold=10, cost=.0002, sign=1, stop=9., flat=False, last=None, show=True, top=None):
    runs, wins, count, expo = [], [], [], []
    last = np.zeros(len(C), bool) if last is None else last
    for e, g, x in itertools.product(entries, gates, exits):
        ret, ex, out, when = ladder(C, F, entries[e] & gates[g], exits[x], steps, gap, hold, cost, sign, stop, flat, last)
        runs.append(ret)
        expo.append(ex.mean())
        if len(out) > 20:
            t = idx[when]
            wins.append([(out[(t >= a) & (t <= pd.Timestamp(b) + pd.Timedelta(days=366))] > 0).mean() if ((t >= a) & (t <= pd.Timestamp(b) + pd.Timedelta(days=366))).any() else np.nan for a, b in periods])
        count.append(len(out) / (len(C) / per))
    scale = 1 if top is None else C.shape[1] / top
    r = pd.Series(np.mean(runs, 0) * scale, idx)
    daily = (1 + r).groupby(idx.normalize()).prod() - 1
    if show:
        line(name, daily, 365 if per == 365 else 252, np.nanmean(wins, 0) if wins else [np.nan], np.mean(count), np.mean(expo) * scale, periods)
    return daily, r


def nasdaq(folder):
    data = load(folder)
    per = (("2000", "2009"), ("2010", "2017"), ("2018", "2026"))
    print("== Nasdaq, Tagesschluss, QQQ 1x")
    f = data["QQQ"].dropna()
    en, rg, ex = rules(f)
    a = lambda s: s.fillna(False).to_numpy(bool)[:, None]  # noqa: E731
    C, F0 = f.Close.to_numpy(float)[:, None], np.zeros((len(f), 1))
    sets = {"immer+SMA200": ("immer", ">SMA200"), "nur >SMA200": (">SMA200",), "nur immer": ("immer",)}
    for (label, gates), steps, stop in itertools.product(sets.items(), (1, 2, 4), (9., .06)):
        ensemble(C, F0, {k: a(en[k]) for k in ENTRIES}, {k: a(ex[k]) for k in EXITS}, {g: a(rg[g]) for g in gates}, f.index, 252, per, f"{label} Stufen{steps} Stop{'-' if stop > 1 else stop}", steps=steps, stop=stop)
    m = minutes()
    m = m[(m.m >= 570) & (m.m < 960)]
    per = (("2012", "2017"), ("2018", "2021"), ("2022", "2026"))
    print("\n== Nasdaq innerhalb des Tages (Minutendaten 2012-2026), 0,015 % je Seite, 1x")
    trend = f.Close > f.Close.rolling(200).mean()
    for size in (15, 30, 60):
        g = m.groupby(["day", (m.m - 570) // size])
        b = g.agg(Open=("o", "first"), High=("h", "max"), Low=("l", "min"), Close=("c", "last"))
        idx = pd.to_datetime([d for d, _ in b.index]) + pd.to_timedelta([570 + (k + 1) * size for _, k in b.index], unit="min")
        b.index = idx
        day = idx.normalize()
        last = np.r_[day[1:] != day[:-1], True]
        en, rg, ex = rules(b)
        up = trend.shift(1).reindex(day, method="ffill").fillna(False).to_numpy(bool)[:, None]
        C = b.Close.to_numpy(float)[:, None]
        for gate, flat, hold in itertools.product(("immer", "Tagestrend"), (True, False), (8, 26)):
            ensemble(C, np.zeros_like(C), {k: a(en[k]) for k in ENTRIES}, {k: a(ex[k]) for k in EXITS}, {"g": up if gate == "Tagestrend" else np.ones_like(up)}, b.index, 252 * 390 // size, per,
                     f"{size}min {gate} {'flach am Abend' if flat else 'auch ueber Nacht'} max{hold}", gap=.003, hold=hold, cost=.00015, flat=flat, last=last)


def crypto():
    C, F, Q, H, L = panel(build("crypto"))
    per = (("2020-07", "2021"), ("2022", "2023"), ("2024", "2025"), ("2026", "2026"))
    per = tuple((a, b) for a, b in per)
    rank = Q.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
    btc_up = C["BTCUSDT"] > C["BTCUSDT"].rolling(200, min_periods=100).mean()
    btc_fast = C["BTCUSDT"] > C["BTCUSDT"].rolling(50, min_periods=40).mean()
    print("\n== Krypto, Tagesschluss 00:00 UTC, Perpetual mit Funding, 0,07 % je Seite, 1x Gesamteinsatz")
    out = {}
    for top in ("BTC", "BTC+ETH", 5, 10, 20):
        names = ["BTCUSDT"] if top == "BTC" else ["BTCUSDT", "ETHUSDT"] if top == "BTC+ETH" else list(rank.columns[(rank <= top).any()])
        n = len(names) if isinstance(top, str) else top
        ok = np.ones((len(C), len(names)), bool) if isinstance(top, str) else (rank[names] <= top).to_numpy()
        sig = {s: rules(pd.DataFrame({"Close": C[s], "High": H[s], "Low": L[s]}).dropna()) for s in names}
        inv = {s: rules(pd.DataFrame({"Close": 1 / C[s], "High": 1 / L[s], "Low": 1 / H[s]}).dropna()) for s in names}
        take = lambda src, part, key: pd.DataFrame({s: src[s][part][key].reindex(C.index) for s in names}).fillna(False).to_numpy(bool)  # noqa: E731
        P, Fu = C[names].to_numpy(float), F[names].to_numpy(float)
        col = lambda s: np.repeat(s.to_numpy(bool)[:, None], len(names), 1)  # noqa: E731
        own = take(sig, 1, ">SMA200")
        gates = {"immer": ok, "Coin>200": ok & own, "BTC>200": ok & col(btc_up), "BTC>50": ok & col(btc_fast)}
        E, X = {k: take(sig, 0, k) for k in ENTRIES}, {k: take(sig, 2, k) for k in EXITS}
        for (g, gate), steps, stop in itertools.product(gates.items(), (2, 4), (9., .15)):
            r, _ = ensemble(P, Fu, E, X, {g: gate}, C.index, 365, per, f"Long {top} {g} Stufen{steps} Stop{'-' if stop > 1 else stop}", steps=steps, gap=.03, cost=.0007, stop=stop, top=n)
            out[("long", top, g, steps, stop)] = r
        E, X = {k: take(inv, 0, k) for k in ENTRIES}, {k: take(inv, 2, k) for k in EXITS}
        weak = {"BTC<200": ok & ~col(btc_up), "BTC<50": ok & ~col(btc_fast), "Coin<200": ok & take(inv, 1, ">SMA200")}
        for (g, gate), stop in itertools.product(weak.items(), (9., .15)):
            r, _ = ensemble(P, Fu, E, X, {g: gate}, C.index, 365, per, f"Short {top} {g} Stufen4 Stop{'-' if stop > 1 else stop}", steps=4, gap=.03, cost=.0007, sign=-1, stop=stop, top=n)
            out[("short", top, g, 4, stop)] = r
    pd.to_pickle(out, "daily/crypto_dips.pkl")


if __name__ == "__main__":
    nasdaq(sys.argv[1])
    crypto()
