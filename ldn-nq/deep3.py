"""Deep lab part 3: ideas beyond one session (overnight, daily rules) and position sizing for claude.

Daily rules hold NQ from one session close or open to the next. Dukascopy closes at
16:00 New York time; costs as in part 2. Same periods: search 2012-18, validation 2019-22, final 2023-26.
"""

import sys
import warnings

import numpy as np
import pandas as pd

from deep_core import INDICES, NQ, Market, allow_trend, noise, run, show, stats

warnings.filterwarnings("ignore")
PERIODS = ((2012, 2018), (2019, 2022), (2023, 2026))


def cells(m, r):
    out = []
    for a, b in PERIODS:
        s = stats(r[(m.years >= a) & (m.years <= b)])
        out.append(f"{s['sharpe']:+.2f}/{s['sum']:+5.0f}R")
    return " ".join(out)


def daily_rules(m):
    """name -> (position held overnight close->open, position held open->close), decided with known data."""
    close = pd.Series(m.last)
    high, low = pd.Series(m.H.max(1)), pd.Series(m.L.min(1))
    ibs = ((close - low) / (high - low)).fillna(0.5)
    ret = close.pct_change()
    up = ret.clip(lower=0).rolling(2).mean()
    rsi2 = (100 * up / (up + (-ret.clip(upper=0)).rolling(2).mean())).fillna(50)
    one = pd.Series(1.0, index=close.index)
    rules = {"immer long": one}
    for n in (20, 50, 100, 200):
        rules[f"long ueber SMA{n}"] = (close > close.rolling(n).mean()).astype(float)
        rules[f"long/short SMA{n}"] = np.sign(close - close.rolling(n).mean())
    for n in (20, 60, 120, 250):
        rules[f"long/flach Momentum{n}"] = (close > close.shift(n)).astype(float)
    for q in (0.1, 0.2, 0.3):
        rules[f"long nach schwachem Schluss IBS<{q}"] = (ibs < q).astype(float)
        rules[f"IBS<{q} und ueber SMA200"] = ((ibs < q) & (close > close.rolling(200).mean())).astype(float)
        rules[f"short nach starkem Schluss IBS>{1 - q:.1f}"] = -(ibs > 1 - q).astype(float)
    for x in (5, 10, 20):
        rules[f"RSI2<{x}"] = (rsi2 < x).astype(float)
        rules[f"RSI2<{x} und ueber SMA200"] = ((rsi2 < x) & (close > close.rolling(200).mean())).astype(float)
    down3 = (ret < 0) & (ret.shift(1) < 0) & (ret.shift(2) < 0)
    rules["long nach 3 Minustagen"] = down3.astype(float)
    return rules


def daily_results(m):
    c = m.cost / 1e4
    unit = m.unit
    night = np.concatenate([[0], m.open[1:] - m.last[:-1]])       # held since yesterday's close
    session = m.last - m.open
    out = {}
    for name, pos in daily_rules(m).items():
        p = np.nan_to_num(pos.shift(1).to_numpy())                # yesterday's signal
        valid = unit > 0
        cost = 2 * c * m.open
        full_change = np.abs(np.diff(np.concatenate([[0], p])))
        with np.errstate(all="ignore"):
            out[f"{name} [nur Nacht]"] = np.where(valid, (p * night - np.abs(p) * cost) / unit, 0)
            out[f"{name} [nur Tag]"] = np.where(valid, (p * session - np.abs(p) * cost) / unit, 0)
            out[f"{name} [Tag+Nacht]"] = np.where(valid, (p * (night + session) - full_change * c * m.open) / unit, 0)
    return out


def main(folder):
    markets = {name: Market(name, folder) for name in INDICES}
    m = markets[NQ]
    base, _ = run(m, noise(m))
    results = {name: daily_results(x) for name, x in markets.items()}
    names = list(results[NQ])
    rank = sorted(names, key=lambda n: -stats(results[NQ][n][m.years <= 2018])["sharpe"])
    print(f"{len(names)} Tagesregeln, Sharpe/Summe je Zeitraum 12-18 | 19-22 | 23-26, sortiert nach 12-18")
    print(f"{'claude':52s} {cells(m, base)}")
    for n in rank:
        r = results[NQ][n]
        print(f"{n:52s} {cells(m, r)} | DD {stats(r)['dd']:.0f}R | Gleichlauf {np.corrcoef(r, base)[0, 1]:+.2f} | "
              + " ".join(f"{k[:6]} {cells(markets[k], results[k][n])}" for k in INDICES[1:3]))

    print("\n== claude auf mehreren Maerkten zusammen (gleiches Risiko, Summe durch Anzahl)")
    series = {k: pd.Series(run(x, noise(x))[0], index=x.days) for k, x in markets.items()}
    for combo in (INDICES[:1], INDICES[:2], INDICES[:3], INDICES):
        frame = pd.concat([series[k] for k in combo], axis=1).fillna(0).sort_index()
        r = frame.mean(1)
        yrs = np.array([int(d[:4]) for d in r.index])
        print(f"{'+'.join(k[:6] for k in combo):32s} " + " | ".join(show(r[(yrs >= a) & (yrs <= b)].to_numpy()) for a, b in PERIODS))
    print(pd.concat(series, axis=1).corr().round(2).to_string())

    print("\n== Risikosteuerung fuer claude (nur Groesse, Einstiege gleich)")
    r = base
    curve = np.cumsum(r)
    rel = m.unit / m.prev
    med = pd.Series(rel).rolling(250, min_periods=60).median().to_numpy()
    sma = pd.Series(curve).rolling(100).mean().to_numpy()
    above = np.concatenate([[True], (curve > sma)[:-1]])
    options = {"immer gleich": np.ones(m.D), "Pause wenn eigene Kurve unter 100-Tage-Schnitt": np.nan_to_num(above.astype(float), nan=1),
               "halb wenn Kurve unter Schnitt": np.where(above, 1, 0.5),
               "doppelt bei Unruhe": np.where(rel > med, 1.5, 0.75),
               "halb gegen 50-Tage-Trend": None}
    for name, w in options.items():
        if w is None:
            side = m.trend(50)
            with_, _ = run(m, noise(m), allow_trend(side))
            against, _ = run(m, noise(m), allow_trend(-side))
            q = with_ + 0.5 * against
        else:
            q = r * w
        print(f"{name:50s} {cells(m, q)} | DD {stats(q)['dd']:.0f}R t={stats(q)['t']:+.2f}")
    print("\n== Nachbarschaft von claude: ist die Einstellung ein Zufallsgipfel?")
    for look in (5, 7, 10, 14, 20, 30, 45, 60, 90):
        print(f"Rueckblick {look:3d}: " + "  ".join(f"x{mult}: {cells(m, run(m, noise(m, look, mult))[0])}" for mult in (0.8, 1.0, 1.2)))
    for step in (5, 10, 15, 30, 60):
        print(f"alle {step:3d} Min.: {cells(m, run(m, noise(m, step=step))[0])}")
    for stop in (0.15, 0.25, 0.35, 0.5, 0.75, 1, 1.5, 9):
        print(f"Stop {stop:4}: {cells(m, run(m, noise(m), stop=stop)[0])}")
    for shift in (1, 2, 5, 10):
        sig = noise(m)
        late = (sig[0] + shift,) + sig[1:]
        ok = late[0] < m.M - 1
        r, _ = run(m, (late[0][ok], late[1][:, ok], late[2][:, ok], late[3][:, ok]))
        print(f"Ausfuehrung {shift:2d} Min. zu spaet: {cells(m, r)}")


if __name__ == "__main__":
    main(sys.argv[1])
