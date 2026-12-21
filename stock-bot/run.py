"""Run the H-043 stock bot in paper mode (live loop or replay of the last session)."""

import argparse
from datetime import datetime, time as dtime
import json
import logging
import os
from pathlib import Path
import subprocess
import time

import engine
from engine import ET, SELECT_FROM, SELECT_UNTIL, et, mark_benchmark, roll_day, select, set_plan, step
import market
from market import MarketDataError
from report import render
from universe import BENCHMARK, TICKERS

STATE_FILE = "state.json"
REPORT_FILE = "REPORT.md"
SESSION_END = dtime(16, 5)


def in_session(ts):
    moment = et(ts)
    return moment.weekday() < 5 and engine.OPEN <= moment.time() <= SESSION_END


def check(state, now):
    day = et(now).date()
    roll_day(state, day)
    moment = et(now).time()
    if not state["plan_done"]:
        if SELECT_FROM <= moment < SELECT_UNTIL:
            bars5m = market.download(TICKERS, "30d", "5m")
            daily = market.download(TICKERS, "45d", "1d")
            plan = select(day, bars5m, daily)
            if plan:
                set_plan(state, plan)
                logging.info("Plan: %s", ", ".join(f"{p['ticker']} {p['side']}" for p in plan.values()))
        elif moment >= SELECT_UNTIL:
            set_plan(state, {})
    if state["plan"]:
        bars1m = market.download(sorted(state["plan"]) + [BENCHMARK], "1d", "1m")
        step(state, now, bars1m)
        spy = [bar for bar in bars1m.get(BENCHMARK, []) if bar[0] + 60 <= now]
        if spy:
            mark_benchmark(state, spy[-1][4], spy[-1][0] + 60)
    else:
        state["last_check"] = now


def load(directory):
    path = directory / STATE_FILE
    if not path.exists():
        return engine.new_state()
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("version") != 1:
        raise ValueError("Unsupported state version")
    engine.add_missing_accounts(state, int(time.time()))
    return state


def save(directory, state):
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in ((STATE_FILE, json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\n"),
                          (REPORT_FILE, render(state))):
        tmp = directory / (name + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(directory / name)


def signature(state):
    return (state["day"], len(state["closed"]), sum(len(a["open"]) for a in state["accounts"].values()),
            tuple(p["status"] for p in state["plan"].values()))


def publish(directory):
    script = Path(__file__).resolve().with_name("state-branch.sh")
    subprocess.run(["bash", str(script), "publish", str(directory.parent)], check=True)


def run(directory, seconds, do_publish):
    state = load(directory)
    deadline = time.monotonic() + seconds
    if not (directory / STATE_FILE).exists():
        save(directory, state)
        if do_publish:
            publish(directory)
    last_sig, last_publish = signature(state), time.time()
    while time.monotonic() < deadline:
        now = int(time.time())
        if in_session(now):
            try:
                check(state, now)
            except MarketDataError as error:
                logging.warning("Market data unavailable: %s", error)
            save(directory, state)
            sig = signature(state)
            if do_publish and (sig != last_sig or time.time() - last_publish >= 300):
                publish(directory)
                last_sig, last_publish = sig, time.time()
            pause = 68 - time.time() % 60   # just after each new one-minute candle
        else:
            pause = 300
        time.sleep(max(1, min(pause, deadline - time.monotonic())))


def replay(directory):
    """Paper-replay of the most recent complete session with the same engine (sanity check)."""
    now = int(time.time())
    bars5m = market.download(TICKERS, "30d", "5m")
    daily = market.download(TICKERS, "45d", "1d")
    days = sorted({et(bar[0]).date() for bars in bars5m.values() for bar in bars
                   if et(bar[0]).time() == engine.OPEN})
    day = days[-1] if et(now).time() > SESSION_END or et(now).date() != days[-1] else days[-2]
    state = engine.new_state()
    roll_day(state, day)
    set_plan(state, select(day, bars5m, daily))
    bars1m = market.download(sorted(state["plan"]) + [BENCHMARK], "5d", "1m")
    start = int(datetime.combine(day, SELECT_FROM, ET).timestamp())
    end = int(datetime.combine(day, SESSION_END, ET).timestamp())
    for minute in range(start, end + 1, 60):
        step(state, minute, bars1m)
    spy = [bar for bar in bars1m.get(BENCHMARK, []) if et(bar[0]).date() == day]
    if spy:
        mark_benchmark(state, spy[0][1], spy[0][0])
        mark_benchmark(state, spy[-1][4], spy[-1][0] + 60)
    save(directory, state)
    print(f"Replay {day}: {len(state['plan'])} Aktien ausgewählt")
    for name, account in state["accounts"].items():
        trades = [t for t in state["closed"] if t["account"] == name]
        print(f"{name:10s} {account['balance']:10.2f} USD  {account['balance'] / engine.START_BALANCE - 1:+.2%}  "
              f"{len(trades)} Trades, {sum(t['pnl'] > 0 for t in trades)} Gewinner")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--duration", type=int, default=0)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--replay", action="store_true", help="Replay the last complete session instead of live.")
    args = parser.parse_args()
    if not 0 <= args.duration <= 19_800:
        parser.error("Duration must be in 0–19800 seconds")
    if any(os.environ.get(flag, "false").lower() != "false" for flag in ("LIVE_ENABLED", "AI_ALLOW_REMOTE")):
        parser.error("Only paper simulation is allowed")
    if "LIVE_ACK" in os.environ:
        parser.error("Live confirmation must be absent")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.replay:
        replay(args.state_dir.resolve())
    else:
        run(args.state_dir.resolve(), args.duration, args.publish)
