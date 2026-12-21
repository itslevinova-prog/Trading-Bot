"""Deep lab part 2: broad search over many intraday strategy families, with protection against lucky finds.

Search 2012-2018, validation 2019-2022, final check 2023-2026. Additionally a
walk-forward (each year only knows earlier years) and a bootstrap reality check
that asks how good the best of all strategies would look by pure luck.
"""

import itertools
import sys
import time
import warnings

import numpy as np

from deep_core import BOTH, INDICES, NQ, Market, noise, run, show, stats

warnings.filterwarnings("ignore")
PERIODS = {"Suche 12-18": (2012, 2018), "Valid. 19-22": (2019, 2022), "Schluss 23-26": (2023, 2026)}


def flags(price, line):
    return price < line, price > line


def candidates(m):
    """Yields (family, name, signal, options)."""
    late = m.M - 30
    usual_unit = m.unit[:, None]
    op, prev = m.open[:, None], m.prev[:, None]
    for look, mult, step, exit_, first in itertools.product((10, 14, 20, 30, 60), (0.75, 1, 1.25, 1.5, 2), (15, 30, 60),
                                                            ("both", "vwap", "band", "none"), (30, 60, 120)):
        sig = noise(m, look, mult, step, exit_, first)
        for stop in (0.25, 0.5, 1, 9):
            yield "Momentum", f"Tage{look} x{mult} alle{step} raus={exit_} ab{first} Stop{stop}", sig, dict(stop=stop)
    for mins, exit_ in itertools.product((5, 10, 15, 30, 60, 90), ("none", "mid", "vwap")):
        hi, lo = m.H[:, :mins].max(1)[:, None], m.L[:, :mins].min(1)[:, None]
        for last in (120, late):
            decide = np.arange(mins + 4, m.M - 1, 5)
            p = m.C[:, decide]
            want = np.where(p > hi, 1, np.where(p < lo, -1, 0)).astype(np.int8)
            want[:, decide + 1 > last] = 0
            none = np.zeros(want.shape, bool)
            a, b = (none, none) if exit_ == "none" else flags(p, (hi + lo) / 2 if exit_ == "mid" else m.vwap[:, decide])
            for stop, target, tr in itertools.product((0.25, 0.5, 1, 9), (0, 1, 2), (1, 3)):
                yield "Range-Ausbruch", f"{mins}Min raus={exit_} bis{"120" if last == 120 else "spaet"} Stop{stop} Ziel{target} max{tr}", (decide, want, a, b), \
                    dict(stop=stop, target=target, max_trades=tr)
    gap = (op - prev) / usual_unit
    for th, way, entry, until in itertools.product((0.25, 0.5, 1), (1, -1), (0, 5, 30), (0, 60, 150)):
        if until and until <= entry:
            continue
        decide = np.array([entry] + ([until] if until else []))
        want = np.zeros((m.D, len(decide)), np.int8)
        g = np.nan_to_num(gap[:, 0])
        want[:, 0] = np.where(np.abs(g) > th, way * np.sign(g), 0)
        x = np.zeros(want.shape, bool)
        x[:, 1:] = True
        for stop in (0.25, 0.5, 1, 9):
            yield "Gap", f"{'mit' if way > 0 else 'gegen'} Luecke>{th} ab{entry} bis{until or 'Ende'} Stop{stop}", (decide, want, x, x), dict(stop=stop)
    for k, step, last in itertools.product((0.4, 0.6, 0.8, 1, 1.5), (5, 15, 30), (240, late)):
        decide = np.arange(29, m.M - 1, step)
        p, v = m.C[:, decide], m.vwap[:, decide]
        dist = np.nan_to_num((p - v) / usual_unit)
        want = np.where(dist > k, -1, np.where(dist < -k, 1, 0)).astype(np.int8)
        want[:, decide + 1 > last] = 0
        for stop, tr in itertools.product((0.25, 0.5, 1), (1, 99)):
            yield "Rueckkehr VWAP", f"Abstand{k} alle{step} bis{"240" if last == 240 else "spaet"} Stop{stop} max{tr}", (decide, want, p > v, p < v), dict(stop=stop, max_trades=tr)
    for look, mult, step in itertools.product((14, 30), (1, 1.5, 2, 2.5), (15, 30)):
        decide, want, _, _ = noise(m, look, mult, step, "none")
        p, v = m.C[:, decide], m.vwap[:, decide]
        for stop in (0.25, 0.5, 1):
            yield "Rueckkehr Band", f"Tage{look} x{mult} alle{step} Stop{stop}", (decide, -want, p > v, p < v), dict(stop=stop)
    for at, hold, th, ref, way in itertools.product((30, 60, 120, 180, 240, 300, 330, 360), (0, 30, 60, 120), (0, 0.25, 0.5),
                                                    ("open", "prev"), (1, -1)):
        if at >= m.M - 5 or (hold and at + hold >= min(m.M, 390)):
            continue
        decide = np.array([at - 1] + ([at + hold - 1] if hold else []))
        move = np.nan_to_num((m.C[:, at - 1] - (m.open if ref == "open" else m.prev)) / m.unit)
        want = np.zeros((m.D, len(decide)), np.int8)
        want[:, 0] = np.where(np.abs(move) > th, way * np.sign(move), 0)
        x = np.zeros(want.shape, bool)
        x[:, 1:] = True
        for stop in (0.5, 9):
            yield "Uhrzeit", f"{'mit' if way > 0 else 'gegen'} Bewegung seit {ref}>{th} um+{at} halten{hold or 'Ende'} Stop{stop}", \
                (decide, want, x, x), dict(stop=stop)
    high = np.concatenate([[np.nan], m.H.max(1)[:-1]])[:, None]
    low = np.concatenate([[np.nan], m.L.min(1)[:-1]])[:, None]
    for way, step, exit_ in itertools.product((1, -1), (5, 30), ("none", "vwap", "level")):
        decide = np.arange(step - 1, m.M - 1, step)
        p, v = m.C[:, decide], m.vwap[:, decide]
        up, down = p > high, p < low
        want = (way * np.where(up, 1, np.where(down, -1, 0))).astype(np.int8)
        want[:, decide + 1 > late] = 0
        none = np.zeros(want.shape, bool)
        if exit_ == "none":
            a, b = none, none
        elif exit_ == "vwap":
            a, b = flags(p, v) if way > 0 else (p > v, p < v)
        else:
            a, b = (~up, ~down) if way > 0 else (~down, ~up)
        for stop, tr in itertools.product((0.25, 0.5, 1), (1, 99)):
            yield "Vortageslevel", f"{'mit' if way > 0 else 'gegen'} alle{step} raus={exit_} Stop{stop} max{tr}", (decide, want, a, b), dict(stop=stop, max_trades=tr)
    for win, k, way, exit_ in itertools.product((15, 30, 60), (1, 1.5, 2, 3), (1, -1), ("none", "vwap")):
        decide = np.arange(win - 1, m.M - 1, win)
        p, v = m.C[:, decide], m.vwap[:, decide]
        burst = (p - m.O[:, decide - win + 1]) / usual_unit / np.sqrt(win / m.M)
        want = (way * np.where(burst > k, 1, np.where(burst < -k, -1, 0))).astype(np.int8)
        want[:, decide + 1 > late] = 0
        none = np.zeros(want.shape, bool)
        a, b = (none, none) if exit_ == "none" else flags(p, v) if way > 0 else (p > v, p < v)
        for stop in (0.25, 0.5, 1):
            yield "Schub", f"{'mit' if way > 0 else 'gegen'} {win}Min k{k} raus={exit_} Stop{stop}", (decide, want, a, b), dict(stop=stop)
    for step, buf in itertools.product((5, 15, 30, 60), (0, 0.1, 0.25, 0.4)):
        decide = np.arange(step - 1, m.M - 1, step)
        p, v = m.C[:, decide], m.vwap[:, decide]
        want = np.where(p > v + buf * usual_unit, 1, np.where(p < v - buf * usual_unit, -1, 0)).astype(np.int8)
        want[:, (decide + 1 > late) | (decide + 1 < 15)] = 0
        for stop in (0.25, 0.5, 1):
            yield "VWAP-Trend", f"alle{step} Puffer{buf} Stop{stop}", (decide, want) + flags(p, v), dict(stop=stop)


OVERLAYS = ["alle", "nur Long", "nur Short", "Trend20", "Trend50", "Trend100", "Trend200", "gegenTrend50", "unruhig", "ruhig"]


def compute(m, label):
    """Daily R of every candidate: allowed both ways, long only, short only."""
    names, both, longs, shorts, counts = [], [], [], [], []
    started = time.time()
    one, two = np.full(m.D, 1, np.int64), np.full(m.D, 2, np.int64)
    for family, name, sig, opt in candidates(m):
        r, n = run(m, sig, **opt)
        names.append((family, name))
        both.append(r.astype(np.float32))
        counts.append(n.sum())
        longs.append(run(m, sig, one, **opt)[0].astype(np.float32))
        shorts.append(run(m, sig, two, **opt)[0].astype(np.float32))
    print(f"{label}: {len(names)} Grundstrategien in {time.time() - started:.0f}s", flush=True)
    return names, np.array(both), np.array(longs), np.array(shorts), np.array(counts)


def overlay(m, k, both, longs, shorts):
    name = OVERLAYS[k]
    if name == "alle":
        return both
    if name == "nur Long":
        return longs
    if name == "nur Short":
        return shorts
    if name.startswith("Trend"):
        side = m.trend(int(name[5:]))
        return longs * (side > 0) + shorts * (side < 0)
    if name == "gegenTrend50":
        side = m.trend(50)
        return longs * (side < 0) + shorts * (side > 0)
    import pandas as pd
    rel = m.unit / m.prev
    median = pd.Series(rel).rolling(120).median().to_numpy()
    wild = np.nan_to_num(rel / median, nan=0)
    return both * ((wild > 1) if name == "unruhig" else ((wild > 0) & (wild <= 1)))


def sharpe(r, mask):
    part = r[:, mask]
    sd = part.std(1, ddof=1)
    return np.where(sd > 0, part.mean(1) / np.where(sd > 0, sd, 1), 0) * np.sqrt(252)


def main(folder):
    m = Market(NQ, folder)
    names, both, longs, shorts, counts = compute(m, "Nasdaq")
    parts = [overlay(m, k, both, longs, shorts).astype(np.float32) for k in range(len(OVERLAYS))]
    R = np.concatenate(parts)
    N = len(names)
    label = lambda i: f"{names[i % N][0]:15s} {names[i % N][1]} | {OVERLAYS[i // N]}"  # noqa: E731
    active = (R != 0).mean(1)
    valid = active > 0.05
    print(f"{len(R)} Strategien insgesamt, {valid.sum()} mit genug Handelstagen")
    masks = {k: (m.years >= a) & (m.years <= b) for k, (a, b) in PERIODS.items()}
    S = {k: np.where(valid, sharpe(R, mask), -9) for k, mask in masks.items()}
    s, v, f = S.values()
    base = next(i for i in range(N) if names[i] == ("Momentum", "Tage14 x1 alle30 raus=both ab30 Stop0.5"))
    print(f"claude selbst: Suche {s[base]:+.2f}, Valid. {v[base]:+.2f}, Schluss {f[base]:+.2f}; "
          f"Rang {int((s[valid] > s[base]).sum()) + 1} / {int((v[valid] > v[base]).sum()) + 1} / {int((f[valid] > f[base]).sum()) + 1} von {valid.sum()}")

    def rank_corr(a, b):
        x, y = a[valid].argsort().argsort(), b[valid].argsort().argsort()
        return np.corrcoef(x, y)[0, 1]
    print(f"Rangkorrelation Suche->Valid. {rank_corr(s, v):+.2f}, Suche->Schluss {rank_corr(s, f):+.2f}, Valid.->Schluss {rank_corr(v, f):+.2f}")
    order = np.argsort(-s)
    print("\n== Was wird aus den Besten der Suche? (mittlere Sharpe)")
    for top in (1, 10, 50, 200, 1000):
        i = order[:top]
        print(f"Top {top:5d}: Suche {s[i].mean():+.2f} -> Valid. {v[i].mean():+.2f} -> Schluss {f[i].mean():+.2f} | im Plus Schluss {(f[i] > 0).mean():.0%}")
    print(f"Alle:       Suche {s[valid].mean():+.2f} -> Valid. {v[valid].mean():+.2f} -> Schluss {f[valid].mean():+.2f} | im Plus Schluss {(f[valid] > 0).mean():.0%}")
    print("\n== Je Familie: Anteil im Plus und Bestes nach Suche")
    families = sorted({n[0] for n in names})
    fam = np.array([names[i % N][0] for i in range(len(R))])
    for name in families:
        idx = np.where(valid & (fam == name))[0]
        if not len(idx):
            continue
        i10 = idx[np.argsort(-s[idx])[:20]]
        print(f"{name:15s} {len(idx):6d} Strategien | Durchschnitt {s[idx].mean():+.2f} {v[idx].mean():+.2f} {f[idx].mean():+.2f} | "
              f"Top20 {s[i10].mean():+.2f} -> {v[i10].mean():+.2f} -> {f[i10].mean():+.2f}")
        for i in i10[:3]:
            print(f"      {s[i]:+.2f} {v[i]:+.2f} {f[i]:+.2f}  {label(i)}")

    print("\n== Zufallskontrolle: wie gut waere der Beste aus Glueck? (2012-2026, Block-Bootstrap)")
    rng = np.random.default_rng(0)
    keep = np.where(valid)[0]
    X = R[keep]
    mean, se = X.mean(1), X.std(1, ddof=1) / np.sqrt(m.D)
    B, block = 400, 20
    W = np.zeros((m.D, B), np.float32)
    for b in range(B):
        starts = rng.integers(0, m.D, m.D // block + 1)
        idx = (starts[:, None] + np.arange(block)).ravel()[:m.D] % m.D
        W[:, b] = np.bincount(idx, minlength=m.D)
    best = np.full(B, -9.0)
    for lo in range(0, len(X), 5000):
        boot = X[lo:lo + 5000] @ W / m.D
        best = np.maximum(best, ((boot - mean[lo:lo + 5000, None]) / se[lo:lo + 5000, None]).max(0))
    t = mean / se
    print(f"Beste t-Werte aus Glueck: Median {np.median(best):.2f}, 95 % {np.quantile(best, .95):.2f}")
    top = np.argsort(-t)[:25]
    for i in top:
        g = keep[i]
        print(f"t={t[i]:+.2f} p(Glueck)={(best >= t[i]).mean():.2f} | {s[g]:+.2f} {v[g]:+.2f} {f[g]:+.2f} | {label(g)}")
    print(f"claude: t={R[base].mean() / R[base].std(ddof=1) * np.sqrt(m.D):.2f}")

    print("\n== Vorwaerts-Test: jedes Jahr nur mit den Vorjahren ausgesucht")
    years = [y for y in range(2016, 2027)]
    for pool, mask in (("alle Familien", valid), ("nur Momentum", valid & (fam == "Momentum"))):
        idx = np.where(mask)[0]
        for window in (4, 99):
            for top in (1, 20, 200):
                daily = []
                for y in years:
                    past = (m.years < y) & (m.years >= y - window)
                    chosen = idx[np.argsort(-sharpe(R[idx], past))[:top]]
                    daily.append(R[chosen][:, m.years == y].mean(0))
                r = np.concatenate(daily)
                print(f"{pool:14s} Rueckblick {window if window < 99 else 'alle'} Top {top:3d}: {show(r)} | " + " ".join(f"{str(y)[2:]}:{d.sum():+.0f}" for y, d in zip(years, daily)))
    late = m.years >= 2016
    print(f"claude fix (Vergleich):                 {show(R[base][late])}")
    np.savez_compressed("/tmp/nq_top.npz", idx=order[:500])

    print("\n== Gemeinsame Suche ueber 4 Indizes (robuster)")
    pooled = {k: [S[k]] for k in S}
    for other in INDICES[1:]:
        o = Market(other, folder)
        other_names, b, lo_, sh, _ = compute(o, other)
        assert other_names == names
        Q = np.concatenate([overlay(o, k, b, lo_, sh).astype(np.float32) for k in range(len(OVERLAYS))])
        for k, (a, z) in PERIODS.items():
            pooled[k].append(sharpe(Q, (o.years >= a) & (o.years <= z)))
        del Q, b, lo_, sh
    P = {k: np.where(valid, np.mean(x, 0), -9) for k, x in pooled.items()}
    ps, pv, pf = P.values()
    order = np.argsort(-ps)
    for top in (1, 10, 50, 200, 1000):
        i = order[:top]
        print(f"Top {top:5d} nach 4 Indizes: Suche {ps[i].mean():+.2f} -> Valid. {pv[i].mean():+.2f} -> Schluss {pf[i].mean():+.2f} | auf Nasdaq {s[i].mean():+.2f} {v[i].mean():+.2f} {f[i].mean():+.2f}")
    for i in order[:25]:
        print(f"{ps[i]:+.2f} {pv[i]:+.2f} {pf[i]:+.2f} | Nasdaq {s[i]:+.2f} {v[i]:+.2f} {f[i]:+.2f} | {label(i)}")
    print("-- je Familie")
    for name in families:
        idx = np.where(valid & (fam == name))[0]
        i = idx[np.argsort(-ps[idx])[:20]]
        print(f"{name:15s} Top20: {ps[i].mean():+.2f} -> {pv[i].mean():+.2f} -> {pf[i].mean():+.2f} | auf Nasdaq {s[i].mean():+.2f} {v[i].mean():+.2f} {f[i].mean():+.2f}")
    print(f"claude ueber 4 Indizes: {ps[base]:+.2f} {pv[base]:+.2f} {pf[base]:+.2f}")

    print("\n== Ergaenzungen: gut in Suche+Valid. und wenig Gleichlauf mit claude")
    pick = (m.years <= 2022)
    c = np.array([np.corrcoef(R[i][pick], R[base][pick])[0, 1] if valid[i] else 1 for i in range(len(R))])
    joint = np.where((np.abs(c) < 0.3) & valid, np.minimum(s, v), -9)
    for i in np.argsort(-joint)[:25]:
        print(f"{s[i]:+.2f} {v[i]:+.2f} -> {f[i]:+.2f} | Gleichlauf {c[i]:+.2f} | 4 Indizes {ps[i]:+.2f} {pv[i]:+.2f} {pf[i]:+.2f} | {label(i)}")


if __name__ == "__main__":
    main(sys.argv[1])
