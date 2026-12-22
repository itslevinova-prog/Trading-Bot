"""Swing lab part 15 (H-050): fast crypto trades. What moves more than the cost of about 0.14 % per round trip?

Search 2020-2022, check 2023-2024, final 2025-2026. Entry at the open after the signal bar. All positions within 24 h.
"""

import itertools
from pathlib import Path
import sys
import warnings

import numpy as np
import pandas as pd
from numba import njit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ldn-nq"))

from crypto_5m import load  # noqa: E402
from deep_core import noise, past_mean, run  # noqa: E402

warnings.filterwarnings("ignore")
PER = (("2020", "2022"), ("2023", "2024"), ("2025", "2026"))
COST = 7.0      # basis points per side


class Day:
    """Same fields as deep_core.Market, but 24-hour days of five-minute bars starting at `anchor` minutes UTC."""

    def __init__(self, f, anchor=0, bars=288):
        f = f.copy()
        f.index = f.index - pd.Timedelta(minutes=anchor)
        full = pd.date_range(f.index[0].normalize() + pd.Timedelta(days=1), f.index[-1].normalize() - pd.Timedelta(minutes=5), freq="5min")
        f = f.reindex(full)
        hole = f.close.isna()
        c = f.close.ffill()
        for k in ("open", "high", "low"):
            f[k] = f[k].where(~hole, c)
        f["close"] = c
        q = f.quote.fillna(0).to_numpy().reshape(-1, 288)[:, :bars]
        grid = {k: np.ascontiguousarray(f[k].to_numpy(float).reshape(-1, 288)) for k in ("open", "high", "low", "close")}
        before = np.concatenate([[np.nan], grid["close"][:-1, -1]])
        self.O, self.H, self.L, self.C = (np.ascontiguousarray(grid[k][:, :bars]) for k in ("open", "high", "low", "close"))
        self.days = full[::288]
        self.D, self.M = self.C.shape
        self.open, self.last = self.O[:, 0], self.C[:, -1]
        self.prev = before
        self.unit = past_mean(np.abs(self.last - self.open), 14)
        w = np.maximum(q, 1e-9)
        self.vwap = np.cumsum((self.H + self.L + self.C) / 3 * w, 1) / np.cumsum(w, 1)
        self.move = np.abs(self.C / self.open[:, None] - 1)
        self._usual = {}

    def usual(self, n):
        if n not in self._usual:
            self._usual[n] = past_mean(self.move, n)
        return self._usual[n]


@njit(cache=False)
def events(O, C, z, k, hold, sign, day):
    """Trade when the move of the window is larger than k sigma; one position at a time. Returns gross bp and start bar."""
    out, when = [0.0 for _ in range(0)], [0 for _ in range(0)]
    t, T = 0, len(C)
    while t < T - hold - 2:
        if z[t] > k or z[t] < -k:
            side = sign if z[t] > 0 else -sign
            a, b = O[t + 1], O[t + 1 + hold]
            if a > 0 and b > 0:
                out.append(side * (b / a - 1) * 1e4)
                when.append(t)
            t += hold
        t += 1
    return np.array(out), np.array(when)


def tell(x, index):
    cells = []
    for a, b in PER:
        q = x[(index >= a) & (index < str(int(b) + 1))]
        day = q.groupby(q.index.normalize()).sum()
        cells.append(f"{len(q):6d} {q.mean():+6.1f}bp t{day.mean() / (day.std() or 1) * len(day) ** .5:+5.1f} {(q > 0).mean():.0%}")
    return " | ".join(cells)


def part_events(data):
    print("== Grosse Bewegung in w Kerzen (5 min), danach h Kerzen halten: folgen (+) oder dagegen (-). Brutto in Basispunkten, Kosten waeren 14")
    rows = []
    prepared = {}
    for coin, f in data.items():
        prepared[coin] = (f.open.to_numpy(), f.close.to_numpy(), f.close.pct_change(), f.index)
    for w in (1, 3, 6, 12, 48, 144):
        zs = {}
        for coin, (O, C, r, idx) in prepared.items():
            move = pd.Series(C, idx).pct_change(w)
            sd = r.rolling(2016, min_periods=1000).std().shift(1) * w ** .5
            zs[coin] = (move / sd).fillna(0).to_numpy()
        for k, h in itertools.product((2, 3, 4, 6, 9), (3, 6, 12, 24, 48, 144, 287)):
            x = []
            for coin, (O, C, r, idx) in prepared.items():
                g, when = events(O, C, zs[coin], float(k), h, 1, np.zeros(1))
                x.append(pd.Series(g, idx[when]))
            x = pd.concat(x).sort_index()
            if len(x) < 300:
                continue
            m = [x[(x.index >= a) & (x.index < str(int(b) + 1))] for a, b in PER]
            rows.append((w, k, h, x, *[q.mean() for q in m]))
    t = pd.DataFrame(rows, columns=["w", "k", "h", "x", "a", "b", "c"])
    print(len(t), "Kombinationen; ueber 14 bp in allen drei Zeitraeumen mit gleichem Vorzeichen:", int(((np.sign(t.a) == np.sign(t.b)) & (np.sign(t.b) == np.sign(t.c)) & (t[["a", "b", "c"]].abs().min(axis=1) > 14)).sum()))
    print("Rangkorrelation Suche->Pruefung->Schluss", round(t.a.corr(t.b, method="spearman"), 2), round(t.a.corr(t.c, method="spearman"), 2))
    for sign, name in ((1, "FOLGEN"), (-1, "DAGEGEN")):
        print(name, "beste nach 2020-22")
        for _, r in t.assign(s=t.a * sign).sort_values("s", ascending=False).head(12).iterrows():
            print(f"  w{r.w} k{r.k} h{r.h}: {tell(r.x * sign, r.x.index)}")


def part_noise(data):
    print("\n== Claude-Regel (ungewoehnlich grosse Bewegung seit Tagesbeginn) auf Krypto, Netto je Trade nach 0,07 % je Seite, alle Coins gleich")
    rows, keep = [], {}
    for anchor, bars in ((0, 288), (480, 288), (810, 288), (810, 96), (0, 144), (720, 144)):
        ms = {c: Day(f, anchor, bars) for c, f in data.items()}
        for mult, step, exit_, stop, look in itertools.product((1., 1.5, 2.), (6, 12), ("both", "vwap", "band", "none"), (.5, 1., 9.), (14,)):
            daily, trades = [], 0
            for c, m in ms.items():
                sig = noise(m, look, mult, step, exit_, first=step, last=m.M - step)
                out, count = run(m, sig, stop=stop, bp=COST)
                daily.append(pd.Series(np.nan_to_num(out * m.unit / m.open), m.days))
                trades += count.sum()
            r = pd.concat(daily, axis=1).fillna(0).mean(axis=1)
            s = [r[a:b].mean() / (r[a:b].std() or 1) * 365 ** .5 for a, b in PER]
            y = [r[a:b].mean() * 365 for a, b in PER]
            rows.append((anchor, bars, mult, step, exit_, stop, trades / len(r) / len(ms), *s, *y))
            keep[len(rows) - 1] = pd.concat(daily, axis=1, keys=list(ms))
    t = pd.DataFrame(rows, columns=["anchor", "bars", "mult", "step", "exit", "stop", "n", "s0", "s1", "s2", "y0", "y1", "y2"])
    print(len(t), "Varianten; Sharpe>0 in allen drei:", int((t[["s0", "s1", "s2"]] > 0).all(axis=1).sum()), "Rangkorrelation", round(t.s0.corr(t.s1, method="spearman"), 2), round(t.s0.corr(t.s2, method="spearman"), 2))
    for col in ("anchor", "bars", "mult", "step", "exit", "stop"):
        print(" ", col, {k: "/".join(f"{v:+.2f}" for v in q[["s0", "s1", "s2"]].mean()) for k, q in t.groupby(col)})
    for i, r in t.sort_values("s0", ascending=False).head(12).iterrows():
        print(f"  Start {r.anchor // 60:02.0f}:{r.anchor % 60:02.0f} {r.bars / 12:.0f}h x{r.mult} alle {r.step * 5} min raus {r.exit} Stop {r.stop}: Trades/Coin/Tag {r.n:.2f} | Sharpe {r.s0:+.2f} {r.s1:+.2f} {r.s2:+.2f} | Jahr {r.y0:+.0%} {r.y1:+.0%} {r.y2:+.0%}")
    best = t.s0.idxmax()
    per = keep[best]
    print("  beste Variante je Coin (Sharpe gesamt):", {c: round(per[c].mean() / per[c].std() * 365 ** .5, 2) for c in per})


def part_hours(data):
    print("\n== Uhrzeit (UTC): mittlere Rendite je Stunde in Basispunkten, Mittel aller Coins, drei Zeitraeume (t)")
    hourly = pd.concat({c: f.close.resample("1h").last().pct_change() for c, f in data.items()}, axis=1).mean(axis=1) * 1e4
    out = []
    for h in range(24):
        q = hourly[hourly.index.hour == h]
        out.append(f"{h:02d}h " + " ".join(f"{q[a:b].mean():+5.1f}({q[a:b].mean() / q[a:b].std() * len(q[a:b]) ** .5:+.1f})" for a, b in PER))
    print("\n".join(out))


def part_lead(data):
    print("\n== BTC zuckt, Altcoin hinkt hinterher: Altcoin kaufen/verkaufen, wenn BTC > k Sigma und der Coin weniger als die Haelfte mitging; brutto")
    btc = data["BTC"].close.pct_change()
    zb = btc / btc.rolling(2016, min_periods=1000).std().shift(1)
    for k, h in itertools.product((3, 5, 8), (1, 2, 3, 6, 12)):
        x = []
        for c, f in data.items():
            if c == "BTC":
                continue
            r = f.close.pct_change()
            beta = 1.2
            lag = (btc.reindex(f.index) * beta - r)
            on = (zb.reindex(f.index).abs() > k) & (np.sign(lag) == np.sign(btc.reindex(f.index))) & (lag.abs() > (btc.reindex(f.index) * beta).abs() * .5)
            fwd = f.open.shift(-1 - h) / f.open.shift(-1) - 1
            x.append((np.sign(btc.reindex(f.index)) * fwd * 1e4)[on].dropna())
        x = pd.concat(x).sort_index()
        print(f"  k{k} h{h}: {tell(x, x.index)}")


def main():
    data = load()
    print({c: (str(f.index[0].date()), str(f.index[-1].date()), len(f)) for c, f in data.items()})
    part_events(data)
    part_noise(data)
    part_hours(data)
    part_lead(data)


if __name__ == "__main__":
    main()
