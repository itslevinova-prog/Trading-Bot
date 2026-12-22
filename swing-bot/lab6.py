"""Swing lab part 6 (H-048): funding harvest as the live bot can do it - short on Hyperliquid, spot on Binance.

Same simulator as part 5. Entry thresholds are per day. Selection on 2023-2024, check on 2025-2026.
"""

import glob
import itertools
import warnings

import numpy as np
import pandas as pd

from crypto_data import listing  # noqa: F401
from lab5 import harvest
from spot_data import spot

warnings.filterwarnings("ignore")


def hyperliquid(folder="hl"):
    out = {}
    for f in sorted(glob.glob(f"{folder}/hl*.pkl")):
        out |= pd.read_pickle(f)
    return out


def matrices():
    h, s = hyperliquid(), spot("crypto")
    pair = {}
    for name in h:
        for perp, f in ((f"{name}USDT", 1.0), (f"1000{name[1:]}USDT", 1.0) if name.startswith("k") else (f"{name}USDT", 1.0)):
            if perp in s:
                pair[name] = s[perp]
    names = sorted(pair)
    idx = pd.date_range("2023-05-01", max(v.index[-1] for v in pair.values()))
    # bar of day d closes at d+1 00:00; funding of the hours of day d is paid at 01:00 d .. 00:00 d+1
    P = pd.DataFrame({n: h[n][0].close.reindex(idx) for n in names})
    V = pd.DataFrame({n: (h[n][0].volume * h[n][0].close).reindex(idx) for n in names}).fillna(0)
    F = pd.DataFrame({n: h[n][1].rate.groupby((h[n][1].index - pd.Timedelta(minutes=30)).normalize()).sum().reindex(idx) for n in names})
    S = pd.DataFrame({n: pair[n].close.reindex(idx) for n in names})
    SQ = pd.DataFrame({n: pair[n].quote.reindex(idx) for n in names}).fillna(0)
    med = (P / S).median()
    good = med[(med > .8) & (med < 1.25)].index
    print(len(h), "Hyperliquid-Perps,", len(names), "mit Binance-Spot, passend", len(good), "Zeitraum", idx[0].date(), idx[-1].date())
    P, S, F, V, SQ = P[good], S[good], F[good], V[good], SQ[good]
    P = P.where((P / S - 1).abs() < .25)
    return S, SQ, P, F, V


def main():
    S, SQ, P, F, V = matrices()
    idx = S.index
    arr = lambda x: x.to_numpy(float)  # noqa: E731
    liquid = np.minimum(V.rolling(14, min_periods=5).mean(), SQ.rolling(14, min_periods=5).mean())
    for y in ("2023", "2024", "2025", "2026"):
        print(y, f"Funding je Tag im Schnitt {np.nanmean(arr(F.loc[y])) * 100:.3f}%, Median {np.nanmedian(arr(F.loc[y])) * 100:.3f}%, Coins mit >0,1%/Tag {np.nanmean(arr(F.loc[y]) > .001):.0%}")
    rows, store = [], {}
    quarters = pd.PeriodIndex(idx, freq="Q")
    for window, enter, leave, places, floor, cost in itertools.product((1, 3, 5, 7), (.0003, .0005, .001, .002), (0.0, .0001, .0003), (5, 10, 20), (2e5, 1e6, 5e6), (.0015, .003)):
        sig = F.rolling(window, min_periods=window).mean()
        eq, pnl, when, days, coin = harvest(arr(S), arr(P), arr(F.fillna(0)), arr(sig), (liquid > floor).to_numpy(), enter, leave, places, .75 / places, cost, .01)
        if len(pnl) < 30:
            continue
        e = pd.Series(eq, index=idx)
        early = when < (idx < "2025").sum()
        key = (window, enter, leave, places, floor, cost)
        store[key] = (e, pnl, when, days, coin)
        a, b = e[:"2024"], e["2025":]
        rows.append(dict(zip(("window", "enter", "leave", "places", "floor", "cost"), key)) | dict(n=len(pnl), win0=(pnl[early] > 0).mean(), win1=(pnl[~early] > 0).mean() if (~early).any() else np.nan, avg0=pnl[early].mean(), avg1=pnl[~early].mean() if (~early).any() else np.nan,
                    ann0=(a.iloc[-1] / a.iloc[0]) ** (365 / len(a)) - 1, ann1=(b.iloc[-1] / b.iloc[0]) ** (365 / len(b)) - 1, dd=(1 - e / e.cummax()).max(), worst=pnl.min(), days=days.mean()))
    t = pd.DataFrame(rows)
    for col in ("window", "enter", "leave", "places", "floor", "cost"):
        for v, q in t.groupby(col):
            print(f"  {col} {v}: Treffer {q.win0.mean():.0%}/{q.win1.mean():.0%}, je Trade {q.avg0.mean() * 100:+.2f}/{q.avg1.mean() * 100:+.2f}%, Jahr {q.ann0.mean() * 100:+.1f}/{q.ann1.mean() * 100:+.1f}%, DD {q.dd.mean():.1%}, {q.days.mean():.0f}T")
    q = t[t.cost == .003]
    print("Rangkorrelation 23-24 -> 25-26:", round(q.ann0.corr(q.ann1, method="spearman"), 2))
    for title, key in (("nach Rendite 23-24", "ann0"), ("nach Rendite 25-26 (nur zum Vergleich)", "ann1")):
        print("Beste", title, "Kosten 0,3 % je Seite")
        for _, r in q.sort_values(key, ascending=False).head(8).iterrows():
            e, pnl, when, days, coin = store[(r.window, r.enter, r.leave, r.places, r.floor, r.cost)]
            by = " ".join(f"{str(k)[2:]}:{(v.iloc[-1] / v.iloc[0] - 1) * 100:+.1f}" for k, v in e.groupby(quarters))
            print(f"  Fenster{r.window:.0f} rein>{r.enter:.2%} raus<{r.leave:.2%} Plaetze{r.places:.0f} Umsatz>{r.floor / 1e6:.1f}M: {r.win0:.0%}/{r.win1:.0%} Treffer, {r.n:.0f} Trades, {r.days:.0f}T, je Trade {r.avg0 * 100:+.2f}/{r.avg1 * 100:+.2f}%, Jahr {r.ann0 * 100:+.1f}/{r.ann1 * 100:+.1f}%, schlechtester {r.worst:+.1%}, DD {r.dd:.1%} | {by}")


if __name__ == "__main__":
    main()
