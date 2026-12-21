"""Look-back backtest of H-044 over the last ~30 days (on request, paper only).

Downloads Yahoo one-minute NQ/ES bars once (Yahoo keeps about 30 days), then
plays every London session in that window in order with exactly the live code
path (run.process): patterns are learned only from sessions before the day,
trades are simulated bar by bar, each day is frozen at its end. Sessions whose
history lies outside the 30 days learn from fewer days than live, so the
pattern variants are handicapped at the start of the window.
"""

from datetime import timedelta
import json
from pathlib import Path
import sys
import time

import engine
from engine import CONFIG, START_BALANCE, session_bounds
import market
import run as live

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "backtest-out")


def main():
    now = int(time.time())
    last = engine.last_session_day(now)
    first = (engine.london(now - market.MAX_AGE).date())
    data = market.download(now - market.MAX_AGE, session_bounds(last)[1] + 60, now)
    print(f"Daten: NQ {len(data['nq'])} Minuten, ES {len(data['es'])} Minuten", flush=True)

    def sliced(start, end, _now):
        return {key: [bar for bar in bars if start <= bar[0] < end] for key, bars in data.items()}

    market.download = sliced  # every later download in the live code path uses the preloaded bars
    state = live.new_state()
    day = first
    while day <= last:
        start, end = session_bounds(day)
        if day.weekday() < 5 and start - CONFIG["preload_minutes"] * 60 - 600 >= now - market.MAX_AGE:
            live.process(state, day, end + live.SETTLE)
            summary = state["days"][-1]
            print(day, {name: (v["trades"], round(v["pnl"], 2)) for name, v in summary["variants"].items()},
                  flush=True)
        day += timedelta(days=1)

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "state.json").write_text(json.dumps(state, ensure_ascii=False, indent=1))
    (OUT / "REPORT.md").write_text(live.render(state))
    print("\nErgebnis")
    for name, balance in state["balances"].items():
        trades = [t for t in state["closed"] if t["variant"] == name]
        wins = sum(t["pnl"] > 0 for t in trades)
        print(f"{name:12s} {len(trades):3d} Trades, {wins} im Plus, {balance - START_BALANCE:+9.2f} USD "
              f"({balance / START_BALANCE - 1:+.2%})")
    print("\nTrades")
    for t in state["closed"]:
        print(t["day"], t["variant"], t["side"], t["exit_reason"], round(t["pnl"], 2), round(t.get("r", 0), 2),
              t.get("pattern"))


if __name__ == "__main__":
    main()
