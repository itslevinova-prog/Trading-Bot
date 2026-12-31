"""TikTok Strategy (H-054), paper only: writes the market snapshot for the agent and replays its stored plan after the session."""

import argparse
from datetime import datetime, timedelta, timezone
import importlib.util
import json
import logging
import os
from pathlib import Path
import sys
import time
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import engine  # noqa: E402


def other(name, path):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


session = other("session_engine", "ldn-nq/engine.py")
market = other("session_market", "ldn-nq/market.py")
LONDON, ZURICH = ZoneInfo("Europe/London"), ZoneInfo("Europe/Zurich")
SETTLE = 15 * 60        # Yahoo futures are delayed, replay a bit after the end
KEEP = ("side", "k", "run", "level", "extreme", "es_extreme", "structure", "bos_close", "entry_open")


def by_period(first, now):
    """On 30.12.2026 Yahoo returned no futures bars for date ranges, but did for a period of eight days."""
    try:
        data = market.yf.download(list(market.SYMBOLS.values()), interval="1m", period="8d", group_by="ticker", auto_adjust=False, prepost=True, progress=False, threads=False)
    except Exception as error:  # yfinance raises many different exception types
        raise market.MarketDataError(str(error)) from error
    have = set() if data is None or data.empty else set(data.columns.get_level_values(0))
    bars = {k: [b for b in market._bars(data[s]) if first <= b[0] < now] if s in have else [] for k, s in market.SYMBOLS.items()}
    if not bars["nq"]:
        raise market.MarketDataError("no NQ one-minute data by period")
    return bars


def load_bars(first, now, tries=5, pause=45):
    """Yahoo sometimes answers without data. Try again, also when only the S&P 500 is missing (needed for SMT)."""
    best = None
    for attempt in range(tries):
        for source in (lambda: market.download(first, now, now), lambda: by_period(first, now)):
            try:
                data = source()
                if data["es"]:
                    return data
                best = best or data
            except market.MarketDataError as error:
                logging.warning("Attempt %d: %s", attempt + 1, error)
        if attempt + 1 < tries:
            time.sleep(pause)
    if best is None:
        raise market.MarketDataError("no NQ one-minute data after several tries")
    return best


def five_minutes(bars):
    out = {}
    for ts, open_, high, low, close, volume in bars:
        row = out.setdefault(ts // 300 * 300, [open_, high, low, close, 0])
        row[1], row[2], row[3], row[4] = max(row[1], high), min(row[2], low), close, row[4] + int(volume)
    return [[datetime.fromtimestamp(ts, LONDON).strftime("%m-%d %H:%M"), *row] for ts, row in sorted(out.items())]


def snapshot(data, day, now):
    """What the agent sees: bars since the last London open, finished setups of today and of Tuesday to Friday of last week."""
    start, _ = session.session_bounds(day)
    clock = lambda ts: datetime.fromtimestamp(ts, LONDON).strftime("%H:%M")  # noqa: E731
    before = day - timedelta(days=1)
    while before.weekday() > 4:
        before -= timedelta(days=1)
    since = session.session_bounds(before)[0]
    recent = {k: five_minutes([b for b in v if since <= b[0] and b[0] + 60 <= now]) for k, v in data.items()}
    events, notes = session.find_setups(data["nq"], data["es"], day, upto=now)
    past = []
    for old in session.history_days(day, 1):
        for event in session.find_setups(data["nq"], data["es"], old)[0]:
            result = session.simulate(event, end=session.session_bounds(old)[1], final=True)
            past.append({"day": str(old), "bos": clock(event["bos_ts"]), "result": result.get("exit_reason") or result.get("skip")} | {k: event.get(k) for k in KEEP})
    ranges = {}
    for old in session.history_days(day, 1):
        a, b = session.session_bounds(old)
        bars = [x for x in data["nq"] if a <= x[0] < b]
        if bars:
            ranges[str(old)] = {"open": bars[0][1], "high": max(x[2] for x in bars), "low": min(x[3] for x in bars), "close": bars[-1][4]}
    return {"time": now, "day": str(day), "london_time": clock(now), "columns": "five-minute bars since the last London open: London time, open, high, low, close, volume", "bars": recent,
            "setups_today": [{"bos": clock(e["bos_ts"])} | {k: e.get(k) for k in KEEP} for e in events], "notes_today": [n["text"] for n in notes][-40:],
            "last_week_setups": past, "last_week_sessions": ranges}


def new_state(now):
    return {"version": 1, "since": now, "balance": engine.START, "days": [], "last_check": None}


def replay(state, data, plans, now):
    """Every weekday since the start whose session is over and that is not booked yet."""
    done = {d["day"] for d in state["days"]}
    day = datetime.fromtimestamp(state["since"], LONDON).date()
    while day <= datetime.fromtimestamp(now, LONDON).date():
        name, (start, end) = str(day), session.session_bounds(day)
        path, stamp = plans / f"{name}.json", plans / f"{name}.time"
        if day.weekday() < 5 and name not in done and now >= end + SETTLE and path.exists() and stamp.exists():
            entry = {"day": name, "trades": [], "problem": None, "summary": ""}
            try:
                plan, stored = json.loads(path.read_text(encoding="utf-8")), int(stamp.read_text().strip())
                orders = engine.check(plan)
                entry["summary"], entry["steps"], entry["stored"] = str(plan.get("summary", ""))[:1500], plan["steps"], stored
                bars = [b for b in data["nq"] if start <= b[0] < end]
                if len(bars) < 100:
                    entry["problem"] = "zu wenig Kurse"
                else:
                    entry["trades"] = engine.play(orders, bars, data["es"], max(stored, start - engine.DELAY), end, state["balance"])
            except (ValueError, KeyError, TypeError, AttributeError) as error:
                entry["problem"] = str(error)
            state["balance"] += sum(t["net"] for t in entry["trades"])
            entry["balance"] = state["balance"]
            state["days"].append(entry)
        day += timedelta(days=1)


def report(state):
    money = lambda v: f"{v:,.2f}".replace(",", "’") + " USD"  # noqa: E731
    moment = lambda ts: datetime.fromtimestamp(ts, timezone.utc).astimezone(ZURICH).strftime("%d.%m.%Y %H:%M")  # noqa: E731
    trades = [t for d in state["days"] for t in d["trades"] if "skip" not in t]
    lines = ["# TikTok Strategy (H-054)", "",
             f"Ein Claude-Agent geht vor jedem Plan 20 Schritte durch. Nasdaq-Future (MNQ), London-Session 09:00–13:00 Schweizer Zeit. Nur Paper-Trading, Start {moment(state['since'])}, letzter Check {moment(state['last_check'])}.", "",
             f"**Kontostand: {money(state['balance'])} ({(state['balance'] / engine.START - 1) * 100:+.2f}%)** · Tage mit Plan: {len(state['days'])} · Trades: {len(trades)} · im Plus: {sum(t['net'] > 0 for t in trades)}", "", "## Letzte 15 Tage", ""]
    if not state["days"]:
        lines.append("Noch kein Plan.")
    for d in reversed(state["days"][-15:]):
        lines += [f"### {d['day']}", "", f"Nicht gehandelt: {d['problem']}." if d["problem"] else d["summary"] or "Ohne Zusammenfassung.", ""]
        for t in d["trades"]:
            side = "Wette auf steigend" if t["side"] == "long" else "Wette auf fallend"
            lines.append(f"- {side}, Sweep-Level {t['sweep']:.2f}: kein Einstieg, {t['skip']}." if "skip" in t else
                         f"- {moment(t['ts'])} · {side}, {t['size']} MNQ zu {t['entry']:.2f}, Stop {t['stop']:.2f}, Ziel {t['target']:.2f} → {t['reason']} zu {t['exit']:.2f}: **{money(t['net'])}**. {t['why']}")
        if not d["trades"] and not d["problem"]:
            lines.append("- Kein Trade.")
        lines.append("")
    return "\n".join(lines + ["Schritte: `tiktok-strategy/STEPS.md`. Kein Gewinnversprechen.", ""])


def run(directory, plans, now=None):
    now = now or int(time.time())
    path = directory / "state.json"
    state = json.loads(path.read_text(encoding="utf-8")) if path.exists() else new_state(now)
    if state["version"] != 1:
        raise ValueError("Unsupported state version")
    day = datetime.fromtimestamp(now, LONDON).date()
    first = session.session_bounds(session.history_days(day, 1)[0])[0] - 3600
    data = load_bars(first, now)
    replay(state, data, plans, now)
    state["last_check"] = now
    snap = snapshot(data, day, now) | {"balance": state["balance"], "last_days": state["days"][-5:]}
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in (("state.json", json.dumps(state, ensure_ascii=False)), ("market.json", json.dumps(snap, ensure_ascii=False)), ("REPORT.md", report(state))):
        tmp = directory / (name + ".tmp")
        tmp.write_text(content + "\n", encoding="utf-8")
        tmp.replace(directory / name)
    return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--plans", type=Path, required=True)
    args = parser.parse_args()
    if any(os.environ.get(flag, "false").lower() != "false" for flag in ("LIVE_ENABLED", "AI_ALLOW_REMOTE")) or "LIVE_ACK" in os.environ:
        parser.error("Only paper simulation is allowed")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    result = run(args.state_dir.resolve(), args.plans.resolve())
    logging.info("Done, days %d", len(result["days"]))  # the log is public: no results
