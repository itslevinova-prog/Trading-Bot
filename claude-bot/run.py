"""Daily Claude agents (H-053), paper only: "frei" decides freely, "regeln" works through the 18 trend rules.

A Claude session decides once a day and stores one file per agent in the branch `claude-bot-decisions`.
This script only knows prices and files: it fills a decision at the price of the first run AFTER the file exists,
so a decision can never use the price it gets.
"""

import argparse
from datetime import datetime, timedelta, timezone
import json
import logging
import os
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import book  # noqa: E402
import feeds  # noqa: E402
import report  # noqa: E402

AGENTS = ("frei", "regeln")


def day_of(ts):
    return datetime.fromtimestamp(ts, timezone.utc).date()


def new_state(now):
    return {"since": now, "account": book.new_account(), "start": {}, "done": [], "open": None, "log": [], "curve": [], "last_check": None}


def next_decision(directory, done, now):
    """Newest unused file of today or yesterday; older ones are out of date."""
    allowed = {str(day_of(now)), str(day_of(now) - timedelta(days=1))}
    names = sorted(p.stem for p in directory.glob("*.json")) if directory.is_dir() else []
    names = [n for n in names if n in allowed and n not in done and (not done or n > max(done))]
    if not names:
        return None
    try:
        raw = json.loads((directory / f"{names[-1]}.json").read_text(encoding="utf-8"))
        return names[-1], book.check(raw["weights"]), str(raw["reason"])[:1500], None
    except (ValueError, KeyError, TypeError) as error:
        return names[-1], None, "", str(error)


def step(state, snap, directory):
    now, account = snap["time"], state["account"]
    for asset, price in snap["prices"].items():
        state["start"].setdefault(asset, price)
        account["mark"][asset] = price
    book.carry(account, now)
    found = next_decision(directory, state["done"], now)
    if found:
        name, weights, reason, problem = found
        state["done"].append(name)
        state["log"].append({"day": name, "seen": now, "weights": weights, "reason": reason, "problem": problem})
        if weights is not None:
            state["open"] = {"day": name, "weights": weights, "reason": reason, "left": list(weights)}
    order = state["open"]
    if order:
        ready = {a: snap["prices"][a] for a in order["left"] if a in snap["tradable"]}
        book.trade(account, now, ready, order["weights"], order["reason"], order["day"])
        order["left"] = [a for a in order["left"] if a not in ready]
        if not order["left"]:
            state["open"] = None
    state["last_check"] = now
    today = str(day_of(now))
    state["curve"] = [p for p in state["curve"] if p[0] != today][-1500:] + [[today, round(book.equity(account), 2)]]


def run(directory, decisions, now=None):
    now = now or int(time.time())
    path = directory / "state.json"
    saved = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"version": 2, "agents": {}}
    if saved["version"] == 1 and not saved["account"]["trades"]:    # first hours with a single account, never traded
        saved = {"version": 2, "agents": {}}
    if saved["version"] != 2:
        raise ValueError("Unsupported state version")
    snap, state = feeds.snapshot(now), saved
    snap["accounts"], snap["last_decisions"] = {}, {}
    for name in AGENTS:
        agent = state["agents"].setdefault(name, new_state(now))
        step(agent, snap, decisions / name)
        total = book.equity(agent["account"])
        snap["accounts"][name] = {"equity": round(total, 2), "weights": {a: round(n * agent["account"]["mark"][a] / total, 3) for a, n in agent["account"]["units"].items()}}
        snap["last_decisions"][name] = agent["log"][-7:]
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in (("state.json", json.dumps(state, ensure_ascii=False)), ("market.json", json.dumps(snap, ensure_ascii=False)), ("REPORT.md", report.render(state["agents"]))):
        tmp = directory / (name + ".tmp")
        tmp.write_text(content + "\n", encoding="utf-8")
        tmp.replace(directory / name)
    return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--decisions", type=Path, required=True)
    args = parser.parse_args()
    if any(os.environ.get(flag, "false").lower() != "false" for flag in ("LIVE_ENABLED", "AI_ALLOW_REMOTE")) or "LIVE_ACK" in os.environ:
        parser.error("Only paper simulation is allowed")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    result = run(args.state_dir.resolve(), args.decisions.resolve())
    for agent_name, agent_state in result["agents"].items():
        logging.info("%s: equity %.2f, trades %d", agent_name, book.equity(agent_state["account"]), len(agent_state["account"]["trades"]))
