"""Swing lab part 19 (H-051): where does the day-trading account lose, and does smarter sizing help?

Nasdaq: ideas are chosen on 2012-2020 only and checked on 2021-2026. Crypto: search coins and holdout coins separately.
"""

from pathlib import Path
import sys
import warnings

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "mix-bot"), str(ROOT / "ldn-nq")]

import claude  # noqa: E402
from check_day import coins  # noqa: E402
import panic  # noqa: E402

warnings.filterwarnings("ignore")
PER = (("2012", "2016"), ("2017", "2020"), ("2021", "2023"), ("2024", "2026"))


def nasdaq_trades():
    f = pd.read_csv("history/usatechidxusd.csv.gz", header=None)
    history, rows, closes = [], [], []
    for day, start, session in claude.session_days([(int(a), *rest) for a, *rest in f.itertuples(index=False, name=None)]):
        if len(history) >= 14:
            unit = np.mean([h["move"] for h in history[-14:]]) / session[0][1]
            slow = np.mean([h["move"] / h["close"] for h in history[-100:]])
            made = claude.trade_session(start, session, history, 1e9)
            for i, t in enumerate(made):
                sign = 1 if t["side"] == "long" else -1
                row = dict(day=pd.Timestamp(day), side=sign, r=sign * (t["exit"] / t["entry"] - 1) - .00003, unit=unit, slow=slow, nth=i, minute=(t["entry_ts"] - start) / 60,
                           gap=sign * (session[0][1] / history[-1]["close"] - 1) / unit, stop=t["exit_reason"] == "stop", dist=abs(t["entry"] / session[0][1] - 1) / unit)
                for n in (20, 50, 100, 200):
                    row[f"t{n}"] = sign * np.sign(closes[-1] - np.mean(closes[-n:])) if len(closes) >= n else 0
                row["yesterday"] = sign * np.sign(closes[-1] - closes[-2])
                rows.append(row)
        history.append(claude.profile(start, session))
        closes.append(session[-1][4])
    return pd.DataFrame(rows)


def cells(t, col="r"):
    out = []
    for a, b in PER:
        q = t[(t.day >= a) & (t.day < str(int(b) + 1))]
        out.append(f"{len(q):4d} {q[col].mean() * 1e4:+5.1f}bp t{q[col].mean() / (q[col].std() or 1) * max(len(q), 1) ** .5:+4.1f} {(q[col] > 0).mean():.0%}")
    return " | ".join(out)


def curve(t, lev):
    d = (t.r * lev).groupby(t.day).sum().reindex(pd.bdate_range("2012-02-01", "2026-12-18")).fillna(0)
    parts = []
    for a, b in (("2012", "2020"), ("2021", "2026")):
        q = d[a:b]
        c = (1 + q).cumprod()
        parts.append(f"{(c.iloc[-1] ** (252 / len(q)) - 1) * 100:+.1f}%/J S {q.mean() / q.std() * 252 ** .5:.2f} DD {(1 - c / c.cummax()).max():.0%}")
    return " || ".join(parts) + f" | Einsatz im Schnitt {lev.mean() if hasattr(lev, 'mean') else lev:.2f}x, max {lev.max() if hasattr(lev, 'max') else lev:.1f}x"


def nasdaq():
    t = nasdaq_trades()
    print("== Nasdaq, Claude-Regel, netto je Trade:", " / ".join(f"{a}-{b}" for a, b in PER))
    print(f"{'alle':34s} {cells(t)}")
    groups = {
        "long": t.side > 0, "short": t.side < 0, "erster Trade": t.nth == 0, "zweiter Trade": t.nth == 1, "dritter und mehr": t.nth >= 2,
        "Einstieg bis 10:30": t.minute <= 60, "10:31-12:00": (t.minute > 60) & (t.minute <= 150), "12:01-14:00": (t.minute > 150) & (t.minute <= 270), "nach 14:00": t.minute > 270,
        "mit Trend 20": t.t20 > 0, "gegen Trend 20": t.t20 < 0, "mit Trend 50": t.t50 > 0, "gegen Trend 50": t.t50 < 0, "mit Trend 200": t.t200 > 0, "gegen Trend 200": t.t200 < 0,
        "ruhig (Bewegung < 0,7 x lang)": t.unit < .7 * t.slow, "normal": (t.unit >= .7 * t.slow) & (t.unit <= 1.3 * t.slow), "unruhig (> 1,3 x lang)": t.unit > 1.3 * t.slow,
        "Gap in Richtung": t.gap > .25, "Gap dagegen": t.gap < -.25, "kein Gap": t.gap.abs() <= .25, "wie gestern": t.yesterday > 0, "gegen gestern": t.yesterday < 0,
        "Montag": t.day.dt.weekday == 0, "Dienstag": t.day.dt.weekday == 1, "Mittwoch": t.day.dt.weekday == 2, "Donnerstag": t.day.dt.weekday == 3, "Freitag": t.day.dt.weekday == 4,
        "weit weg (> 1,2)": t.dist > 1.2, "nah (< 0,6)": t.dist < .6}
    for name, m in groups.items():
        print(f"{name:34s} {cells(t[m])}")
    print("\n== Groesse nach Schwankung (gleicher Einsatz im Schnitt 2012-20) und Trend; 2012-2020 || 2021-2026")
    early = t.day < "2021"
    fit = lambda w, cap: (w * 3 / w[early].mean()).clip(upper=cap)  # noqa: E731
    print(f"{'fest 3x':40s} {curve(t, pd.Series(3., t.index))}")
    for cap in (4, 5, 6):
        print(f"{'umgekehrt zur Schwankung, max ' + str(cap):40s} {curve(t, fit(1 / t.unit, cap))}")
        print(f"{'Wurzel der Schwankung, max ' + str(cap):40s} {curve(t, fit(1 / t.unit ** .5, cap))}")
    for n in (20, 50, 100, 200):
        for on, off in ((4, 2), (4, 1), (4, 0), (5, 1)):
            print(f"{f'Trend {n}: mit {on}x, gegen {off}x':40s} {curve(t, pd.Series(np.where(t[f't{n}'] > 0, on, off).astype(float), t.index))}")
    both = pd.Series(np.where(t.t50 > 0, 4., 2.), t.index)
    print(f"{'Schwankung und Trend 50':40s} {curve(t, fit(both / t.unit, 5))}")
    t.to_pickle("daily/nq_trades.pkl")


def crypto():
    frames, seen, unseen = coins()
    rows, falls = [], {c: panic.signal(f) for c, f in frames.items()}
    count = pd.concat([pd.Series(falls[c] > 0, frames[c].index) for c in frames], axis=1).fillna(False).sum(axis=1)
    day_low = {c: f.Close / f.Close.shift(288) - 1 for c, f in frames.items()}
    btc = frames["BTC"].Close
    btc_trend = btc > btc.rolling(288 * 50).mean()
    btc_move = btc / btc.shift(48) - 1
    for c, f in frames.items():
        for back in panic.GOALS:
            leg = {"open": None, "after": None, "back": back}
            ev = panic.advance(f, falls[c], leg, int(f.index[0]), int(f.index[-1]))
            for a, b in zip(ev[::2], ev[1::2]):
                sig = a[1] - 600
                rows.append(dict(day=pd.Timestamp(a[1], unit="s"), c=c, back=back, r=b[2] / a[2] - 1 - .0025, fall=a[4], many=count.get(sig, 0), day_fall=day_low[c].get(sig, 0), btc=btc_move.get(sig, 0), up=bool(btc_trend.get(sig, False)), new=c in unseen, hours=(b[1] - a[1]) / 3600))
    t = pd.DataFrame(rows)
    per = (("2020", "2022"), ("2023", "2024"), ("2025", "2026"))

    def tell(q):
        out = []
        for a, b in per:
            z = q[(q.day >= a) & (q.day < str(int(b) + 1))]
            d = z.r.groupby(z.day.dt.normalize()).mean()
            out.append(f"{len(z):5d}/{len(d):3d}T {z.r.mean() * 1e4:+5.0f}bp Tag {d.mean() * 1e4:+5.0f} t{d.mean() / (d.std() or 1) * max(len(d), 1) ** .5:+4.1f} {(z.r > 0).mean():.0%}")
        return " | ".join(out)

    print("\n== Panik-Kaeufe netto nach Merkmalen, 2020-22 | 2023-24 | 2025-26")
    print(f"{'alle':34s} {tell(t)}")
    groups = {"Suche": ~t.new, "Holdout": t.new, "Absturz 10-12 %": t.fall < .12, "12-16 %": (t.fall >= .12) & (t.fall < .16), "16-25 %": (t.fall >= .16) & (t.fall < .25), "ueber 25 %": t.fall >= .25,
              "nur 1-2 Coins": t.many <= 2, "3-10 Coins": (t.many > 2) & (t.many <= 10), "ueber 10 Coins": t.many > 10, "Bitcoin faellt > 4 %": t.btc < -.04, "Bitcoin 1-4 %": (t.btc >= -.04) & (t.btc < -.01), "Bitcoin ruhig": t.btc >= -.01,
              "Bitcoin ueber 50T": t.up, "Bitcoin unter 50T": ~t.up, "24h schon > 20 % tiefer": t.day_fall < -.2, "24h weniger als 12 %": t.day_fall > -.12, "Ziel 25 %": t.back == .25, "Ziel 50 %": t.back == .5}
    for name, m in groups.items():
        print(f"{name:34s} {tell(t[m])}")
    t.to_pickle("daily/panic_trades.pkl")


if __name__ == "__main__":
    nasdaq()
    crypto()
