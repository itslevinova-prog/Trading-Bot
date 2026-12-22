"""Swing lab part 18 (H-050): holdout test of the panic rule on 20 coins that were never used for the search.

Rule fixed before the run: fall of at least 8 % and 4 sigma within 4 hours, buy 5 minutes after the signal bar,
sell when 25 % (or 50 %) of the fall is recovered, at the latest after 12 hours. Costs 0.25 % per round trip.
"""

import itertools

import pandas as pd

from crypto_5m import HOLDOUT, load
from lab16 import tell
from lab17 import account, collect, line, ready


def main():
    seen, new = load(), load(coins=HOLDOUT, name="holdout.pkl")
    print("Holdout:", {c: (str(f.index[0].date()), str(f.index[-1].date())) for c, f in new.items()})
    zs, zn = ready(seen, (36, 48, 60)), ready(new, (36, 48, 60))
    print("\n== HOLDOUT, feste Regel")
    for back in (.25, .5):
        x = collect(new, zn, 48, 4, 144, back, least=.08)
        r, taken = account(x, .1, 1.5)
        line(f"Holdout Ziel{back}", r, f" | {taken / 6.9:.0f} Tr/J Treffer {(x.r > .0025).mean():.0%}")
        print("     ", tell(x.r))
        by = x.groupby("c").r.agg(["count", "mean", lambda v: (v > .0025).mean()]).round(3)
        print("     Coins mit Gewinn nach Kosten:", int((by["mean"] > .0025).sum()), "von", len(by), {c: f"{v['mean'] * 1e4:+.0f}bp/{v['count']:.0f}" for c, v in by.iterrows()})
    both = seen | new
    zb = zs | zn
    print("\n== Alle 36 Coins: Nachbarwerte, je Trade 5 %, hoechstens 150 %, je Haelfte Ziel 25 % und 50 %")
    keep = {}
    for w, k, least in itertools.product((36, 48, 60), (3, 4, 5), (.06, .08, .10, .12)):
        legs = [account(collect(both, zb, w, k, 144, back, least=least), .025, .75)[0] for back in (.25, .5)]
        keep[(w, k, least)] = r = legs[0] + legs[1]
        line(f"w{w} k{k} min{least:.0%}", r)
    x = pd.concat([collect(both, zb, 48, 4, 144, back, least=.08) for back in (.25, .5)]).sort_index()
    print("\n== Feste Regel, alle 36 Coins: Verzug, Kosten, Groesse")
    for delay, cost in itertools.product((1, 3, 6), (.0025, .005)):
        legs = [account(collect(both, zb, 48, 4, 144, back, delay=delay, least=.08), .05, 1., cost)[0] for back in (.25, .5)]
        line(f"{delay * 5} min spaeter, Kosten {cost:.2%}, 10 %/200 %", legs[0] + legs[1])
    for size, cap in ((.05, .5), (.05, 1.), (.1, 1.), (.1, 1.5)):
        legs = [account(collect(both, zb, 48, 4, 144, back, least=.08), size, cap)[0] for back in (.25, .5)]
        line(f"je Trade {2 * size:.0%}, hoechstens {2 * cap:.0%}", legs[0] + legs[1])
    q = x[x.index >= "2026-01-01"]
    print("\n2026 je Monat:", {str(m): f"{(g.r > .0025).sum()}/{len(g)} {g.r.mean() * 1e4:+.0f}bp" for m, g in q.groupby(q.index.to_period("M"))})
    print("Dauer Median", x.n.median() * 5, "min; Trades je Coin-Ausloesung an Tagen:", x.index.normalize().nunique(), "schlechtester Trade", f"{x.r.min():.1%}", "je Jahr Tage", x.groupby(x.index.year).apply(lambda v: v.index.normalize().nunique()).to_dict())


if __name__ == "__main__":
    main()
