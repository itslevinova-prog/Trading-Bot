"""Run the mix bot (H-048) once in paper mode: US part after the close, funding part once per UTC day.

All decisions follow fixed rules on finished bars. The US part is replayed session by session, so a late or missed
run changes nothing as long as Yahoo still has the minutes (28 days). The funding part uses the prices of the run.
"""

import argparse
from datetime import date, datetime, time as dtime, timedelta, timezone
import json
import logging
import os
from pathlib import Path
import sys
import time
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "ldn-nq")]

import book  # noqa: E402
import claude  # noqa: E402
import feeds  # noqa: E402
import market  # noqa: E402
import report  # noqa: E402
import signals  # noqa: E402

NEW_YORK = ZoneInfo("America/New_York")
SINCE = "2026-12-22"        # first forward session
SETTLE = 20 * 60            # wait after the last fill, Yahoo can be late
FILL_DELAY = 5 * 60         # decisions use the official close, fills happen five minutes later
WINDOW, ENTER = 7, 0.0005   # funding: average of 7 days above 0.05 % per day
MIN_VOLUME = 1e6
MIN_PREMIUM = -0.01
KILL_FILE = HERE / "STOP"


def stamp(day, clock):
    return int(datetime.combine(day, clock, NEW_YORK).timestamp())


def session_end(day):
    """16:00 New York time, 13:00 on the usual half days."""
    thanksgiving = date(day.year, 11, 1) + timedelta(days=(3 - date(day.year, 11, 1).weekday()) % 7 + 21)
    half = day == thanksgiving + timedelta(days=1) or (day.month, day.day) in ((12, 24), (7, 3))
    return stamp(day, dtime(13 if half else 16, 0))


def price_at(bars, ts, patience=20 * 60):
    """Open of the first minute bar at or after `ts`; None if there is none in time."""
    found = [t for t in bars if ts <= t < ts + patience]
    return bars[min(found)] if found else None


def new_state():
    return {"version": 1, "since": SINCE, "last_day": None, "claude": claude.new_book(SINCE), "claude_used": 0, "last_check": None,
            "funding_day": None, "funding_paid_until": None, "accounts": {name: book.new_account(name) for name in book.ACCOUNTS}, "notes": []}


def dip_reason(share, before, f):
    return (f"{round(share * 100)} % der Kauf-Stufen aktiv (vorher {round(before * 100)} %): {f['down']} Minustage in Folge, RSI(2) bei {f['rsi2']:.0f}, "
            f"Schluss bei {f['place']:.0%} der Tagesspanne, {'über' if f['trend'] else 'unter'} dem 200-Tage-Schnitt. Regel: Schwäche kaufen, in die Erholung verkaufen.")


def night_reason(share, f):
    return f"{round(share * 100)} % der Nacht-Regeln dafür: schwacher Schluss bei {f['place']:.0%} der Tagesspanne im Aufwärtstrend. Regel: vom Schluss bis zur nächsten Eröffnung halten."


def us_day(state, day, days, minutes, kill=False):
    """One finished US session: night exit at the open, Claude rule, then dips and nights after the close."""
    ts = pd_day(day)
    opened, filled = stamp(day, dtime(9, 30)), session_end(day) + FILL_DELAY
    first, last, shares, nights, why_dips, why_night, yields = {}, {}, {}, {}, {}, {}, {}
    for symbol, frames in days.items():
        if ts not in frames["raw"].index:
            continue
        raw, past = frames["raw"].loc[ts], frames["adjusted"].loc[:ts]
        first[symbol] = price_at(minutes[symbol], opened) or float(raw.Open)
        last[symbol] = price_at(minutes[symbol], filled) or float(raw.Close)
        f = signals.facts(past)
        shares[symbol] = float(signals.dip_share(past).iloc[-1])
        nights[symbol] = float(signals.night_share(past).iloc[-1])
        why_dips[symbol] = lambda before, s=symbol, f=f: dip_reason(shares[s], before, f)
        why_night[symbol] = night_reason(nights[symbol], f)
        yields[symbol] = float(frames["yield"].loc[ts])
    fresh = [t for t in state["claude"]["closed"][state["claude_used"]:] if t["day"] <= str(day)]
    state["claude_used"] += len(fresh)
    for account in state["accounts"].values():
        previous = date.fromisoformat(state["last_day"]) if state["last_day"] else day
        book.pay_financing(account, (day - previous).days)
        book.pay_dividends(account, yields)
        book.close_night(account, opened, first)
        book.add_claude(account, fresh)
        held = {s: account["dips"][s]["share"] if s in account["dips"] else 0.0 for s in shares}
        wanted = {s: min(held[s], shares[s]) if kill else shares[s] for s in shares}
        book.trade_dips(account, filled, last, wanted, {s: why_dips[s](held[s]) for s in shares})
        if not kill:
            book.open_night(account, filled, last, nights, why_night)
    state["last_day"] = str(day)


def pd_day(day):
    import pandas as pd
    return pd.Timestamp(day)


def check_us(state, now, kill=False):
    days = feeds.daily(signals.ETFS)
    after = state["last_day"] or str(date.fromisoformat(state["since"]) - timedelta(days=1))
    todo = [d.date() for d in days["SPY"]["raw"].index if str(d.date()) > after]
    todo = [d for d in todo if now >= session_end(d) + FILL_DELAY + SETTLE]
    if not todo:
        logging.info("No new finished US session")
        return
    minutes = feeds.minutes(signals.ETFS, stamp(todo[0], dtime(9, 0)), min(now, session_end(todo[-1]) + 3600), now)
    settled = now - 600
    nq = market.download(now - market.MAX_AGE, settled, now)["nq"]
    done = claude.update(state["claude"], nq, kill=kill)
    logging.info("Claude rule: %s", ", ".join(done) or "no new complete session")
    for day in todo:
        us_day(state, day, days, minutes, kill)
        logging.info("US session %s done", day)


def check_funding(state, now, kill=False):
    held = sorted({coin for account in state["accounts"].values() for coin in account["funding"]})
    today = str(datetime.fromtimestamp(now, timezone.utc).date())
    if state["funding_day"] == today or today < state["since"]:
        return
    quotes = feeds.crypto()
    since = state["funding_paid_until"] or now
    rates = {coin: feeds.funding(coin, since, now)[0] for coin in held}
    means = {}
    for coin in sorted(set(held) | {c for c, q in quotes.items() if q["volume"] > MIN_VOLUME}):
        total, hours = feeds.funding(coin, now - WINDOW * feeds.DAY, now)
        if hours >= WINDOW * 24 * 0.9:
            means[coin] = total / WINDOW
    prices = {c: (q["spot"], q["perp"]) for c, q in quotes.items()}
    order = sorted((c for c, m in means.items() if c in quotes and m > ENTER and quotes[c]["volume"] > MIN_VOLUME
                    and quotes[c]["perp"] / quotes[c]["spot"] - 1 > MIN_PREMIUM), key=lambda c: -means[c])
    wanted = [] if kill else [(c, f"Short-Seite bekam im Schnitt der letzten {WINDOW} Tage {means[c]:.3%} pro Tag. Spot gekauft, gleich viel Perpetual verkauft: Der Kurs hebt sich auf, die Gebühr bleibt.") for c in order]
    leave = {c: "Coin auf einer Börse nicht mehr handelbar" for c in held if c not in quotes}
    leave |= {c: f"Funding im {WINDOW}-Tage-Schnitt nicht mehr positiv" for c in held if c not in leave and c in means and means[c] <= 0}
    for account in state["accounts"].values():
        book.mark_funding(account, prices, rates)
        book.trade_funding(account, now, wanted, leave, prices)
    state["funding_day"], state["funding_paid_until"] = today, now
    state["market"] = {"coins": len(means), "above": len(order), "best": [(c, means[c]) for c in sorted(means, key=lambda c: -means[c])[:5]]}
    logging.info("Funding: %d coins checked, %d above the threshold", len(means), len(order))


def load(directory):
    path = directory / "state.json"
    if not path.exists():
        return new_state()
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("version") != 1:
        raise ValueError("Unsupported state version")
    return state


def save(directory, state):
    directory.mkdir(parents=True, exist_ok=True)
    for name, content in (("state.json", json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\n"), ("REPORT.md", report.render(state))):
        tmp = directory / (name + ".tmp")
        tmp.write_text(content, encoding="utf-8")
        tmp.replace(directory / name)


def run(directory, now=None):
    state, now, problems = load(directory), now or int(time.time()), []
    for label, part in (("US-Teil", check_us), ("Funding", check_funding)):
        backup = json.dumps(state)
        try:
            part(state, now, KILL_FILE.exists())
        except (feeds.FeedError, market.MarketDataError) as error:
            logging.warning("%s: market data unavailable: %s", label, error)
            state = json.loads(backup)      # nothing half done
            problems.append(label)
    state["last_check"], state["notes"] = now, problems
    for account in state["accounts"].values():
        account["curve"] = [p for p in account["curve"] if p[0] != str(datetime.fromtimestamp(now, timezone.utc).date())][-800:]
        account["curve"].append([str(datetime.fromtimestamp(now, timezone.utc).date()), round(book.equity(account), 2)])
    save(directory, state)
    return state


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--since", help="Replay from this day in a throw-away state (sanity check only)")
    args = parser.parse_args()
    if any(os.environ.get(flag, "false").lower() != "false" for flag in ("LIVE_ENABLED", "AI_ALLOW_REMOTE")):
        parser.error("Only paper simulation is allowed")
    if "LIVE_ACK" in os.environ:
        parser.error("Live confirmation must be absent")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    if args.since:
        SINCE = args.since
    run(args.state_dir.resolve())
