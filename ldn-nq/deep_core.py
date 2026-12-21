"""Fast session simulator for the deep lab (H-047), paper research only.

One market is a set of day x minute matrices. A strategy is given by decisions
at fixed minutes: a wanted direction and exit flags. Fills are at the open of
the next minute; the stop is checked in every minute before anything else.
Results are in R: 1 R = average daily open-to-close move of the last 14 days.
"""

import gzip
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit, prange

# market -> (time zone, open, close, cost per side in basis points incl. slippage and commission)
MARKETS = {
    "usatechidxusd": ("America/New_York", "09:30", "16:00", 0.5),
    "usa500idxusd": ("America/New_York", "09:30", "16:00", 0.6),
    "usa30idxusd": ("America/New_York", "09:30", "16:00", 0.6),
    "deuidxeur": ("Europe/Berlin", "09:00", "17:30", 0.8),
    "xauusd": ("America/New_York", "08:20", "16:00", 0.8),
    "lightcmdusd": ("America/New_York", "09:00", "14:30", 2.5),
    "eurusd": ("Europe/London", "08:00", "17:00", 0.6),
    "gbpusd": ("Europe/London", "08:00", "17:00", 0.7),
}
INDICES = ["usatechidxusd", "usa500idxusd", "usa30idxusd", "deuidxeur"]
NQ = "usatechidxusd"


class Market:
    def __init__(self, name, folder, coverage=0.85):
        zone, opening, closing, self.cost = MARKETS[name]
        self.name = name
        frame = pd.read_csv(Path(folder) / f"{name}.csv.gz", header=None, names=["t", "o", "h", "l", "c", "v"])
        stamp = pd.to_datetime(frame.t, unit="s", utc=True).dt.tz_convert(zone)
        first = int(opening[:2]) * 60 + int(opening[3:])
        self.minutes = int(closing[:2]) * 60 + int(closing[3:]) - first
        minute = (stamp.dt.hour * 60 + stamp.dt.minute - first).to_numpy()
        keep = (minute >= 0) & (minute < self.minutes) & (stamp.dt.weekday < 5).to_numpy()
        frame, minute = frame[keep], minute[keep]
        date = stamp[keep].dt.strftime("%Y-%m-%d").to_numpy()
        days, row = np.unique(date, return_inverse=True)
        shape = (len(days), self.minutes)
        grid = {}
        for key in "ohlcv":
            grid[key] = np.full(shape, np.nan)
            grid[key][row, minute] = frame[key].to_numpy(float)
        share = np.isfinite(grid["c"]).mean(1)
        good = (share >= coverage) & np.isfinite(grid["c"][:, -5:]).any(1) & np.isfinite(grid["c"][:, :5]).any(1)
        self.dropped = int((~good).sum())
        for key in grid:
            grid[key] = grid[key][good]
        close = pd.DataFrame(grid["c"]).ffill(axis=1)
        close = close.fillna(pd.DataFrame(grid["o"]).bfill(axis=1)).to_numpy()
        before = np.concatenate([close[:, :1], close[:, :-1]], 1)
        hole = ~np.isfinite(grid["c"])
        for key in "ohl":
            grid[key] = np.where(hole, before, grid[key])
        self.O, self.H, self.L, self.C = (np.ascontiguousarray(x) for x in (grid["o"], grid["h"], grid["l"], close))
        self.V = np.nan_to_num(grid["v"])
        self.days = days[good]
        self.D, self.M = self.C.shape
        self.open = self.O[:, 0]
        self.last = self.C[:, -1]
        self.prev = np.concatenate([[np.nan], self.last[:-1]])
        self.unit = past_mean(np.abs(self.last - self.open), 14)
        weight = np.maximum(self.V, 1e-9)
        self.vwap = np.cumsum((self.H + self.L + self.C) / 3 * weight, 1) / np.cumsum(weight, 1)
        self.move = np.abs(self.C / self.open[:, None] - 1)
        self.years = np.array([int(d[:4]) for d in self.days])
        self._usual = {}

    def usual(self, lookback):
        if lookback not in self._usual:
            self._usual[lookback] = past_mean(self.move, lookback)
        return self._usual[lookback]

    def trend(self, length):
        """+1/-1: last close against the mean of the last `length` closes, 0 = unknown."""
        mean = pd.Series(self.last).rolling(length).mean().shift(1).to_numpy()
        return np.where(np.isfinite(mean), np.where(self.prev > mean, 1, -1), 0)


def past_mean(values, length):
    return pd.DataFrame(values).rolling(length).mean().shift(1).to_numpy().reshape(values.shape)


@njit(parallel=True, fastmath=False, cache=False)
def simulate(O, H, L, C, unit, decide, want, exit_long, exit_short, allow, stop_k, target_k, max_trades, points, bp):
    """Returns (net R per day, trades per day). decide[k] = minute whose close is used for column k."""
    D, M = C.shape
    out, count = np.zeros(D), np.zeros(D, np.int64)
    K = len(decide)
    for d in prange(D):
        u = unit[d]
        if not (u > 0):
            continue
        pos, entry, stop, target, k, total, n = 0, 0.0, 0.0, 0.0, 0, 0.0, 0
        for m in range(M):
            if pos != 0:
                hit = False
                price = 0.0
                if stop_k < 9 and ((pos > 0 and L[d, m] <= stop) or (pos < 0 and H[d, m] >= stop)):
                    price = min(O[d, m], stop) if pos > 0 else max(O[d, m], stop)
                    hit = True
                elif target_k > 0 and ((pos > 0 and H[d, m] >= target) or (pos < 0 and L[d, m] <= target)):
                    price = target
                    hit = True
                if hit:
                    total += (pos * (price - entry) - 2 * points - bp * (price + entry)) / u
                    pos = 0
            if m == M - 1:
                if pos != 0:
                    total += (pos * (C[d, m] - entry) - 2 * points - bp * (C[d, m] + entry)) / u
                break
            while k < K and decide[k] < m:
                k += 1
            if k < K and decide[k] == m:
                w = want[d, k]
                if (w > 0 and not allow[d] & 1) or (w < 0 and not allow[d] & 2):
                    w = 0
                nxt = O[d, m + 1]
                if pos != 0 and ((pos > 0 and (exit_long[d, k] or w < 0)) or (pos < 0 and (exit_short[d, k] or w > 0))):
                    total += (pos * (nxt - entry) - 2 * points - bp * (nxt + entry)) / u
                    pos = 0
                if pos == 0 and w != 0 and n < max_trades:
                    pos, entry, n = w, nxt, n + 1
                    stop, target = nxt - w * stop_k * u, nxt + w * target_k * u
        out[d], count[d] = total, n
    return out, count


def noise(m, lookback=14, mult=1.0, step=30, exit_="both", first=30, last=None):
    """Decisions of the claude rule (follow moves larger than usual)."""
    last = m.M - 30 if last is None else last
    decide = np.arange(step - 1, m.M - 1, step)
    usual = m.usual(lookback)[:, decide] * mult
    price, vwap = m.C[:, decide], m.vwap[:, decide]
    upper = np.fmax(m.open, m.prev)[:, None] * (1 + usual)
    lower = np.fmin(m.open, m.prev)[:, None] * (1 - usual)
    known = np.isfinite(usual)
    want = np.where(known & (price > upper), 1, np.where(known & (price < lower), -1, 0)).astype(np.int8)
    want[:, (decide + 1 > last) | (decide + 1 < first)] = 0
    if exit_ == "both":
        a, b = price < np.maximum(upper, vwap), price > np.minimum(lower, vwap)
    elif exit_ == "vwap":
        a, b = price < vwap, price > vwap
    elif exit_ == "band":
        a, b = price < upper, price > lower
    else:
        a = b = np.zeros_like(want, bool)
    return decide, want, a, b


BOTH = 3


def run(m, signal, allow=None, stop=0.5, target=0.0, max_trades=99, points=0.0, bp=None):
    allow = np.full(m.D, BOTH, np.int64) if allow is None else allow
    bp = (m.cost if bp is None else bp) / 1e4
    return simulate(m.O, m.H, m.L, m.C, np.nan_to_num(m.unit), signal[0], signal[1], signal[2], signal[3], allow,
                    float(stop), float(target), int(max_trades), float(points), float(bp))


def allow_trend(side):
    return np.where(side > 0, 1, np.where(side < 0, 2, 0)).astype(np.int64)


def stats(r):
    n = len(r)
    if n < 20 or r.std() == 0:
        return dict(sum=float(r.sum()), t=0.0, sharpe=0.0, dd=0.0, pf=0.0)
    curve = np.cumsum(r)
    peak = np.maximum(np.maximum.accumulate(curve), 0)
    loss = -r[r < 0].sum()
    return dict(sum=float(curve[-1]), t=float(r.mean() / r.std(ddof=1) * np.sqrt(n)),
                sharpe=float(r.mean() / r.std(ddof=1) * np.sqrt(252)), dd=float((peak - curve).max()),
                pf=float(r[r > 0].sum() / loss) if loss else 0.0)


def show(r, count=None):
    s = stats(r)
    trades = f"{int(count.sum()):5d} Trades " if count is not None else ""
    return f"{trades}{s['sum']:+7.1f}R t={s['t']:+5.2f} Sharpe={s['sharpe']:+5.2f} PF(Tage)={s['pf']:.2f} DD={s['dd']:5.1f}R"
