"""Throwaway check: old one-shot calculation vs. new passes every 5 minutes, on real candles."""
import importlib.util, sys, time
from datetime import date, timedelta
from pathlib import Path
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import engine as new
spec = importlib.util.spec_from_file_location("old_engine", sys.argv[1]); old = importlib.util.module_from_spec(spec); spec.loader.exec_module(old)
KEYS = ("side", "qty", "entry_ts", "entry", "stop_initial", "target", "exit", "exit_ts", "exit_reason", "pnl")
slim = lambda r: [tuple(t[k] for k in KEYS) for t in r["variants"]["ohne-filter"]["trades"]]
BAL = {n: 25000.0 for n in new.VARIANTS}
total = {"days": 0, "old": 0, "same": 0, "diff": 0}
def compare(nq, es, day, label, show=False):
    start, end = new.session_bounds(day)
    cut = lambda bars, now: [b for b in bars if start - 4200 <= b[0] < end and b[0] + 60 <= now]
    a = slim(old.evaluate_day(cut(nq, end + 600), cut(es, end + 600), day, {}, end, BAL, final=True))
    locked, r = {}, None
    for now in range(start + 300, end + 601, 300):
        r = new.evaluate_day(cut(nq, now), cut(es, now), day, {}, min(now, end), BAL, final=now >= end + 600, locked=locked)
        locked = {n: b["trades"] for n, b in r["variants"].items()}
    b = slim(r)
    total["days"] += 1; total["old"] += len(a)
    if a == b: total["same"] += len(a)
    else: total["diff"] += 1; print("UNTERSCHIED", label, day, "\n alt", a, "\n neu", b)
    if show: print(label, day, len(a), "Trades", [(t[0], t[8], round(t[9], 2)) for t in a], "gleich" if a == b else "ANDERS", "| NQ/ES Kerzen", *(sum(start <= x[0] < end for x in d) for d in (nq, es)))
if sys.argv[2] == "yahoo":
    import market
    now = int(time.time()); data = market.download(now - market.MAX_AGE, now, now)
    d = date.fromisoformat("2026-12-03")
    while d <= date.today():
        if d.weekday() < 5: compare(data["nq"], data["es"], d, "yahoo", True)
        d += timedelta(days=1)
else:
    import backtest
    csvs = backtest.load_csv(Path(sys.argv[2])); nq, es = csvs["nq"], csvs["es"]
    by = {}
    for k, bars in (("nq", nq), ("es", es)):
        for b in bars: by.setdefault(new.london(b[0]).date(), {"nq": [], "es": []})[k].append(b)
    for d in sorted(by):
        if d.weekday() < 5: compare(by[d]["nq"], by[d]["es"], d, "dukascopy")
print("ERGEBNIS", total)
