"""Run the trend bot (H-052) once in paper mode.

Every missed decision is replayed in order, so late runs change nothing. Bitcoin: decision on the finished bars at
01:00, 09:00 and 17:00 UTC, fill at the open one hour later. Nasdaq: decision at the close, fill at the next close.
"""

import argparse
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
import rules  # noqa: E402

KILL_FILE = HERE / "STOP"


def new_state(now):
    return {"version": 1, "since": now, "btc_done": None, "qqq_done": None, "account": book.new_account(), "start": {}, "votes": {}, "curve": [], "problems": [], "last_check": None}


def limited(before, target, kill):
    """With the STOP file positions can only shrink."""
    if not kill:
        return target
    return 0.0 if before * target <= 0 else min(abs(before), abs(target)) * (1 if before > 0 else -1)


def reason(asset, row):
    total = int(row.up + row.down) if asset == "QQQ" else len(rules.DAYS) * 3
    return f"{int(row.up)} von {total} Trendregeln zeigen nach oben, {int(row.down)} nach unten. Schwankung {row.volatility:.0%} pro Jahr."


def btc_step(state, bars, now, kill=False):
    """Replay all decisions whose fill bar has started."""
    account, targets = state["account"], rules.btc_targets(bars.close.iloc[:-1])     # the last bar is not finished
    state["start"].setdefault("BTC", float(bars.open.iloc[-1]))
    done = state["btc_done"]
    if done is None:        # first run: only decisions whose fill is still ahead
        done = max((int(t) for t in targets.index if t + 2 * rules.HOUR <= state["since"]), default=0)
    for bar, row in targets.iterrows():
        fill = int(bar) + 2 * rules.HOUR
        if bar <= done or fill > now or fill not in bars.index:
            continue
        weight = limited(account["weight"]["BTC"], float(row.weight), kill)
        book.rebalance(account, "BTC", fill, float(bars.open[fill]), weight, reason("BTC", row))
        done = int(bar)
    state["btc_done"] = done
    if len(targets):
        last = targets.iloc[-1]
        state["votes"]["BTC"] = {"up": int(last.up), "down": int(last.down), "total": len(rules.DAYS) * 3, "weight": float(last.weight)}
    book.mark(account, "BTC", float(bars.close.iloc[-1]))
    book.carry(account, "BTC", now)


def qqq_step(state, days, now, kill=False):
    """Replay all sessions after the start: dividend, then the decision of the session before at this close."""
    account, targets = state["account"], rules.qqq_targets(days.adjusted)
    state["start"].setdefault("QQQ", float(days.raw.iloc[-1]))
    if state["qqq_done"] is None:
        state["qqq_done"] = str(days.index[-1].date())
    for place in range(1, len(days)):
        day, before = days.index[place], days.index[place - 1]
        if str(day.date()) <= state["qqq_done"]:
            continue
        ts, price = feeds.close_time(day.date()), float(days.raw.iloc[place])
        book.dividend(account, "QQQ", float(days.dividend.iloc[place]))
        if before in targets.index:
            row = targets.loc[before]
            book.rebalance(account, "QQQ", ts, price, limited(account["weight"]["QQQ"], float(row.weight), kill), reason("QQQ", row))
        state["qqq_done"] = str(day.date())
    last = targets.iloc[-1]
    state["votes"]["QQQ"] = {"up": int(last.up), "down": int(last.down), "total": len(rules.QQQ_DAYS), "weight": float(last.weight)}
    book.mark(account, "QQQ", float(days.raw.iloc[-1]))


def run(directory, now=None, since=None):
    now = now or int(time.time())
    path = directory / "state.json"
    state = json.loads(path.read_text(encoding="utf-8")) if path.exists() else new_state(since or now)
    if state["version"] != 1:
        raise ValueError("Unsupported state version")
    kill, state["problems"] = KILL_FILE.exists(), []
    for label, load, step in (("Nasdaq", feeds.qqq_days, qqq_step), ("Bitcoin", feeds.btc_hours, btc_step)):
        try:
            data = load(now)
        except feeds.FeedError as error:
            logging.warning("%s: %s", label, error)
            state["problems"].append(label)
            continue
        step(state, data, now, kill)
    state["last_check"] = now
    day = time.strftime("%Y-%m-%d", time.gmtime(now))
    state["curve"] = [p for p in state["curve"] if p[0] != day][-1500:] + [[day, round(book.equity(state["account"]), 2)]]
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in (("state.json", json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\n"), ("REPORT.md", report.render(state))):
        tmp = directory / (name + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(directory / name)
    return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    args = parser.parse_args()
    if any(os.environ.get(flag, "false").lower() != "false" for flag in ("LIVE_ENABLED", "AI_ALLOW_REMOTE")) or "LIVE_ACK" in os.environ:
        parser.error("Only paper simulation is allowed")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    result = run(args.state_dir.resolve())
    logging.info("Equity %.2f, votes %s, problems %s", book.equity(result["account"]), result["votes"], result["problems"])
