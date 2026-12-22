"""Swing lab part 4 (H-048): crypto perpetuals incl. delisted coins. Funding is paid and received, costs included."""

import itertools
import sys
import warnings

import numpy as np
import pandas as pd

from crypto_data import build

warnings.filterwarnings("ignore")
PER = (("2020", "2022"), ("2023", "2024"), ("2025", "2026"))


def panel(d):
    idx = pd.date_range("2019-12-01", max(v.index[-1] for v in d.values()))
    get = lambda c: pd.DataFrame({k: v[c].reindex(idx) for k, v in d.items()})  # noqa: E731
    return get("close"), get("funding").fillna(0), get("quote").fillna(0), get("high"), get("low")


def show(name, r, extra=""):
    out = []
    for a, b in PER:
        q = r[a:b]
        c = (1 + q).cumprod()
        m = (1 + q).resample("ME").prod() - 1
        w = (1 + q).resample("W").prod() - 1
        out.append(f"{(max(c.iloc[-1], 1e-9) ** (365 / len(q)) - 1) * 100:+.0f}%/J, DD {(1 - c / c.cummax().clip(lower=1)).max():.0%}, S {q.mean() / (q.std() or 1) * 365 ** .5:+.2f}, Wochen+ {(w > 0).mean():.0%}, Monate+ {(m > 0).mean():.0%}")
    print(f"{name:58s} " + " || ".join(out) + extra, flush=True)


def portfolio(W, ret, fund, cost):
    """W[t] is held during day t+1; drifting weights inside a day are ignored."""
    W = W.fillna(0)
    held = W.shift(1).fillna(0)
    turn = (W - held).abs().sum(axis=1).shift(1).fillna(0)
    return (held * ret.fillna(0)).sum(axis=1) - (held * fund).sum(axis=1) - turn * cost


def main(folder):
    d = build(folder)
    C, F, Q, H, L = panel(d)
    last = C.index[-1]
    ret = C.pct_change(fill_method=None).clip(upper=5)
    print(len(d), "Kontrakte,", sum(v.index[-1] < last - pd.Timedelta(days=5) for v in d.values()), "geloescht, Stand", last.date())
    liquid = Q.rolling(30, min_periods=20).mean()
    rank = liquid.rank(axis=1, ascending=False)
    age = C.notna().cumsum()
    btc = ret["BTCUSDT"]

    print("\n== Neue Coins shorten: Einstieg Tag k nach Listing, Haltedauer h (fester Betrag, Funding, 0,3 % Kosten hin und zurueck)")
    print("Treffer | Schnitt | Median | schlechtester, je Listing-Zeitraum; 'hedge' = gleich viel BTC long")
    first = {k: v.index[0] for k, v in d.items() if v.index[0] > pd.Timestamp("2020-02-01")}
    for k, h, stop in itertools.product((1, 3, 7, 14, 30), (14, 30, 60, 90), (9, 0.5)):
        rows = []
        for s, t0 in first.items():
            v = d[s]
            if len(v) <= k + 5:
                continue
            seg = v.iloc[k:k + h + 1]
            path = seg.close / seg.close.iloc[0]
            fund = (seg.funding * path).iloc[1:].cumsum()
            pnl = 1 - path.iloc[1:] + fund
            hit = np.where((seg.high.iloc[1:] / seg.close.iloc[0] - 1) >= stop)[0]
            if len(hit):
                end, res = hit[0], -stop * 1.03 + fund.iloc[hit[0]]
            else:
                end, res = len(pnl) - 1, pnl.iloc[-1]
            b = C["BTCUSDT"]
            hedge = b[pnl.index[end]] / b[seg.index[0]] - 1 - F["BTCUSDT"][seg.index[1]:pnl.index[end]].sum()
            rows.append((t0, res - .003, res + hedge - .004))
        x = pd.DataFrame(rows, columns=["t", "p", "h"]).set_index("t").sort_index()
        cells = []
        for a, b in PER:
            q = x[a:b]
            cells.append(f"n{len(q)} {(q.p > 0).mean():.0%} {q.p.mean():+.1%} {q.p.median():+.1%} {q.p.min():+.0%} hedge {(q.h > 0).mean():.0%} {q.h.mean():+.1%}")
        print(f"Tag{k:2d} halten{h:2d} Stop {'kein' if stop > 1 else '50%'}: " + " || ".join(cells), flush=True)

    print("\n== Dauerhaft als Portfolio: alle Coins mit Alter k..k+h short, je max 5 %, zusammen max 100 %, BTC-Hedge")
    for k, h, hedge in itertools.product((3, 7, 14, 30), (30, 60, 120, 300), (0, 1)):
        on = (age > k) & (age <= k + h) & C.notna() & (liquid > 3e6)
        n = on.sum(axis=1)
        w = -on.mul((1 / n.clip(lower=20)), axis=0).astype(float)
        if hedge:
            w["BTCUSDT"] = w["BTCUSDT"] - w.sum(axis=1)
        show(f"Alter {k}-{k + h} {'mit' if hedge else 'ohne'} BTC-Hedge", portfolio(w, ret, F, .0012), f" | im Schnitt {n['2021':].mean():.0f} Coins")

    print("\n== Rangfolgen, Long staerkste / Short schwaechste 20 %, woechentlich, Top-Liquiditaet")
    monday = pd.Series(C.index.weekday == 0, index=C.index)
    vol = ret.rolling(30, min_periods=20).std()
    facts = {f"Momentum {n}T": C / C.shift(n) - 1 for n in (7, 14, 21, 30, 60, 90)}
    facts |= {"Momentum 30T je Vola": (C / C.shift(30) - 1) / vol, "Umkehr 3T": -(C / C.shift(3) - 1), "Umkehr 1T": -ret, "Funding 7T tief ist gut": -F.rolling(7).sum(), "Funding 30T tief ist gut": -F.rolling(30).sum(),
              "tiefe Vola": -vol, "Naehe 90T-Hoch": C / H.rolling(90, min_periods=60).max(), "Alter hoch": age.astype(float), "Volumenabfall": -(liquid / Q.rolling(90, min_periods=60).mean())}
    weekly = {}
    for name, f in facts.items():
        for top in (50, 150):
            ok = (rank <= top) & (age > 60) & C.notna() & f.notna()
            z = f.where(ok).rank(axis=1, pct=True)
            w = (z > .8).astype(float).div((z > .8).sum(axis=1).clip(lower=1), axis=0) * .5 - (z <= .2).astype(float).div((z <= .2).sum(axis=1).clip(lower=1), axis=0) * .5
            w = w.where(monday, np.nan).ffill(limit=7).where(C.notna(), 0)
            weekly[(name, top)] = r = portfolio(w, ret, F, .0010)
            show(f"{name} Top{top}", r)

    print("\n== Trend je Coin (long/short/flach), gleich gewichtet nach Vola, Top 20")
    for n, mode in itertools.product((10, 20, 50, 100), ("long/short", "nur long")):
        s = np.sign(C / C.rolling(n, min_periods=n).mean() - 1)
        if mode == "nur long":
            s = s.clip(lower=0)
        w = (s * (.02 / vol)).where(rank <= 20, 0) / 20
        w = w.clip(-.1, .1)
        show(f"SMA{n} {mode}", portfolio(w, ret, F, .0008))

    print("\n== Funding einsammeln: Spot long + Perp short (kein Kursrisiko), 0,3 % Kosten je Wechsel")
    for s in ("BTCUSDT", "ETHUSDT"):
        show(f"{s} immer", F[s] / 1.0)
    for thr, top in itertools.product((0.0001, 0.0003, 0.0006, 0.001), (30, 100)):
        avg = F.rolling(5).mean()
        on = (avg > thr) & (rank <= top) & (age > 10)
        keep = on.copy()
        off = avg < thr / 3
        state = pd.DataFrame(np.nan, C.index, C.columns)
        state[on] = 1.0
        state[off | C.isna() | (rank > top * 1.5)] = 0.0
        state = state.ffill().fillna(0)
        w = state.mul(1 / state.sum(axis=1).clip(lower=10), axis=0)
        held = w.shift(1).fillna(0)
        r = (held * F).sum(axis=1) - (w - held).abs().sum(axis=1).shift(1).fillna(0) * .0015
        show(f"Funding>{thr * 100:.2f}%/Tag Top{top}", r, f" | investiert {held.sum(axis=1)['2021':].mean():.0%}")

    print("\n== Ruecksetzer kaufen in Krypto (Top 20, Tagessturz in Vola, halten n Tage)")
    for k, n, reg in itertools.product((1.5, 2.5), (1, 3, 5), (False, True)):
        sig = (ret < -k * vol.shift(1)) & (rank <= 20)
        if reg:
            sig &= (C > C.rolling(100).mean())
        fwd = C.shift(-n) / C - 1 - F.rolling(n).sum().shift(-n) - .0016
        cells = []
        for a, b in PER:
            q = fwd[sig][a:b].stack()
            cells.append(f"{(q > 0).mean():.0%} von {len(q)}, {q.mean():+.2%}")
        print(f"Sturz>{k}Sigma halten{n} {'ueber SMA100' if reg else 'immer'}: " + " || ".join(cells))


if __name__ == "__main__":
    main("crypto")
