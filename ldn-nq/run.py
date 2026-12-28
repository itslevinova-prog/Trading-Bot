"""Run the H-044 London-session NQ bot in paper mode (5-minute passes or replay of the last session).

Every pass downloads the completed one-minute candles of the running London
session and replays them strictly in time order with the same engine. Trades of
a session are frozen once it has ended.
"""

import argparse
import json
import logging
import os
from pathlib import Path
import subprocess
import time

import claude
import engine
from engine import CONFIG, RETIRED, START_BALANCE, VARIANTS, history_days, learn, london, session_bounds
import market
from market import MarketDataError
from report import render

STATE_FILE = "state.json"
REPORT_FILE = "REPORT.md"
POLL = 300          # seconds between passes
LEAD = 15 * 60      # start working 15 minutes before the London open
SETTLE = 10 * 60    # freeze a session 10 minutes after its end (delayed data)
CLAUDE_START = {"claude": "2026-12-22", "claude-trend": "2026-12-22", "claude-nacht": "2026-12-23"}  # first forward sessions (H-047)
KILL_FILE = Path(__file__).resolve().with_name("STOP")


def new_state():
    return {
        "version": 1,
        "balances": {name: START_BALANCE for name in VARIANTS},
        "today": None,
        "days": [],
        "closed": [],
        "last_check": None,
        **{name: claude.new_book(CLAUDE_START[name]) for name in claude.VARIANTS},
    }


def build_history(day, now):
    """Pattern statistics per variant from the Tuesday–Friday sessions of the weeks before `day`."""
    active = {name: variant for name, variant in VARIANTS.items() if name not in RETIRED}
    weeks = max(variant["weeks"] for variant in active.values())
    days = history_days(day, weeks)
    first, _ = session_bounds(days[0])
    _, last = session_bounds(days[-1])
    data = market.download(first - CONFIG["preload_minutes"] * 60 - 600, last + 60, now)
    stats = {}
    for name, variant in active.items():
        chosen = history_days(day, variant["weeks"])
        stats[name] = learn(data["nq"], data["es"], chosen)
    return stats, [str(d) for d in days]


def process(state, day, now):
    """One pass for `day` at time `now`; freezes the day once it is over."""
    start, end = session_bounds(day)
    today = state["today"]
    if not today or today["day"] != str(day):
        stats, days = build_history(day, now)
        today = state["today"] = {"day": str(day), "final": False, "stats": stats, "history_days": days, "result": None}
    if today["final"]:
        return
    final = now >= end + SETTLE
    data = market.download(start - CONFIG["preload_minutes"] * 60 - 600, min(now, end), now)
    today["result"] = engine.evaluate_day(data["nq"], data["es"], day, today["stats"], min(now, end),
                                          state["balances"], kill=KILL_FILE.exists(), final=final)
    today["result"]["checked"] = now
    if final:
        freeze(state)


def freeze(state):
    today = state["today"]
    summary = {"day": today["day"], "events": today["result"]["events"], "variants": {}}
    for name, block in today["result"]["variants"].items():
        pnl = sum(trade["pnl"] for trade in block["trades"])
        state["balances"][name] += pnl
        for trade in block["trades"]:
            state["closed"].append(trade | {"variant": name, "day": today["day"]})
        summary["variants"][name] = {"trades": len(block["trades"]), "pnl": pnl}
    state["days"].append(summary)
    today["final"] = True


def check(state, now):
    day = london(now).date()
    today = state["today"]
    if today and not today["final"] and today["day"] != str(day):
        previous = engine.date.fromisoformat(today["day"])
        try:
            process(state, previous, session_bounds(previous)[1] + SETTLE)
        except MarketDataError as error:
            # Holidays or gaps at Yahoo must not block the following sessions. The day stays
            # in the state for another try until the next session replaces it.
            logging.warning("Session %s skipped, no market data: %s", previous, error)
    state["last_check"] = now
    if day.weekday() >= 5 or now < session_bounds(day)[0] - LEAD:
        return
    process(state, day, now)


def check_claude(state, now):
    """Replay every US session of the "claude" variants that has ended since the last run."""
    settled = now - SETTLE
    data = market.download(now - market.MAX_AGE, settled, now)
    closes = None
    for name, variant in claude.VARIANTS.items():
        if name in claude.RETIRED:
            continue
        if variant and closes is None:
            closes = claude.session_closes(market.download_hourly())
        processed = claude.update(state[name], data["nq"], kill=KILL_FILE.exists(), closes=closes if variant else None,
                                  night=variant.get("night", False))
        logging.info("Variant %s: %s", name, ", ".join(processed) or "no new complete US session")


def load(directory):
    path = directory / STATE_FILE
    if not path.exists():
        return new_state()
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("version") != 1:
        raise ValueError("Unsupported state version")
    for name in claude.VARIANTS:
        state.setdefault(name, claude.new_book(CLAUDE_START[name]))
    return state


def save(directory, state):
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in ((STATE_FILE, json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\n"),
                          (REPORT_FILE, render(state))):
        tmp = directory / (name + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(directory / name)


def publish(directory):
    script = Path(__file__).resolve().with_name("state-branch.sh")
    subprocess.run(["bash", str(script), "publish", str(directory.parent)], check=True)


def done_for_today(state, now):
    day = london(now).date()
    today = state["today"]
    over = now >= session_bounds(day)[1] + SETTLE
    return day.weekday() >= 5 or (over and (today is None or today["day"] != str(day) or today["final"]))


def run(directory, seconds, do_publish):
    state = load(directory)
    try:
        check_claude(state, int(time.time()))
    except MarketDataError as error:
        logging.warning("Variant claude: market data unavailable: %s", error)
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        now = int(time.time())
        try:
            check(state, now)
        except MarketDataError as error:
            logging.warning("Market data unavailable: %s", error)
        save(directory, state)
        if do_publish:
            publish(directory)
        if done_for_today(state, now):
            logging.info("Session finished, stopping until the next scheduled run")
            break
        pause = POLL - time.time() % POLL + 8   # just after each 5-minute mark
        time.sleep(max(1, min(pause, deadline - time.monotonic())))


def replay(directory):
    """Paper replay of the most recent complete London session with the same engine (sanity check)."""
    now = int(time.time())
    day = engine.last_session_day(now)
    state = new_state()
    process(state, day, session_bounds(day)[1] + SETTLE)
    save(directory, state)
    result = state["today"]["result"]
    print(f"Replay {day}: {result['events']} vollständige Setups, {len(result['notes'])} Notizen")
    for name, stats in state["today"]["stats"].items():
        eligible = [key for key, entry in stats.items() if entry["eligible"]]
        print(f"{name:12s} Muster: {len(stats)}, davon zuverlässig: {len(eligible)}")
    for name, balance in state["balances"].items():
        trades = result["variants"][name]["trades"]
        print(f"{name:12s} {balance:10.2f} USD  {balance / START_BALANCE - 1:+.2%}  {len(trades)} Trades")
    diagnose(day, now)


NOTE_KINDS = (("Ausbruch statt Sweep", "Ausbruch"), ("Kein bestätigter Sweep", "nicht zurück"),
              ("keine SMT-Divergenz", "keine SMT"), ("ES-Daten fehlen", "ES fehlt"),
              ("Kein bestätigter Swing", "kein Swing"), ("SMT-Divergenz mit ES bestätigt", "Sweep+SMT"),
              ("Setup verworfen", "verworfen"), ("Setup verfallen", "kein BOS"))


def diagnose(day, now):
    """Per history session: data coverage and where setups get filtered (printed only)."""
    days = history_days(day, max(variant["weeks"] for variant in VARIANTS.values())) + [day]
    first, _ = session_bounds(days[0])
    data = market.download(first - CONFIG["preload_minutes"] * 60 - 600, session_bounds(day)[1] + 60, now)
    print("\nTag         NQ   ES  Setups  " + "  ".join(label for _, label in NOTE_KINDS))
    for each in days:
        start, end = session_bounds(each)
        nq = sum(start <= bar[0] < end for bar in data["nq"])
        es = sum(start <= bar[0] < end for bar in data["es"])
        events, notes = engine.find_setups(data["nq"], data["es"], each)
        counts = [sum(text in note["text"] for note in notes) for text, _ in NOTE_KINDS]
        print(f"{each}  {nq:4d} {es:4d}  {len(events):6d}  " + "  ".join(f"{c:{len(label)}d}" for c, (_, label) in zip(counts, NOTE_KINDS)))
        for event in events:
            trade = engine.simulate(event, CONFIG, end, final=True)
            entry = event["entry_open"]
            risk = abs(entry - event["extreme"])
            print(f"    {engine.hm(event['bos_ts'])} {event['side']:5s} k={event['k']:2d} Risiko {risk:6.2f} Punkte -> "
                  f"{trade.get('skip') or trade['exit_reason']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--duration", type=int, default=0)
    parser.add_argument("--publish", action="store_true")
    parser.add_argument("--replay", action="store_true", help="Replay the last complete London session.")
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
