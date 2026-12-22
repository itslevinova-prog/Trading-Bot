"""H-043 Aktien im Fokus: 5-minute opening-range breakout on US "stocks in play".

Pure, JSON-serialisable paper logic without network access. Bars are tuples
(start_epoch_seconds, open, high, low, close, volume). Rules follow Zarattini,
Barbon & Aziz (2023), "A Profitable Day Trading Strategy for the U.S. Equity
Market": pick the stocks with the highest relative volume in the first five
minutes, trade only in the direction of the first candle, enter on a break of
the opening range, always flat at the close. The original profiles stop at the
other side of the opening range; the "atr" profiles use the paper's stop of
10 % of the 14-day ATR from the entry.
"""

from datetime import datetime, time as dtime
import math
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
OPEN = dtime(9, 30)
SELECT_FROM = dtime(9, 36)      # first 5-minute candle is complete (plus data delay)
SELECT_UNTIL = dtime(10, 30)    # give up for the day afterwards (holiday, data outage)
FLAT_AT = dtime(15, 55)         # close everything five minutes before the bell
CLOSE = dtime(16, 0)

TOP_N = 20
MIN_RVOL = 1.0
MIN_PRICE = 5.0
MIN_AVG_VOLUME = 1_000_000
MIN_ATR = 0.50
LOOKBACK = 14
MIN_HISTORY = 10
SLIPPAGE = 0.0002               # 0.02 % per fill; US brokers charge no commission
MAX_BACKFILL = 15 * 60          # after a restart, replay at most 15 minutes of bars
START_BALANCE = 10_000.0
ATR_STOP = 0.10                 # paper rule: stop 10 % of the 14-day ATR away from the entry
# risk per trade (share of the account), max. exposure (x account), stop rule, min. relative volume
PROFILES = {
    "vorsichtig": {"risk": 0.005, "exposure": 1.0, "stop": "range", "min_rvol": MIN_RVOL},
    "normal": {"risk": 0.01, "exposure": 2.0, "stop": "range", "min_rvol": MIN_RVOL},
    "aggressiv": {"risk": 0.02, "exposure": 4.0, "stop": "range", "min_rvol": MIN_RVOL},
    # Added 21.12.2026: stop as in the paper (10 % ATR from the entry) and 4x
    # leverage as in the paper; "atr-fokus" additionally needs at least twice the
    # normal opening volume, because the universe has only ~100 large caps.
    "atr": {"risk": 0.01, "exposure": 4.0, "stop": "atr", "min_rvol": MIN_RVOL},
    "atr-fokus": {"risk": 0.01, "exposure": 4.0, "stop": "atr", "min_rvol": 2.0},
}
# Retired accounts keep their history but open no new trades.
RETIRED = {
    "aggressiv": "Seit 21.12.2026 stillgelegt: gleiche Trades wie normal, nur mit doppeltem Risiko; "
                 "verdoppelte bis dahin nur den Verlust.",
    "vorsichtig": "Seit 22.12.2026 stillgelegt: rund −2 % nach 60 Trades, ersetzt durch atr und atr-fokus "
                  "mit dem Stop aus dem Paper.",
    "normal": "Seit 22.12.2026 stillgelegt: rund −4 % nach 57 Trades, ersetzt durch atr und atr-fokus "
              "mit dem Stop aus dem Paper.",
}


def et(ts):
    return datetime.fromtimestamp(ts, ET)


def session_open(day):
    return int(datetime.combine(day, OPEN, ET).timestamp())


def new_state():
    return {
        "version": 1,
        "day": None,
        "plan": {},
        "plan_done": False,
        "last_bar": None,
        "last_check": None,
        "marks": {},
        "benchmark": None,
        "accounts": {name: new_account() for name in PROFILES},
        "closed": [],
    }


def new_account(since=None):
    return {"balance": START_BALANCE, "open": {}, "since": since}


def add_missing_accounts(state, now):
    """Accounts added after the start begin with the start balance at `now`."""
    for name in PROFILES:
        state["accounts"].setdefault(name, new_account(now))


def atr_and_volume(daily, day):
    """14-day ATR and average daily volume from completed sessions before `day`."""
    days = [bar for bar in daily if et(bar[0]).date() < day][-(LOOKBACK + 1):]
    if len(days) < MIN_HISTORY + 1:
        return None, None
    ranges = [
        max(high - low, abs(high - prev[4]), abs(low - prev[4]))
        for prev, (_, _, high, low, _, _) in zip(days[:-1], days[1:])
    ]
    return sum(ranges) / len(ranges), sum(bar[5] for bar in days[1:]) / len(days[1:])


def select(day, bars5m, daily):
    """Plan for `day`: top stocks in play with direction, trigger and stop."""
    candidates = []
    for ticker, bars in bars5m.items():
        firsts = {}
        for bar in bars:
            moment = et(bar[0])
            if moment.time() == OPEN:
                firsts[moment.date()] = bar
        today = firsts.get(day)
        history = [bar for date, bar in sorted(firsts.items()) if date < day][-LOOKBACK:]
        if not today or len(history) < MIN_HISTORY:
            continue
        base = sum(bar[5] for bar in history) / len(history)
        atr, avg_volume = atr_and_volume(daily.get(ticker, []), day)
        _, open_, high, low, close, volume = today
        if base <= 0 or atr is None:
            continue
        rvol = volume / base
        if (open_ < MIN_PRICE or avg_volume < MIN_AVG_VOLUME or atr < MIN_ATR
                or rvol < MIN_RVOL or close == open_ or high <= low):
            continue
        side = "long" if close > open_ else "short"
        candidates.append({
            "ticker": ticker, "side": side, "rvol": rvol, "first_move": close / open_ - 1,
            "trigger": high if side == "long" else low, "stop": low if side == "long" else high,
            "or_high": high, "or_low": low, "atr": atr, "status": "wartet",
        })
    candidates.sort(key=lambda item: (-item["rvol"], item["ticker"]))
    plan = {}
    for rank, item in enumerate(candidates[:TOP_N], 1):
        item["rank"] = rank
        plan[item["ticker"]] = item
    return plan


def roll_day(state, day):
    """Start a new session: anything still open is closed at its last price."""
    if state["day"] == str(day):
        return
    flatten(state, state["last_check"] or 0, "close")
    state.update(day=str(day), plan={}, plan_done=False, last_bar=None)


def set_plan(state, plan):
    state["plan"], state["plan_done"] = plan, True


def stop_price(profile, plan, fill):
    if profile["stop"] == "atr":
        distance = ATR_STOP * plan["atr"]
        return fill - distance if plan["side"] == "long" else fill + distance
    return plan["stop"]


def entry_reason(plan, fill, stop, rule):
    direction = "gestiegen" if plan["side"] == "long" else "gefallen"
    action = "Kauf über dem Hoch" if plan["side"] == "long" else "Short unter dem Tief"
    stop_text = ("10 % der Tagesschwankung (ATR) vom Einstieg" if rule == "atr"
                 else "andere Seite der ersten 5 Minuten")
    return (
        f"Aktie im Fokus (Rang {plan['rank']}/{TOP_N}): Volumen der ersten 5 Minuten "
        f"{plan['rvol']:.1f}× so hoch wie normal; erste Kerze {direction} ({plan['first_move']:+.2%}). "
        f"{action} der ersten 5 Minuten ({plan['trigger']:.2f} USD), Einstieg {fill:.2f} USD, "
        f"Stop {stop:.2f} USD ({stop_text})."
    )


def open_trade(state, name, plan, fill, ts):
    if name in RETIRED or name not in PROFILES:
        return
    profile = PROFILES[name]
    if plan["rvol"] < profile["min_rvol"]:
        return
    account = state["accounts"][name]
    equity = account["balance"]
    stop = stop_price(profile, plan, fill)
    distance = fill - stop if plan["side"] == "long" else stop - fill
    if distance <= 0:
        return
    used = sum(trade["qty"] * trade["entry"] for trade in account["open"].values())
    qty = min(math.floor(equity * profile["risk"] / distance),
              math.floor((equity * profile["exposure"] - used) / fill))
    if qty < 1:
        return
    account["open"][plan["ticker"]] = {
        "account": name, "ticker": plan["ticker"], "side": plan["side"], "qty": qty,
        "entry": fill, "entry_time": ts, "stop": stop, "risk": qty * distance,
        "reason": entry_reason(plan, fill, stop, profile["stop"]),
    }


def close_trade(state, name, ticker, price, ts, reason):
    account = state["accounts"][name]
    trade = account["open"].pop(ticker)
    sign = 1 if trade["side"] == "long" else -1
    exit_price = price * (1 - sign * SLIPPAGE)
    pnl = sign * (exit_price - trade["entry"]) * trade["qty"]
    account["balance"] += pnl
    trade.update(exit=exit_price, exit_time=ts, exit_reason=reason, pnl=pnl, balance_after=account["balance"])
    state["closed"].append(trade)


def flatten(state, ts, reason):
    for name, account in state["accounts"].items():
        for ticker in list(account["open"]):
            price = state["marks"].get(ticker, account["open"][ticker]["entry"])
            close_trade(state, name, ticker, price, ts, reason)
    for plan in state["plan"].values():
        if plan["status"] == "wartet":
            plan["status"] = "kein Ausbruch"


def stop_hit(state, ticker, bar):
    _, open_, high, low, _, _ = bar
    for name, account in state["accounts"].items():
        trade = account["open"].get(ticker)
        if not trade:
            continue
        if trade["side"] == "long" and low <= trade["stop"]:
            close_trade(state, name, ticker, min(trade["stop"], open_), bar[0] + 60, "stop")
        elif trade["side"] == "short" and high >= trade["stop"]:
            close_trade(state, name, ticker, max(trade["stop"], open_), bar[0] + 60, "stop")


def step(state, now, bars1m):
    """Apply all completed one-minute bars since the last check, in time order."""
    day = et(now).date()
    first_bar = session_open(day) + 300
    start = max(state["last_bar"] or 0, now - MAX_BACKFILL, first_bar - 1)
    events = sorted(
        (bar[0], ticker, bar)
        for ticker, bars in bars1m.items() if ticker in state["plan"]
        for bar in bars if start < bar[0] and bar[0] + 60 <= now
    )
    for ts, ticker, bar in events:
        state["marks"][ticker] = bar[4]
        state["last_bar"] = max(state["last_bar"] or 0, ts)
        if et(ts).time() >= FLAT_AT:
            continue
        stop_hit(state, ticker, bar)
        plan = state["plan"][ticker]
        if plan["status"] != "wartet":
            continue
        _, open_, high, low, _, _ = bar
        if plan["side"] == "long" and high >= plan["trigger"]:
            fill = max(plan["trigger"], open_) * (1 + SLIPPAGE)
        elif plan["side"] == "short" and low <= plan["trigger"]:
            fill = min(plan["trigger"], open_) * (1 - SLIPPAGE)
        else:
            continue
        plan["status"] = "eingestiegen"
        for name in state["accounts"]:
            open_trade(state, name, plan, fill, ts + 60)
        stop_hit(state, ticker, bar)  # conservative: same candle may reach the stop as well
    if et(now).time() >= FLAT_AT:
        flatten(state, now, "close")
    state["last_check"] = now


def mark_benchmark(state, price, ts):
    if not price:
        return
    if state["benchmark"] is None:
        state["benchmark"] = {"start": price, "start_time": ts}
    state["benchmark"].update(last=price, last_time=ts)
