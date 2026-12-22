"""Swing lab part 17 (H-050): an account from panic buying of coins plus the Claude rule on the Nasdaq, year by year."""

import itertools
from pathlib import Path
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ldn-nq"))

from crypto_5m import load  # noqa: E402
from lab16 import snap, tell  # noqa: E402

warnings.filterwarnings("ignore")
IDX = pd.date_range("2020-02-01", "2026-12-20")


def ready(data, windows):
    out = {}
    for c, f in data.items():
        r = f.close.pct_change()
        sd = r.rolling(2016, min_periods=1000).std().shift(1)
        for w in windows:
            move = f.close.pct_change(w)
            # sigma as known before the window starts, so the crash itself does not hide its own size
            out[(w, c, "now")] = ((move / (sd * w ** .5)).fillna(0).to_numpy(), move.fillna(0).to_numpy())
            out[(w, c, "before")] = ((move / (sd.shift(w) * w ** .5)).fillna(0).to_numpy(), move.fillna(0).to_numpy())
    return out


def collect(data, zs, w, k, hold, back, delay=1, stop=0., base="now", least=0.):
    parts = []
    for c, f in data.items():
        z, move = zs[(w, c, base)]
        z = np.where(move < -least, z, 0.)
        g, when, n = snap(*(f[x].to_numpy() for x in ("open", "high", "low", "close")), z, move, float(k), hold, 1, delay, back, stop)
        parts.append(pd.DataFrame({"r": g, "c": c, "n": n}, f.index[when]))
    return pd.concat(parts).sort_index()


def account(x, size, cap, cost=.0025):
    """Every trade gets `size` of the account while the open sum stays below `cap`. Daily returns by exit day."""
    active, day, taken = [], {}, 0
    for ts, r, n in zip(x.index, x.r, x.n):
        active = [u for u in active if u > ts]
        if (len(active) + 1) * size > cap + 1e-9:
            continue
        end = ts + pd.Timedelta(minutes=5 * int(n) + 1)
        active.append(end)
        taken += 1
        day[end.normalize()] = day.get(end.normalize(), 0) + size * (r - cost)
    return pd.Series(day).reindex(IDX).fillna(0), taken


def line(name, r, extra=""):
    c, m = (1 + r).cumprod(), (1 + r).resample("ME").prod() - 1
    used = m[m != 0]
    print(f"{name:44s} " + " ".join(f"{y % 100}:{((1 + q).prod() - 1) * 100:+.0f}" for y, q in r.groupby(r.index.year)) +
          f" | {(c.iloc[-1] ** (365 / len(r)) - 1) * 100:+.1f}%/J S {r.mean() / r.std() * 365 ** .5:.2f} DD {(1 - c / c.cummax()).max():.0%} Monate+ {(used > 0).mean():.0%} schlechtester Tag {r.min():.1%} Monat {m.min():.1%}{extra}", flush=True)


def claude_days():
    import claude
    f = pd.read_csv("history/usatechidxusd.csv.gz", header=None)
    f = f[f[0] >= pd.Timestamp("2020-01-01", tz="UTC").timestamp()]
    history, rows = [], []
    for day, start, session in claude.session_days([(int(a), *rest) for a, *rest in f.itertuples(index=False, name=None)]):
        for t in claude.trade_session(start, session, history, 1e7):
            rows.append((pd.Timestamp(day), (1 if t["side"] == "long" else -1) * (t["exit"] / t["entry"] - 1) - .00003, (t["exit_ts"] - t["entry_ts"]) / 60))
        history.append(claude.profile(start, session))
    return pd.DataFrame(rows, columns=["day", "r", "minutes"])


def main():
    data = load()
    zs = ready(data, (24, 36, 48, 72))
    print("== Nachbarregeln, 10 % je Trade, hoechstens 150 %, 5 min Verzug, 0,25 % Kosten; Sigma 'now' oder 'before' (vor dem Absturz)")
    curves = {}
    for base, w, k, back, hold in itertools.product(("now", "before"), (24, 48, 72), (4, 5, 6), (.25, .5), (72, 144)):
        x = collect(data, zs, w, k, hold, back, base=base)
        r, taken = account(x, .1, 1.5)
        curves[(base, w, k, back, hold)] = r
        line(f"{base} w{w} k{k} Ziel{back} max{hold // 12}h", r, f" | {taken / 6.9:.0f} Tr/J Treffer {(x.r > .0025).mean():.0%}")
    for base in ("now", "before"):
        line(f"MITTEL {base}", pd.concat([v for q, v in curves.items() if q[0] == base], axis=1).mean(axis=1))
    print("\n== Zusatzbedingung: Absturz mindestens x % (deckt die Kosten)")
    for base, least, back in itertools.product(("now", "before"), (.03, .05, .08), (.25, .5)):
        k = 4
        x = collect(data, zs, 48, k, 144, back, base=base, least=least)
        r, taken = account(x, .1, 1.5)
        line(f"{base} w48 k{k} min{least:.0%} Ziel{back}", r, f" | {taken / 6.9:.0f} Tr/J Treffer {(x.r > .0025).mean():.0%}")
        print("       ", tell(x.r))
    t = claude_days()
    nq = t.groupby("day").r.sum().reindex(IDX).fillna(0)
    print(f"\n== Nasdaq (Claude-Regel): {len(t) / 6.97:.0f} Trades/Jahr, Dauer Median {t.minutes.median():.0f} min, Treffer {(t.r > 0).mean():.0%}")
    for lev in (1, 2, 3):
        line(f"Nasdaq {lev}x", nq * lev)
    mean = pd.concat([v for q, v in curves.items() if q[0] == "now"], axis=1).mean(axis=1)
    print("Korrelation Tage", round(nq.corr(mean), 2))
    for lev, m in ((2, 1), (3, 1), (3, 2), (4, 2)):
        line(f"Nasdaq {lev}x + Panik-Mittel x{m}", nq * lev + mean * m)


if __name__ == "__main__":
    main()
