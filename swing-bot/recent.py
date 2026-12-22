"""Lists the panic signals of the last weeks on Binance prices, to compare with the live replay (H-050)."""
import sys
from pathlib import Path

import pandas as pd

sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "mix-bot"), str(Path(__file__).resolve().parents[1] / "ldn-nq")]

import panic  # noqa: E402
from check_day import coins  # noqa: E402

frames, _, _ = coins()
cut = int(pd.Timestamp("2026-11-01").timestamp())
frames = {c: f.loc[cut:] for c, f in frames.items() if f.index[-1] > cut}
events = panic.all_events(frames, {}, int(pd.Timestamp("2026-11-12").timestamp()), max(int(f.index[-1]) for f in frames.values()))
t = pd.DataFrame([(pd.Timestamp(e[0], unit="s").date(), e[2].split("|")[0]) for e in events if e[1]], columns=["day", "coin"])
print(t.groupby("day").coin.agg(lambda v: sorted(set(v))).to_string())
low = {c: round(float(f.Close.pct_change(48).loc[int(pd.Timestamp("2026-12-14 09:00").timestamp()):].min()), 3) for c, f in frames.items()}
print("tiefste 4-Stunden-Bewegung seit 14.12.:", sorted(low.items(), key=lambda v: v[1])[:6])
