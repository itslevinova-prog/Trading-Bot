"""Swing lab part 14 (H-049): why the crypto dips lose on Hyperliquid in 2026, and which version is steady on all venues.

Live rule (signals.dip_share, 15 neighbouring rules) on three sources: Binance perpetuals, Binance spot, Hyperliquid.
Decision rule set before the run: positive in most years on ALL sources, choice on 2020-2024 only, 2025-2026 is the check.
"""

import itertools
from pathlib import Path
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mix-bot"))

import signals  # noqa: E402
from crypto_data import build  # noqa: E402
from lab4 import panel  # noqa: E402
from lab9 import hl_panel  # noqa: E402
from spot_data import spot  # noqa: E402

warnings.filterwarnings("ignore")
STABLE = ("USDC", "FDUSD", "TUSD", "BUSD", "USDP", "EUR", "PAXG", "XAUT", "USD1", "USDE")
COST = .0008


def shares_of(C, H, L):
    out = {}
    for c in C:
        f = pd.DataFrame({"Close": C[c], "High": H[c], "Low": L[c]}).dropna()
        if len(f) >= 200:
            out[c] = f
    return out


def play(frames, allowed, close, fund, places, stop_all=None):
    """Return per day at 1x and trades: share changes at the close, funding on longs."""
    names = [c for c in frames if allowed[c].any()]
    S = pd.DataFrame({c: signals.dip_share(frames[c], signals.COIN_GAP, signals.COIN_TREND, allowed[c].reindex(frames[c].index).fillna(False)) for c in names}).reindex(close.index).fillna(0)
    if stop_all is not None:
        S = S.mul(stop_all.astype(float), axis=0)
    r = close[names].pct_change(fill_method=None).clip(upper=5).fillna(0)
    held = S.shift(1).fillna(0)
    pnl = held * (r - fund[names].reindex(close.index).fillna(0)) - (S - held).abs() * COST
    episode = (held.eq(0) & S.gt(0)).cumsum().where(held.gt(0) | S.gt(0))
    trades = []
    for c in names:
        t = pnl[c].groupby(episode[c]).agg(["sum"])
        d = close.index.to_series().groupby(episode[c]).last()
        trades += list(zip(d, t["sum"], [c] * len(t)))
    return pnl.sum(axis=1) / places, pd.DataFrame(trades, columns=["t", "p", "c"])


def show(name, r, t, first):
    r, t = r[first:], t[t.t >= first]
    c, m = (1 + r).cumprod(), (1 + r).resample("ME").prod() - 1
    ys = " ".join(f"{y % 100}:{((1 + q).prod() - 1) * 100:+.0f}({(t.p[t.t.dt.year == y] > 0).mean() * 100:.0f}%)" for y, q in r.groupby(r.index.year))
    print(f"{name:44s} {ys} | S {r.mean() / r.std() * 365 ** .5:.2f} DD {(1 - c / c.cummax()).max():.0%} Monate+ {(m > 0).mean():.0%} schlechtester {m.min():.0%} | {len(t)} Trades {(t.p > 0).mean():.0%}", flush=True)


def main():
    C, F, Q, H, L = panel(build("crypto"))
    hC, hF, hQ, hH, hL = hl_panel()
    s = spot("crypto")
    keep = [k for k in s if k in C and not k.startswith(STABLE)]
    SC = pd.DataFrame({k: s[k].close.reindex(C.index) for k in keep})
    SQ = pd.DataFrame({k: s[k].quote.reindex(C.index) for k in keep}).fillna(0)
    ratio = (SC / C[keep]).median()
    good = ratio[(ratio > .8) & (ratio < 1.25)].index
    SC, SQ = SC[good], SQ[good]
    sources = {
        "Binance Perp": (C, F, Q, shares_of(C, H, L), "2020-07-01"),
        "Binance Spot": (SC, SC * 0, SQ, shares_of(SC, H[good] * ratio[good], L[good] * ratio[good]), "2020-07-01"),
        "Hyperliquid": (hC, hF, hQ, shares_of(hC, hH, hL), "2024-01-01"),
    }
    btc = C["BTCUSDT"]
    up200, up50 = btc > btc.rolling(200, min_periods=100).mean(), btc > btc.rolling(50, min_periods=40).mean()
    for places, age, gate in itertools.product((5, 10, 20, 30), (200, 500), ("-", "BTC>200", "BTC>50")):
        for name, (close, fund, volume, frames, first) in sources.items():
            rank = volume.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
            allowed = (rank <= places) & (close.notna().cumsum() >= (age if name != "Hyperliquid" else min(age, 300)))
            if gate != "-":
                allowed = allowed.mul((up200 if gate == "BTC>200" else up50).reindex(close.index).fillna(False).astype(bool), axis=0)
            r, t = play(frames, allowed, close, fund, places)
            show(f"{name} Top{places} Alter{age} {gate}", r, t, first)
    print("\nVerlierer 2026 auf Hyperliquid, Top10")
    close, fund, volume, frames, first = sources["Hyperliquid"]
    rank = volume.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
    r, t = play(frames, rank <= 10, close, fund, 10)
    q = t[t.t >= "2026-01-01"]
    print(q.groupby("c").p.agg(["sum", "count"]).sort_values("sum").round(3).T.to_string())
    print((1 + r["2026":]).resample("ME").prod().sub(1).round(3).to_dict())


if __name__ == "__main__":
    main()
