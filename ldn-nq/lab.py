"""Research lab for the "claude" variant of H-044 (paper only, free data).

All candidates are fixed in this file before the run. They are chosen on
2021-2023 only (development) and then checked on 2024-2026 (confirmation).
Results are in R after costs: 1 R = planned loss at the initial stop incl.
commission. Part A keeps the trader's entry and only changes the management or
adds simple filters; part B uses different entries described in the literature.
"""

from collections import defaultdict
from datetime import timedelta, time as dtime
import json
import math
from pathlib import Path
import sys

import engine
from backtest import Series, load_csv
from engine import CONFIG, US_SESSION, NEW_YORK, LONDON

SPLIT = "2024-01-01"
POINT, FEE, TICK = CONFIG["point_value"], CONFIG["commission_per_side"], CONFIG["tick"]
FULL_US = dict(CONFIG, session_name="US", session_tz=NEW_YORK, session_start=dtime(9, 30), session_end=dtime(16, 0))


def sim(bars, i, sign, entry_open, stop, rr=None, be=None, risk_unit=None):
    """Bar-by-bar trade from bars[i]; stop before target, moved stop only from the next bar."""
    entry = entry_open + sign * TICK
    risk = sign * (entry - stop)
    if risk < 5:
        return None
    target = entry + sign * rr * risk if rr else None
    trigger = entry + sign * be * risk if be else None
    current, reason, exit_ = stop, "end", None
    for bar in bars[i:]:
        _, open_, high, low, close, _ = bar
        adverse, favorable = (low, high) if sign > 0 else (high, low)
        if sign * (adverse - current) <= 0:
            exit_ = (min(current, open_) if sign > 0 else max(current, open_)) - sign * TICK
            reason = "stop" if current == stop else "be"
            break
        if target is not None and sign * (favorable - target) >= 0:
            exit_, reason = target, "target"
            break
        if trigger is not None and current == stop and sign * (favorable - trigger) > 0:
            current = entry + sign * 0.05 * risk
    if exit_ is None:
        exit_ = bars[-1][4] - sign * TICK
    unit = (risk_unit or risk) * POINT + 2 * FEE
    return {"r": (sign * (exit_ - entry) * POINT - 2 * FEE) / unit, "gross": sign * (exit_ - entry) * POINT / unit,
            "risk": risk, "reason": reason, "side": "long" if sign > 0 else "short"}


def days_of(series, cfg):
    return sorted({engine.local(ts, cfg).date() for ts in series.stamps[::30] if engine.local(ts, cfg).weekday() < 5})


def sessions(data, cfg):
    nq, es = Series(data["nq"]), Series(data["es"])
    for day in days_of(nq, cfg):
        start, end = engine.session_bounds(day, cfg)
        pre = start - cfg["preload_minutes"] * 60
        a, b = nq.window(pre, end), es.window(pre, end)
        if sum(bar[0] >= start for bar in a) >= 0.95 * (end - start) / 60:
            yield day, start, end, a, b


def part_a(data, out):
    """Trader's setups with other exits and filters, London and US morning."""
    for label, base in (("London", CONFIG), ("US", CONFIG | US_SESSION)):
        for smt in (True, False):
            cfg = dict(base, smt_required=smt)
            for day, start, end, nq, es in sessions(data, cfg):
                events, _ = engine.find_setups(nq, es, day, cfg)
                opening = next(b[1] for b in nq if b[0] >= start)
                for rr in (1, 1.5, 2, 3, None):
                    for be in (None, 0.5, 0.8):
                        for flt in ("alle", "mit-trend", "gegen-trend"):
                            name = f"A {label} {'SMT' if smt else 'ohneSMT'} Ziel={rr or 'Ende'} BE={be or 'nein'} {flt}"
                            count = 0
                            for e in events:
                                sign = 1 if e["side"] == "long" else -1
                                trend = sign * (e["bos_close"] - opening) > 0
                                if (flt == "mit-trend" and not trend) or (flt == "gegen-trend" and trend) or count >= 1:
                                    continue
                                t = sim(e["bars"], e["entry_idx"], sign, e["entry_open"],
                                        e["extreme"] - sign * 2 * TICK, rr, be)
                                if t and t["risk"] <= 100:
                                    out[name].append(t | {"day": str(day)})
                                    count += 1


def part_b_orb(data, out):
    """Opening range: direction of the first candle, or first close outside the range. One trade a day."""
    for label, cfg in (("London", CONFIG), ("US", FULL_US)):
        for day, start, end, nq, _ in sessions(data, cfg):
            bars = [b for b in nq if b[0] >= start]
            for minutes in (5, 15, 30):
                first = [b for b in bars if b[0] < start + minutes * 60]
                rest = [b for b in bars if b[0] >= start + minutes * 60]
                if len(first) < minutes - 1 or len(rest) < 60:
                    continue
                hi, lo = max(b[2] for b in first), min(b[3] for b in first)
                move = first[-1][4] - first[0][1]
                for rr in (2, None):
                    if move:
                        sign = 1 if move > 0 else -1
                        t = sim(rest, 0, sign, rest[0][1], lo if sign > 0 else hi, rr)
                        if t:
                            out[f"B {label} Kerze{minutes} Richtung Ziel={rr or 'Ende'}"].append(t | {"day": str(day)})
                    for i, b in enumerate(rest[:-30]):
                        sign = 1 if b[4] > hi else -1 if b[4] < lo else 0
                        if sign:
                            t = sim(rest, i + 1, sign, rest[i + 1][1], lo if sign > 0 else hi, rr)
                            if t:
                                out[f"B {label} Range{minutes} Ausbruch Ziel={rr or 'Ende'}"].append(t | {"day": str(day)})
                            break


def part_b_momentum(data, out):
    """US intraday momentum: leave the usual noise area around the open, trail at band/VWAP; last half hour."""
    history, prev_close, moves = [], None, []
    for day, start, end, nq, _ in sessions(data, FULL_US):
        bars = [b for b in nq if b[0] >= start]
        op = bars[0][1]
        by_minute = {(b[0] - start) // 60: b for b in bars}
        if prev_close and len(history) >= 14:
            unit = sum(moves[-14:]) / 14
            sigma = {m: sum(h.get(m, 0) for h in history[-14:]) / 14 for m in range(29, 390, 30)}
            for mult in (1.0, 1.5):
                for every in ("alle30", "erster"):
                    position, total, gross, n = None, 0.0, 0.0, 0
                    pv = vol = 0.0
                    for b in bars:
                        m = (b[0] - start) // 60
                        pv += (b[2] + b[3] + b[4]) / 3 * max(b[5], 1e-9)
                        vol += max(b[5], 1e-9)
                        last = b is bars[-1]
                        if m % 30 != 29 and not last:
                            continue
                        s = sigma.get(m, 0) * mult
                        up, down, vwap, c = max(op, prev_close) * (1 + s), min(op, prev_close) * (1 - s), pv / vol, b[4]
                        nxt = by_minute.get(m + 1, b)[1] if not last else c
                        want = 0 if last or m > 360 else 1 if c > up else -1 if c < down else 0
                        if position:
                            sign, entry = position
                            stopped = c < max(up, vwap) if sign > 0 else c > min(down, vwap)
                            if last or stopped or want == -sign:
                                g = sign * (nxt - entry) - TICK
                                gross += g
                                total += g * POINT - 2 * FEE
                                position = None
                        if not position and want and (every == "alle30" or n == 0):
                            position, n = (want, nxt + want * TICK), n + 1
                    if n:
                        out[f"B US Noise-Momentum x{mult} {every}"].append(
                            {"r": total / (unit * POINT), "gross": gross / unit, "risk": unit, "reason": "end",
                             "side": "-", "day": str(day)})
            a, z = by_minute.get(29), by_minute.get(360)
            if a and z:
                sign = 1 if a[4] > prev_close else -1
                g = sign * (bars[-1][4] - z[1]) - 2 * TICK
                out["B US letzte halbe Stunde"].append({"r": (g * POINT - 2 * FEE) / (unit * POINT), "gross": g / unit,
                                                        "risk": unit, "reason": "end", "side": "-", "day": str(day)})
        history.append({m: abs(b[4] / op - 1) for m, b in by_minute.items()})
        moves.append(abs(bars[-1][4] - op))
        prev_close = bars[-1][4]


def stats(trades):
    n = len(trades)
    if n < 2:
        return {"n": n, "avg": 0, "sum": 0, "pf": 0, "t": 0, "gross": 0}
    rs = [t["r"] for t in trades]
    avg = sum(rs) / n
    sd = math.sqrt(sum((r - avg) ** 2 for r in rs) / (n - 1)) or 1
    loss = -sum(r for r in rs if r < 0)
    return {"n": n, "avg": avg, "sum": sum(rs), "pf": sum(r for r in rs if r > 0) / loss if loss else 99,
            "t": avg / sd * math.sqrt(n), "gross": sum(t["gross"] for t in trades) / n}


def show(name, trades):
    dev, test = [t for t in trades if t["day"] < SPLIT], [t for t in trades if t["day"] >= SPLIT]
    d, c = stats(dev), stats(test)
    years = defaultdict(float)
    for t in trades:
        years[t["day"][:4]] += t["r"]
    return (f"{name:58s} | n={d['n']:4d} R={d['avg']:+.3f} PF={d['pf']:.2f} t={d['t']:+.1f} "
            f"| n={c['n']:4d} R={c['avg']:+.3f} PF={c['pf']:.2f} t={c['t']:+.1f} | brutto={stats(trades)['gross']:+.3f} | "
            + " ".join(f"{y[2:]}:{v:+.0f}" for y, v in sorted(years.items())))


def main():
    data = load_csv(sys.argv[1])
    print("Kerzen", {k: len(v) for k, v in data.items()})
    out = defaultdict(list)
    part_a(data, out)
    part_b_orb(data, out)
    part_b_momentum(data, out)
    ranked = sorted(out, key=lambda k: -stats([t for t in out[k] if t["day"] < SPLIT])["t"])
    print(f"{len(ranked)} Kandidaten, sortiert nach Entwicklung 2021-2023 | dann Bestaetigung 2024-2026")
    for part in ("A", "B"):
        names = [k for k in ranked if k.startswith(part)]
        both = [k for k in names if stats([t for t in out[k] if t['day'] >= SPLIT])["avg"] > 0]
        print(f"\n== Teil {part}: {len(names)} Kandidaten, {len(both)} in 2024-2026 im Plus")
        for k in names[:20] if part == "A" else names:
            print(show(k, out[k]))
    print("\n== Original (Vergleich)")
    print(show("A London SMT Ziel=1 BE=0.5 alle", out["A London SMT Ziel=1 BE=0.5 alle"]))


if __name__ == "__main__":
    main()
