"""Swing lab part 20 (H-051): size of the panic positions by depth of the fall and number of falling coins.

Rule set before the run: adopted only if return and return per draw-down improve in 2020-2022 and in 2023-2026,
on the search coins and on the holdout coins.
"""

from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "mix-bot"), str(ROOT / "ldn-nq")]

import book  # noqa: E402
from check_day import coins, simulate  # noqa: E402
import panic  # noqa: E402


def part(e, a, b):
    c = e[a:b]
    r = c.pct_change().dropna()
    dd = (1 - c / c.cummax()).max()
    y = (c.iloc[-1] / c.iloc[0]) ** (365 / len(c)) - 1
    return f"{y:+6.1%}/J DD {dd:5.1%} S {r.mean() / r.std() * 365 ** .5:.2f}"


def main():
    frames, seen, unseen = coins()
    span = lambda fs: panic.all_events(fs, {}, min(int(f.index[0]) for f in fs.values()), max(int(f.index[-1]) for f in fs.values()))  # noqa: E731
    sets = {"alle": frames, "Suche": {c: f for c, f in frames.items() if c in seen}, "Holdout": {c: f for c, f in frames.items() if c in unseen}}
    sets = {k: span(v) for k, v in sets.items()}
    flat = lambda fall, many: 1.  # noqa: E731
    ideas = {"bisher (immer gleich)": flat, "nach Tiefe": lambda f, n: min(2.5, f / .12), "nach Tiefe, max 1,5": lambda f, n: min(1.5, f / .12), "nach Tiefe, max 4": lambda f, n: min(4, f / .12),
             "halb bei 1-2 Coins": lambda f, n: .5 if n <= 2 else 1., "nie bei 1-2 Coins": lambda f, n: 0. if n <= 2 else 1., "Tiefe + halb bei 1-2": lambda f, n: min(2.5, f / .12) * (.5 if n <= 2 else 1.),
             "Tiefe + nie bei 1-2": lambda f, n: min(2.5, f / .12) * (n > 2)}
    for limit in (1.5, 2.):
        print(f"\n== Obergrenze {limit:g}x Konto: 2020-22 || 2023-26 || nur 2025-26")
        for name, events in sets.items():
            for label, rule in ideas.items():
                book.weight = rule
                a, e = simulate(events, {}, (0., limit))
                t = pd.DataFrame(a["closed"])
                e = pd.concat([pd.Series({e.index[0] - pd.Timedelta(days=1): book.START_BALANCE}), e])
                r = e.pct_change().dropna()
                years = " ".join(f"{y % 100}:{((1 + q).prod() - 1) * 100:+.0f}" for y, q in r.groupby(r.index.year))
                t = t[t["size"] > 0]
                print(f"{name:8s} {label:24s} {part(e, '2020', '2022')} || {part(e, '2023', '2026')} || {part(e, '2025', '2026')} | {years} | {(t.pnl > 0).mean():.0%} schlechtester Tag {e.pct_change().min():+.1%}", flush=True)


if __name__ == "__main__":
    main()
