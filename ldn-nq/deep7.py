"""Deep lab part 7: the same broad search on every other market and session, and the AI filter with many seeds."""

import sys
import warnings

import numpy as np
from sklearn.ensemble import RandomForestRegressor

import deep_core
from deep2 import OVERLAYS, compute, overlay, sharpe
from deep5 import features
from deep_core import NQ, Market, noise, run, show, stats

warnings.filterwarnings("ignore")
SESSIONS = [
    ("Nasdaq London-Vormittag", NQ, ("Europe/London", "08:00", "14:00", 0.7)),
    ("Nasdaq ganzer Tag ab London", NQ, ("Europe/London", "08:00", "20:45", 0.6)),
    ("S&P 500 London-Vormittag", "usa500idxusd", ("Europe/London", "08:00", "14:00", 0.8)),
    ("S&P 500 US", "usa500idxusd", None), ("Dow US", "usa30idxusd", None), ("DAX", "deuidxeur", None),
    ("Gold", "xauusd", None), ("Oel", "lightcmdusd", None), ("EURUSD", "eurusd", None), ("GBPUSD", "gbpusd", None),
]


def study(title, m):
    names, both, longs, shorts, _ = compute(m, title)
    N, best_list = len(names), []
    R = np.concatenate([overlay(m, k, both, longs, shorts).astype(np.float32) for k in range(len(OVERLAYS))])
    R = R[:]
    valid = (R != 0).mean(1) > 0.05
    keep = np.where(valid)[0]
    X = R[keep]
    a, b, c = m.years <= 2018, (m.years > 2018) & (m.years <= 2022), m.years > 2022
    s, v, f = sharpe(X, a), sharpe(X, b), sharpe(X, c)
    rng = np.random.default_rng(1)
    W = np.zeros((m.D, 200), np.float32)
    for q in range(200):
        starts = rng.integers(0, m.D, m.D // 20 + 1)
        W[:, q] = np.bincount((starts[:, None] + np.arange(20)).ravel()[:m.D] % m.D, minlength=m.D)
    mean, se = X.mean(1), X.std(1, ddof=1) / np.sqrt(m.D)
    luck = np.full(200, -9.0)
    for lo in range(0, len(X), 5000):
        luck = np.maximum(luck, ((X[lo:lo + 5000] @ W / m.D - mean[lo:lo + 5000, None]) / se[lo:lo + 5000, None]).max(0))
    t = mean / se
    label = lambda i: f"{names[keep[i] % N][0]} {names[keep[i] % N][1]} | {OVERLAYS[keep[i] // N]}"  # noqa: E731
    top = np.argsort(-s)[:50]
    daily = []
    years = range(2017, 2027)
    for y in years:
        past = (m.years < y) & (m.years >= y - 4)
        chosen = np.argsort(-sharpe(X, past))[:20]
        daily.append(X[chosen][:, m.years == y].mean(0))
    wf = np.concatenate(daily)
    i = int(t.argmax())
    base = run(m, noise(m))[0]
    print(f"\n### {title}: {len(X)} Strategien, im Plus nach Kosten {(mean > 0).mean():.0%}")
    print(f"  Top 50 der Suche 12-18: {s[top].mean():+.2f} -> 19-22 {v[top].mean():+.2f} -> 23-26 {f[top].mean():+.2f}")
    print(f"  Vorwaerts-Test Top 20:  {show(wf)} | " + " ".join(f"{str(y)[2:]}:{d.sum():+.0f}" for y, d in zip(years, daily)))
    print(f"  Bester ueberhaupt: t={t[i]:+.2f}, Glueck {(luck >= t[i]).mean():.0%} | {s[i]:+.2f} {v[i]:+.2f} {f[i]:+.2f} | {label(i)}")
    print(f"  claude-Regel hier:      {show(base)}", flush=True)
    return dict(zip(m.days[m.years >= 2017], wf))


def main(folder):
    for title, name, session in SESSIONS:
        old = deep_core.MARKETS[name]
        if session:
            deep_core.MARKETS[name] = session
        try:
            study(title, Market(name, folder, coverage=0.7 if session else 0.85))
        except Exception as error:  # noqa: BLE001
            print(title, "Fehler:", repr(error))
        deep_core.MARKETS[name] = old

    print("\n=== KI-Filter Random Forest: haelt er mit anderen Zufallszahlen und Einstellungen?")
    m, es = Market(NQ, folder), Market("usa500idxusd", folder)
    base, _ = run(m, noise(m))
    has, X = features(m, es)
    test = m.years >= 2016
    print(f"ohne Filter {show(base[test])}")
    rows = []
    for depth, leaf, share in ((3, 40, .7), (5, 20, .7), (5, 40, .7), (5, 80, .7), (8, 40, .7), (5, 40, .8), (5, 40, .6)):
        for seed in range(5):
            take = np.zeros(m.D, bool)
            for y in range(2016, 2027):
                tr, te = has & (m.years < y) & (m.unit > 0), has & (m.years == y)
                model = RandomForestRegressor(300, max_depth=depth, min_samples_leaf=leaf, max_features=.4, n_jobs=-1, random_state=seed)
                model.fit(X[tr], np.clip(base[tr], -1.5, 3))
                take[te] = model.predict(X[te]) >= np.quantile(model.predict(X[tr]), 1 - share)
            st = stats(np.where(take, base, 0)[test])
            rows.append((depth, leaf, share, st["sum"], st["sharpe"], st["dd"], stats(np.where(take, base, 0)[m.years >= 2021])["sharpe"]))
        part = np.array(rows[-5:])
        print(f"Tiefe {depth} Blatt {leaf} Anteil {share}: Summe {part[:, 3].min():+.0f} bis {part[:, 3].max():+.0f}R, Sharpe {part[:, 4].min():.2f} bis {part[:, 4].max():.2f}, "
              f"Rueckgang {part[:, 5].mean():.0f}R, Sharpe 21-26 {part[:, 6].mean():.2f} (ohne Filter {stats(base[m.years >= 2021])['sharpe']:.2f})", flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
