"""Variant "claude" (H-047): intraday momentum of the US session on NQ, paper only.

The trader's entry (sweep + SMT + BOS) lost money over six years with every
exit and filter tested in lab.py, so this variant uses a different entry: it
follows moves that are larger than usual for the time of day.

Pure logic without network access. Decisions use completed one-minute bars
(start, open, high, low, close, volume) at every half hour; fills are at the
open of the next bar plus slippage. Rules were fixed on 2021-2023 data and
checked on 2024-2026 (see README.md).
"""

import math
from datetime import time as dtime, timedelta

import engine
from engine import CONFIG, NEW_YORK, START_BALANCE

CFG = dict(CONFIG, session_name="US", session_tz=NEW_YORK, session_start=dtime(9, 30), session_end=dtime(16, 0))
LOOKBACK = 14            # sessions used for the usual move
STEP = 30                # decide every 30 minutes
LAST_ENTRY = 360         # no new position after 15:30 New York time
MAX_ONE_CONTRACT = 0.03  # a single contract may risk at most 3 % of the account
STOP_SHARE = 0.5         # safety stop at half the average daily move (claude_lab.py, 21.12.2026)
TREND_DAYS = 50          # "claude-trend" trades only in the direction of this average
NIGHT_TREND_DAYS = 200   # "claude-nacht" also holds NQ overnight while it is above this average
MAX_NIGHT_GAP = 5 * 86_400
VARIANTS = {"claude": {}, "claude-trend": {"trend": True}, "claude-nacht": {"night": True}}
# Kept with their history, but without new trades since 22.12.2026.
RETIRED = {
    "claude-trend": "kein klarer Vorteil gegenüber dem Claude Regel Bot",
    "claude-nacht": "Nacht-Positionen laufen im Claude Geld Bot",
}
MIN_COVERAGE = 0.95      # half days and data gaps are skipped
POINT, FEE = CFG["point_value"], CFG["commission_per_side"]
SLIP = CFG["slippage_ticks"] * CFG["tick"]


def session_days(bars):
    """Complete US sessions as ordered (day, start, bars) tuples."""
    grouped = {}
    for bar in bars:
        moment = engine.local(bar[0], CFG)
        if moment.weekday() < 5 and CFG["session_start"] <= moment.time() < CFG["session_end"]:
            grouped.setdefault(moment.date(), []).append(bar)
    found = []
    for day in sorted(grouped):
        start, end = engine.session_bounds(day, CFG)
        if len(grouped[day]) >= MIN_COVERAGE * (end - start) / 60:
            found.append((day, start, sorted(grouped[day])))
    return found


def profile(start, bars):
    """What later sessions need to know about this one."""
    opening = bars[0][1]
    return {"close": bars[-1][4], "end": bars[-1][0] + 60, "move": abs(bars[-1][4] - opening),
            "by_minute": {(bar[0] - start) // 60: abs(bar[4] / opening - 1) for bar in bars
                          if (bar[0] - start) // 60 % STEP == STEP - 1}}


def contracts(equity, unit):
    """Position size: 1 % risk, but at least one contract as long as it risks no more than 3 %."""
    per_contract = unit * POINT + 2 * FEE
    if per_contract > equity * MAX_ONE_CONTRACT:
        return 0
    return min(CFG["max_contracts"], max(1, math.floor(equity * CFG["risk_per_trade"] / per_contract)))


def trend_side(closes, days=TREND_DAYS):
    """Direction from earlier session closes: last close against the average of the last `days` sessions."""
    recent = closes[-days:]
    return "long" if recent[-1] > sum(recent) / len(recent) else "short"


def trade_session(start, bars, history, equity, safety_stop=True, only=None):
    """All trades of one complete session. `history` holds the profiles of earlier sessions,
    `only` restricts entries to one direction."""
    if len(history) < LOOKBACK:
        return []
    recent = history[-LOOKBACK:]
    unit = sum(item["move"] for item in recent) / LOOKBACK
    qty = contracts(equity, unit)
    if qty < 1 or unit <= 0:
        return []
    opening, previous = bars[0][1], recent[-1]["close"]
    trades, position, value, volume = [], None, 0.0, 0.0

    def close(price, ts, reason):
        sign = 1 if position["side"] == "long" else -1
        fill = price - sign * SLIP
        pnl = (sign * (fill - position["entry"]) * POINT - 2 * FEE) * qty
        trades.append(position | {"exit": fill, "exit_ts": ts, "exit_reason": reason, "pnl": pnl,
                                  "r": pnl / ((unit * POINT + 2 * FEE) * qty)})

    for i, bar in enumerate(bars):
        ts, open_, high, low, price, traded = bar
        if position and safety_stop:
            sign = 1 if position["side"] == "long" else -1
            if sign * ((low if sign > 0 else high) - position["stop"]) <= 0:
                close(min(open_, position["stop"]) if sign > 0 else max(open_, position["stop"]), ts + 60, "stop")
                position = None
        weight = max(traded, 1e-9)
        value += (high + low + price) / 3 * weight
        volume += weight
        if i == len(bars) - 1:
            if position:
                close(price, ts + 60, "session_end")
            break
        minute = (ts - start) // 60
        if minute % STEP != STEP - 1:
            continue
        usual = sum(item["by_minute"].get(minute, 0.0) for item in recent) / LOOKBACK
        upper = max(opening, previous) * (1 + usual)
        lower = min(opening, previous) * (1 - usual)
        vwap = value / volume
        following = bars[i + 1]
        want = "long" if price > upper else "short" if price < lower else None
        if minute + 1 > LAST_ENTRY:
            want = None
        if position:
            long = position["side"] == "long"
            back = price < max(upper, vwap) if long else price > min(lower, vwap)
            if back or (want and want != position["side"]):
                close(following[1], following[0], "momentum_weg")
                position = None
        if not position and want and only in (None, want):
            sign = 1 if want == "long" else -1
            entry = following[1] + sign * SLIP
            position = {"side": want, "qty": qty, "entry": entry, "entry_ts": following[0],
                        "stop": entry - sign * unit * STOP_SHARE, "risk_points": unit * STOP_SHARE,
                        "reason": reason_text(want, ts + 60, price, upper if sign > 0 else lower, usual, vwap, unit * STOP_SHARE, only)}
    return trades


def is_roll(day):
    """Monday before to Tuesday after the quarterly futures expiry (third Friday): the free continuous
    contract jumps when it switches to the next one, which would look like an overnight profit."""
    if day.month not in (3, 6, 9, 12):
        return False
    first = day.replace(day=1)
    expiry = first + timedelta(days=(4 - first.weekday()) % 7 + 14)
    return -4 <= (day - expiry).days <= 4


def night_trade(day, start, opening, history, equity, closes):
    """Long from the previous session close to today's open, only above the 200-session average."""
    if len(history) < LOOKBACK or start - history[-1]["end"] > MAX_NIGHT_GAP or is_roll(day):
        return None
    if trend_side(closes, NIGHT_TREND_DAYS) != "long":
        return None
    unit = sum(item["move"] for item in history[-LOOKBACK:]) / LOOKBACK
    qty = contracts(equity, unit)
    if qty < 1 or unit <= 0:
        return None
    entry, exit_ = history[-1]["close"] + SLIP, opening - SLIP
    pnl = ((exit_ - entry) * POINT - 2 * FEE) * qty
    average = sum(closes[-NIGHT_TREND_DAYS:]) / NIGHT_TREND_DAYS
    return {"side": "long", "qty": qty, "entry": entry, "entry_ts": history[-1]["end"], "stop": None, "risk_points": unit,
            "exit": exit_, "exit_ts": start, "exit_reason": "night_end", "pnl": pnl, "r": pnl / ((unit * POINT + 2 * FEE) * qty),
            "reason": f"Nacht-Position: NQ schloss bei {closes[-1]:.2f} und damit über dem 200-Tage-Durchschnitt "
                      f"({average:.2f}). Der Nasdaq steigt in solchen Phasen im Schnitt über Nacht. Kein Stop möglich."}


def reason_text(side, ts, price, border, usual, vwap, distance, only):
    direction, word = ("über", "steigt") if side == "long" else ("unter", "fällt")
    trend = " Passt zum 50-Tage-Trend." if only else ""
    return (f"Um {engine.hm(ts)} steht NQ bei {price:.2f} und damit {direction} der normalen Schwankung "
            f"({border:.2f}; üblich sind bis zu dieser Uhrzeit {usual:.2%}). Der Kurs {word} stärker als normal, der Bot "
            f"geht mit. VWAP {vwap:.2f}, Not-Stop {distance:.0f} Punkte entfernt.{trend}").replace("%", " %")


def new_book(since):
    return {"balance": START_BALANCE, "since": str(since), "last_day": None, "sessions": 0, "closed": []}


def update(book, bars, kill=False, closes=None, night=False):
    """Process every complete session after the last processed one, in order. Returns processed days.

    With `closes` (session date -> close) only trades with the 50-session trend are allowed;
    a session stays pending as long as fewer than 50 earlier closes are known. With `night` the
    closes (at least 200) decide about the overnight position instead; day trades are unrestricted."""
    needed = NIGHT_TREND_DAYS if night else TREND_DAYS
    history, processed = [], []
    for day, start, session in session_days(bars):
        if str(day) >= book["since"] and (book["last_day"] is None or str(day) > book["last_day"]):
            earlier = [closes[key] for key in sorted(closes) if key < str(day)] if closes is not None else None
            if len(history) >= LOOKBACK and (earlier is None or len(earlier) >= needed):
                only = trend_side(earlier) if earlier and not night else None
                held = night_trade(day, start, session[0][1], history, book["balance"], earlier) if night and not kill else None
                if held:
                    book["balance"] += held["pnl"]
                    book["closed"].append(held | {"day": str(day)})
                made = [] if kill else trade_session(start, session, history, book["balance"], only=only)
                for trade in made:
                    book["balance"] += trade["pnl"]
                    book["closed"].append(trade | {"day": str(day)})
                book["last_day"] = str(day)
                book["sessions"] += 1
                processed.append(str(day))
        history.append(profile(start, session))
    return processed


def session_closes(hourly):
    """Close at 16:00 New York time per weekday from hourly bars; half days have no 15:00 bar."""
    found = {}
    for bar in hourly:
        moment = engine.local(bar[0], CFG)
        if moment.weekday() < 5 and moment.hour == 15 and moment.minute == 0:
            found[str(moment.date())] = bar[4]
    return found
