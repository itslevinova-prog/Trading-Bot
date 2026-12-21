"""Deep lab part 5: AI filter for claude, interplay with the night leg, and what one year may look like."""

import sys
import warnings

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from deep4 import account, cells, night, yearly
from deep_core import NQ, Market, noise, run, show, stats

warnings.filterwarnings("ignore")


def features(m, es):
    """State at the first claude entry of the day; only data up to that minute."""
    decide, want, _, _ = noise(m)
    has = (want != 0).any(1)
    k = (want != 0).argmax(1)
    rows = np.arange(m.D)
    minute = decide[k]
    side = want[rows, k].astype(float)
    price, vwap = m.C[rows, minute], m.vwap[rows, minute]
    usual = m.usual(14)[rows, minute]
    band = np.where(side > 0, np.fmax(m.open, m.prev) * (1 + usual), np.fmin(m.open, m.prev) * (1 - usual))
    ret = pd.Series(m.last).pct_change().shift(1).to_numpy()
    rel = m.unit / m.prev
    high = np.array([m.H[d, :minute[d] + 1].max() for d in rows])
    low = np.array([m.L[d, :minute[d] + 1].min() for d in rows])
    last30 = price - m.O[rows, np.maximum(minute - 29, 0)]
    es_at = pd.Series(np.arange(es.D), index=es.days).reindex(m.days)
    es_out = np.zeros(m.D)
    known = es_at.notna().to_numpy()
    j = es_at[known].astype(int).to_numpy()
    q = minute[known]
    es_out[known] = np.nan_to_num((es.C[j, q] / es.open[j] - 1) / es.usual(14)[j, q]) * side[known]
    volume = m.V.cumsum(1)
    usual_volume = pd.DataFrame(volume).rolling(14).mean().shift(1).to_numpy()
    X = np.column_stack([
        minute, side, side * (price - band) / m.unit, side * (price - vwap) / m.unit, side * (m.open - m.prev) / m.unit,
        side * ret / rel, rel, rel / pd.Series(rel).rolling(60).mean().to_numpy(), side * m.trend(20), side * m.trend(50), side * m.trend(200),
        (high - low) / m.unit, side * last30 / m.unit, es_out, volume[rows, minute] / np.maximum(usual_volume[rows, minute], 1e-9),
        pd.to_datetime(m.days).weekday, side * (m.prev / np.concatenate([np.full(20, np.nan), m.last[:-20]]) - 1) / rel])
    return has, np.nan_to_num(X, posinf=0, neginf=0)


def main(folder):
    m, es = Market(NQ, folder), Market("usa500idxusd", folder)
    base, _ = run(m, noise(m))
    N = night(m, m.trend(200) > 0)
    has, X = features(m, es)
    print("== KI-Filter: soll claude an diesem Tag handeln? Jedes Jahr nur aus Vorjahren gelernt")
    test = m.years >= 2016
    print(f"ohne Filter:                         {show(base[test])}")
    models = {"Gradient Boosting": lambda: HistGradientBoostingRegressor(max_depth=3, max_iter=80, learning_rate=0.04, min_samples_leaf=60, l2_regularization=5, random_state=0),
              "Random Forest": lambda: RandomForestRegressor(300, max_depth=5, min_samples_leaf=40, max_features=0.4, n_jobs=-1, random_state=0),
              "Lineares Modell": lambda: make_pipeline(StandardScaler(), Ridge(50))}
    rng = np.random.default_rng(0)
    for name, build in models.items():
        pred = np.full(m.D, np.nan)
        cut = {0.7: np.full(m.D, np.nan), 0.5: np.full(m.D, np.nan)}
        for y in range(2016, 2027):
            tr, te = has & (m.years < y) & (m.unit > 0), has & (m.years == y)
            model = build().fit(X[tr], np.clip(base[tr], -1.5, 3))
            pred[te] = model.predict(X[te])
            for share in cut:
                cut[share][te] = np.quantile(model.predict(X[tr]), 1 - share)
        ok = has & test
        corr = np.corrcoef(pred[ok], base[ok])[0, 1]
        for share, c in cut.items():
            take = ok & (pred >= c)
            r = np.where(take, base, 0)[test]
            luck = np.mean([base[rng.choice(np.where(ok)[0], take.sum(), replace=False)].sum() >= r.sum() for _ in range(2000)])
            print(f"{name:18s} beste {share:.0%}: {show(r)} | Tage {take.sum()}/{ok.sum()} | Treffsicherheit {corr:+.3f} | Zufall gleich gut {luck:.0%}")

    print("\n== Haengt die Nacht vom Tag davor ab?")
    decide, want, xl, xs = noise(m)
    pos = np.zeros(m.D)
    for k in range(len(decide)):  # rough end-of-day state without stops
        pos = np.where((pos > 0) & xl[:, k] | (pos < 0) & xs[:, k], 0, pos)
        pos = np.where(want[:, k] != 0, want[:, k], pos)
    before = np.concatenate([[0], pos[:-1]])
    always = night(m, np.ones(m.D, bool))
    for label, mask in (("claude war am Schluss Long", before > 0), ("claude war am Schluss Short", before < 0), ("claude ohne Position", before == 0)):
        r = np.where(mask, always, 0)
        print(f"{label:28s} {cells(m, r)} | je Nacht {always[mask].mean():+.3f}R bei {mask.sum()} Naechten")
    weekday = pd.to_datetime(m.days).weekday.to_numpy()
    for w, n in enumerate(("Fr-Mo", "Mo-Di", "Di-Mi", "Mi-Do", "Do-Fr")):
        print(f"Nacht {n}: {cells(m, np.where(weekday == w, N, 0))}")

    print("\n== Mehr Verzoegerung und Kosten fuer claude + Nacht")
    for shift, bp in ((0, 0.5), (1, 0.5), (0, 1.0), (1, 1.0), (2, 1.0)):
        s = noise(m)
        ok = s[0] + shift < m.M - 1
        r, _ = run(m, (s[0][ok] + shift, s[1][:, ok], s[2][:, ok], s[3][:, ok]), bp=bp)
        extra = np.where(N != 0, 2 * (bp - m.cost) / 1e4 * m.prev / m.unit, 0)
        print(f"{shift} Min. zu spaet, {bp} Bp Kosten: claude {cells(m, r)} | mit Nacht {cells(m, r + N - np.nan_to_num(extra))}")

    print("\n== Schlimmste Phasen")
    both = base + N
    for label, r in (("claude", base), ("Nacht", N), ("claude + Nacht", both)):
        worst = np.argsort(r)[:5]
        month = pd.Series(r, index=pd.to_datetime(m.days)).resample("ME").sum()
        curve = np.cumsum(r)
        under = longest = 0
        peak = -9e9
        for v in curve:
            under = 0 if v > peak else under + 1
            peak = max(peak, v)
            longest = max(longest, under)
        print(f"{label:15s} schlechteste Tage " + ", ".join(f"{m.days[i]} {r[i]:+.1f}R" for i in worst)
              + f" | Monate im Plus {(month > 0).mean():.0%}, schlechtester Monat {month.min():+.1f}R | laengste Durststrecke {longest} Tage")

    print("\n== Ein Jahr mit 25'000 USD und 1 MNQ, 5000 moegliche Verlaeufe (Bloecke aus 2015-2026)")
    unit = m.unit[-1] * 2
    print(f"durchschnittliche Tagesbewegung aktuell {m.unit[-1]:.0f} Punkte = {unit:.0f} USD je Kontrakt")
    late = m.years >= 2015
    for label, r in (("claude", base[late]), ("claude + Nacht", both[late]), ("claude + Nacht, halber Vorteil", None)):
        if r is None:
            r = both[late] - both[late].mean() / 2
        ends, dds = [], []
        for _ in range(5000):
            starts = rng.integers(0, len(r) - 20, 13)
            path = 25_000 + np.cumsum(np.concatenate([r[s:s + 20] for s in starts])[:251]) * unit
            ends.append(path[-1] / 25_000 - 1)
            full = np.concatenate([[25_000], path])
            dds.append((1 - full / np.maximum.accumulate(full)).max())
        q = np.quantile(ends, (0.05, 0.25, 0.5, 0.75, 0.95))
        print(f"{label:32s} schlecht {q[0]:+.0%} | {q[1]:+.0%} | Mitte {q[2]:+.0%} | {q[3]:+.0%} | gut {q[4]:+.0%} | Verlustjahr {np.mean(np.array(ends) < 0):.0%} | "
              f"Rueckgang typisch {np.median(dds):.0%}, schlimm {np.quantile(dds, .95):.0%}")
    print("\n== Konto claude + Nacht je Jahr, jeweils neu mit 25'000 USD")
    for y in range(2015, 2027):
        class One:  # a one-year window for account()
            years, unit = np.where(m.years == y, 1, 0), m.unit
        print(y, "claude", account(One, [base], 1), "| Nacht", account(One, [N], 1), "| beide", account(One, [base, N], 1),
              f"| Nasdaq halten {m.last[m.years == y][-1] / m.prev[m.years == y][0] - 1:+.0%}")


if __name__ == "__main__":
    main(sys.argv[1])
