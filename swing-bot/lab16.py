"""Swing lab part 16 (H-050): panic reversals in detail, Nasdaq signal on Bitcoin, short-term ranking of coins."""

import itertools
from pathlib import Path
import sys
import warnings

import numpy as np
import pandas as pd
from numba import njit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ldn-nq"))

from crypto_5m import load  # noqa: E402

warnings.filterwarnings("ignore")
PER = (("2020", "2022"), ("2023", "2024"), ("2025", "2026"))


@njit(cache=False)
def snap(O, H, L, C, z, move, k, hold, side, delay, back, stop):
    """After a move beyond k sigma trade against it. Exit after `hold` bars, when `back` of the move is recovered
    (limit order, needs a price beyond it) or at the stop (same bar: stop first). Gross return per trade."""
    out, when, length = [0.0 for _ in range(0)], [0 for _ in range(0)], [0 for _ in range(0)]
    t, T = 1, len(C)
    while t < T - hold - delay - 2:
        if (side > 0 and z[t] < -k) or (side < 0 and z[t] > k):
            a = t + 1 + delay
            entry = O[a]
            size = abs(move[t])
            goal = entry * (1 + side * back * size) if back > 0 else 0.0
            bad = entry * (1 - side * stop * size) if stop > 0 else 0.0
            done, price = a + hold, O[a + hold]
            for j in range(a, a + hold):
                if stop > 0 and ((side > 0 and L[j] <= bad) or (side < 0 and H[j] >= bad)):
                    price = min(bad, O[j]) if side > 0 else max(bad, O[j])
                    done = j
                    break
                if back > 0 and ((side > 0 and H[j] > goal) or (side < 0 and L[j] < goal)):
                    price, done = goal, j
                    break
            out.append(side * (price / entry - 1))
            when.append(a)
            length.append(done - a)
            t = done
        t += 1
    return np.array(out), np.array(when), np.array(length)


def tell(x):
    cells = []
    for a, b in PER:
        q = x[(x.index >= a) & (x.index < str(int(b) + 1))]
        d = q.groupby(q.index.normalize()).mean()
        cells.append(f"{len(q):5d}/{len(d):3d}Tage {q.mean() * 1e4:+5.0f}bp je Tag-Mittel {d.mean() * 1e4:+5.0f} (t{d.mean() / (d.std() or 1) * len(d) ** .5:+.1f}) {(q > 0).mean():.0%}")
    return " | ".join(cells)


def prepare(data):
    out = {}
    for w in (6, 12, 24, 48):
        for c, f in data.items():
            r = f.close.pct_change()
            sd = r.rolling(2016, min_periods=1000).std().shift(1) * w ** .5
            move = f.close.pct_change(w)
            out[(w, c)] = ((move / sd).fillna(0).to_numpy(), move.fillna(0).to_numpy())
    return out


def panic(data):
    ready = prepare(data)
    arrays = {c: tuple(f[k].to_numpy() for k in ("open", "high", "low", "close")) for c, f in data.items()}

    def collect(w, k, h, side, delay=0, back=0., stop=0.):
        parts = []
        for c, f in data.items():
            z, move = ready[(w, c)]
            g, when, length = snap(*arrays[c], z, move, float(k), h, side, delay, back, stop)
            parts.append(pd.DataFrame({"r": g, "c": c, "n": length}, f.index[when]))
        return pd.concat(parts).sort_index()

    print("== Nach Absturz kaufen / nach Sprung shorten, brutto (Kosten 14 bp normal, im Crash eher 30)")
    for side, w, k, h in itertools.product((1, -1), (12, 48), (4, 6, 9), (12, 48)):
        x = collect(w, k, h, side)
        print(f"  {'LONG ' if side > 0 else 'SHORT'} w{w} k{k} h{h}: {tell(x.r)}")
    print("\n== Einstieg spaeter (5 und 15 Minuten), LONG w48 k6 h48 und w12 k6 h48")
    for w, delay in itertools.product((12, 48), (0, 1, 3)):
        print(f"  w{w} +{delay * 5} min: {tell(collect(w, 6, 48, 1, delay).r)}")
    print("\n== Mit Ziel (Anteil der Bewegung zurueck) und Stop, LONG, 5 min spaeter")
    for w, k, back, stop in itertools.product((12, 48), (5, 7), (.25, .5), (0., 1.)):
        x = collect(w, k, 144, 1, 1, back, stop)
        print(f"  w{w} k{k} Ziel{back} Stop{stop}: {tell(x.r)} | Dauer {x.n.median() * 5:.0f} min")
    print("\n== Klumpen: LONG w48 k6 h48 je Jahr, Zahl der Tage, Anteil der drei besten Tage")
    x = collect(48, 6, 48, 1, 1).r
    for y, q in x.groupby(x.index.year):
        d = q.groupby(q.index.normalize()).sum().sort_values(ascending=False)
        print(f"  {y}: {len(q)} Trades an {len(d)} Tagen, {q.mean() * 1e4:+.0f} bp, Treffer {(q > 0).mean():.0%}, beste 3 Tage {d.head(3).sum() / q.sum() if q.sum() else 0:.0%} des Gewinns, beste {[(str(i.date()), round(v, 2)) for i, v in d.head(3).items()]}, schlechteste {[(str(i.date()), round(v, 2)) for i, v in d.tail(2).items()]}")
    print("\n== Portfolio aus 36 Nachbarregeln (w 12/24/48, k 4/5/6/8, h 12/24/48), je Trade 20 % vom Konto, hoechstens 100 %, 0,15 % je Seite")
    for side in (1, -1):
        for delay in (0, 1):
            curves = []
            for w, k, h in itertools.product((12, 24, 48), (4, 5, 6, 8), (12, 24, 48)):
                x = collect(w, k, h, side, delay)
                open_until, day = [], {}
                for ts, r, n in zip(x.index, x.r, x.n):
                    open_until = [u for u in open_until if u > ts]
                    if len(open_until) >= 5:
                        continue
                    open_until.append(ts + pd.Timedelta(minutes=5 * n))
                    day[ts.normalize()] = day.get(ts.normalize(), 0) + .2 * (r - .003)
                curves.append(pd.Series(day))
            r = pd.concat(curves, axis=1).fillna(0).mean(axis=1).reindex(pd.date_range("2020-02-01", "2026-12-20")).fillna(0)
            c = (1 + r).cumprod()
            print(f"  {'LONG' if side > 0 else 'SHORT'} +{delay * 5}min: " + " ".join(f"{y % 100}:{((1 + q).prod() - 1) * 100:+.1f}%" for y, q in r.groupby(r.index.year)) + f" | DD {(1 - c / c.cummax()).max():.1%}")


def nasdaq_on_bitcoin(data):
    print("\n== Claude-Trades auf Nasdaq: gleiche Zeit, gleiche Richtung in BTC / ETH / SOL statt NQ (netto 0,14 %)")
    import claude
    f = pd.read_csv("history/usatechidxusd.csv.gz", header=None)
    f = f[f[0] >= pd.Timestamp("2020-01-01", tz="UTC").timestamp()]
    history, trades = [], []
    for day, start, session in claude.session_days([(int(a), *rest) for a, *rest in f.itertuples(index=False, name=None)]):
        trades += claude.trade_session(start, session, history, 1e7)
        history.append(claude.profile(start, session))
    t = pd.DataFrame(trades)
    sign = np.where(t.side == "long", 1, -1)
    a, b = pd.to_datetime(t.entry_ts, unit="s"), pd.to_datetime(t.exit_ts, unit="s")
    nq = pd.Series(sign * (t.exit / t.entry - 1).to_numpy(), a)
    print("  NQ selbst brutto:", tell(nq))
    for c in ("BTC", "ETH", "SOL"):
        o = data[c].open.reindex(pd.date_range(data[c].index[0], data[c].index[-1], freq="5min")).ffill()
        x = pd.Series(sign * (o.reindex(b.dt.ceil("5min")).to_numpy() / o.reindex(a.dt.ceil("5min")).to_numpy() - 1), a).dropna()
        print(f"  {c} brutto: {tell(x)}")


def ranking(data):
    print("\n== Rangfolge der 16 Coins: Verlierer kaufen, Gewinner shorten (Umkehr), je Bildung/Haltedauer in Stunden, brutto je Umschlag in bp")
    P = pd.DataFrame({c: f.open.resample("1h").first() for c, f in data.items()})
    for form, hold in itertools.product((1, 4, 12, 24), (1, 4, 12, 24)):
        z = (P / P.shift(form) - 1).shift(0).rank(axis=1, pct=True)
        w = (z <= .25).astype(float).div((z <= .25).sum(axis=1), axis=0) - (z > .75).astype(float).div((z > .75).sum(axis=1), axis=0)
        fwd = P.shift(-hold) / P - 1
        r = ((w * fwd).sum(axis=1) / 2)[::hold]
        print(f"  {form:2d}h/{hold:2d}h " + " | ".join(f"{r[a:b].mean() * 1e4:+5.1f}bp t{r[a:b].mean() / r[a:b].std() * len(r[a:b]) ** .5:+.1f}" for a, b in PER))


if __name__ == "__main__":
    data = load()
    panic(data)
    ranking(data)
    nasdaq_on_bitcoin(data)
