"""Building blocks of the swing portfolio (H-048) as daily return series after costs.

Every block is the average over a neighbourhood of settings, not the best setting, so nothing is picked by result.
Crypto universes use only the volume known at that time and include deleted contracts.
"""

import itertools
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from crypto_data import build
from data import load
from lab1 import rsi, rules
from lab4 import panel, portfolio
from lab5 import harvest
from lab7 import BASKETS, frame_of, ladder
from spot_data import spot

START = "1999-06-01"


def us_dips(data, basket="4 US", delay=0, cost=.0002):
    index, C, take = frame_of(data, BASKETS[basket], "1986-01-01")
    runs, wins = [], []
    for e, g, x in itertools.product(("RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25", "RSI2<10+IBS<0.3"), ("immer", ">SMA200"), ("ueber Vortageshoch", "ueber SMA5", "RSI2>70")):
        ret, expo, out, when, _ = ladder(C, take(0, e) & take(1, g), take(2, x), 4, .01, 10, cost, delay)
        runs.append(ret)
        wins.append((out > 0).mean())
    return pd.Series(np.mean(runs, 0), index), np.mean(wins)


def us_overnight(data, cost=.0001):
    out = []
    for n in ("SPY", "QQQ", "IWM"):
        f = data[n]
        ibs = (f.Close - f.Low) / (f.High - f.Low)
        on = (f.Close > f.Close.rolling(200).mean()) & (ibs < .3)
        out.append(((f.Open / f.Close.shift(1) - 1) - 2 * cost).where(on.shift(1, fill_value=False), 0))
    return pd.concat(out, axis=1).fillna(0).mean(axis=1)


def us_trend(data, cost=.0003):
    c = data["^NDX"].Close
    r = c.pct_change()
    vol = r.rolling(20).std() * 252 ** .5
    rf = (data["^IRX"].Close / 100).reindex(c.index).ffill().fillna(0)
    w = sum((c > c.rolling(n).mean()).astype(float) for n in (50, 100, 150, 200)) / 4 * (.2 / vol).clip(upper=3)
    held = w.shift(1).fillna(0)
    return held * (r - rf / 252) - (w - held).abs().shift(1).fillna(0) * cost


def crypto_momentum(C, F, Q, ret, cost=.0010, delay=0):
    vol, liquid, age = ret.rolling(30, min_periods=20).std(), Q.rolling(30, min_periods=20).mean(), C.notna().cumsum()
    rank = liquid.rank(axis=1, ascending=False)
    total, k = 0, 0
    for n, top, share in itertools.product((14, 21, 30, 45, 60), (50, 100), (.2, .33)):
        f = (C / C.shift(n) - 1) / vol
        z = f.where((rank <= top) & (age > 60) & C.notna()).rank(axis=1, pct=True)
        up, down = z > 1 - share, z <= share
        w = up.div(up.sum(axis=1).clip(lower=1), axis=0) * .5 - down.div(down.sum(axis=1).clip(lower=1), axis=0) * .5
        total, k = total + w, k + 1
    w = (total / k).rolling(7, min_periods=1).mean().where(C.notna(), 0)  # one seventh is renewed every day
    return portfolio(w.shift(delay).fillna(0) if delay else w, ret, F, cost), w


def crypto_trend(C, F, Q, ret, cost=.0010, top=20, only_long=False):
    vol = ret.rolling(30, min_periods=20).std()
    rank = Q.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
    s = sum(np.sign(C / C.shift(n) - 1) for n in (10, 20, 40, 80)) / 4
    s = s.clip(lower=0) if only_long else s
    w = (s * (.03 / vol).clip(upper=1.5)).where(rank <= top, 0) / top
    return portfolio(w.rolling(3, min_periods=1).mean(), ret, F, cost)


def crypto_dips(C, F, Q, H, L, cost=.0008, top=20):
    rank = Q.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
    names = rank.columns[(rank <= top).any()]
    sig = {n: rules(pd.DataFrame({"Close": C[n], "High": H[n], "Low": L[n]}).dropna()) for n in names}
    take = lambda part, key: pd.DataFrame({n: sig[n][part][key].reindex(C.index) for n in names}).fillna(False).to_numpy(bool)  # noqa: E731
    ok, runs, wins = (rank[names] <= top).to_numpy(), [], []
    prices = C[names].to_numpy(float)
    for e, g, x in itertools.product(("RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25"), ("immer", ">SMA200"), ("ueber Vortageshoch", "ueber SMA5", "RSI2>70")):
        ret, _, out, _, _ = ladder(prices, take(0, e) & take(1, g) & ok, take(2, x), 4, .01, 10, cost, 0)
        runs.append(ret * len(names) / top)
        wins.append((out > 0).mean())
    return pd.Series(np.mean(runs, 0), C.index), np.mean(wins)


def funding(C, F, cost=.0025):
    """Before May 2023 Binance spot/perpetual, afterwards Hyperliquid short against Binance spot."""
    from lab6 import matrices
    s = spot("crypto")
    names = sorted(set(s) & set(C.columns) - {"BTCSTUSDT", "FTTUSDT", "GLMRUSDT", "IDEXUSDT", "MDTUSDT", "RADUSDT", "RAYUSDT", "STRAXUSDT"})
    S = pd.DataFrame({n: s[n].close.reindex(C.index) for n in names})
    SQ = pd.DataFrame({n: s[n].quote.reindex(C.index) for n in names}).fillna(0)
    parts, wins = [], []
    for S_, V_, P_, F_, cut in ((S, SQ, C[names], F[names], ("2020", "2023-05-31")), (*[m for m in _hl(matrices())], ("2023-06-01", "2026"))):
        liquid, curves = V_.rolling(14, min_periods=5).mean(), []
        for window, enter, places in itertools.product((3, 5, 7), (.0005, .001), (5, 10)):
            sig = F_.rolling(window, min_periods=window).mean()
            eq, pnl, *_ = harvest(S_.to_numpy(float), P_.to_numpy(float), F_.fillna(0).to_numpy(float), sig.to_numpy(float), (liquid > 1e6).to_numpy(), enter, 0., places, .75 / places, cost, .01)
            curves.append(pd.Series(eq, S_.index).pct_change().fillna(0))
            wins.append((pnl > 0).mean())
        parts.append(pd.concat(curves, axis=1).mean(axis=1)[cut[0]:cut[1]])
    return pd.concat(parts), np.mean(wins)


def _hl(m):
    S, SQ, P, F, V = m
    return S, pd.DataFrame(np.minimum(SQ, V), S.index, S.columns), P, F


def intraday(folder="history"):
    """The Claude rule (H-047) on Nasdaq minutes: return on one times notional."""
    if not (Path(folder) / "usatechidxusd.csv.gz").exists():
        return None
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "ldn-nq"))
    from deep_core import Market, noise, run
    m = Market("usatechidxusd", folder)
    out, count = run(m, noise(m))
    r = np.nan_to_num(out * m.unit / m.open)
    return pd.Series(r, pd.to_datetime(m.days))


def all_sleeves(folder):
    data = load(folder)
    C, F, Q, H, L = panel(build("crypto"))
    ret = C.pct_change(fill_method=None).clip(upper=5)
    out, note = {}, {}
    out["US-Ruecksetzer"], note["US-Ruecksetzer"] = us_dips(data)
    out["US-Nacht"] = us_overnight(data)
    out["US-Trend"] = us_trend(data)
    out["Krypto-Momentum"] = crypto_momentum(C, F, Q, ret)[0]
    out["Krypto-Trend"] = crypto_trend(C, F, Q, ret)
    out["Krypto-Trend nur long"] = crypto_trend(C, F, Q, ret, only_long=True)
    out["Krypto-Ruecksetzer"], note["Krypto-Ruecksetzer"] = crypto_dips(C, F, Q, H, L)
    out["Funding"], note["Funding"] = funding(C, F)
    i = intraday()
    if i is not None:
        out["Claude Regel"] = i
    return out, note
