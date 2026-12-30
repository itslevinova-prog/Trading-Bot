"""TikTok Strategy (H-054): plays the plan of a Claude agent on one-minute NQ bars. Pure logic, paper only.

The agent names a direction, a trigger (break of structure) and a stop. Everything else is fixed here.
Only bars that start after the plan was stored can trigger, so the plan never knows its own result.
"""

STEPS = 20
START = 25_000.0
TICK, POINT, COMMISSION = 0.25, 2.0, 0.75       # MNQ: 2 USD per point, 0.75 USD per contract and side
RISK, MAX_CONTRACTS = 0.01, 20
MIN_STOP, MAX_STOP = 5.0, 100.0
MAX_PLANS, DAY_LOSS = 3, 0.02
BE_TRIGGER, BE_OFFSET = 0.5, 0.05
DELAY = 60                                      # seconds between the stored plan and the first usable bar


def check(plan):
    """Return the clean list of orders or raise ValueError. All 20 steps are mandatory."""
    steps = plan.get("steps") if isinstance(plan, dict) else None
    if not isinstance(steps, dict) or any(len(str(steps.get(str(i), "")).strip()) < 3 for i in range(1, STEPS + 1)):
        raise ValueError("nicht alle 20 Schritte ausgefüllt")
    orders = plan.get("orders")
    if not isinstance(orders, list) or len(orders) > MAX_PLANS:
        raise ValueError("ungültige Aufträge")
    clean = []
    for order in orders:
        side = order["side"]
        trigger, stop = float(order["trigger"]), float(order["stop"])
        if side not in ("long", "short") or not 0 < trigger < 1e6 or not 0 < stop < 1e6 or (trigger - stop) * (1 if side == "long" else -1) <= 0:
            raise ValueError("Richtung, Auslöser und Stop passen nicht zusammen")
        clean.append({"side": side, "trigger": trigger, "stop": stop, "why": str(order.get("why", ""))[:600]})
    return clean


def play(orders, bars, stored, end, equity):
    """Replay the session. An order triggers when a one-minute candle closes beyond its trigger; entry at the next open."""
    first, trades, waiting, position, limit = stored + DELAY, [], list(orders), None, equity * DAY_LOSS
    bars = [b for b in bars if first <= b[0] < end]
    for i, (ts, open_, high, low, close, *_) in enumerate(bars):
        if position:
            _manage(position, ts, open_, high, low)
            if position["exit"] is None and i == len(bars) - 1:
                _close(position, close, end, "Sessionende", slip=True)
            if position["exit"] is not None:
                trades.append(position)
                position = None
        if position or i + 1 >= len(bars) or -sum(t["net"] for t in trades) >= limit:
            continue
        for order in waiting:
            sign = 1 if order["side"] == "long" else -1
            if sign * (close - order["trigger"]) <= 0:
                continue
            waiting.remove(order)
            entry = bars[i + 1][1] + sign * TICK
            distance = sign * (entry - order["stop"])
            if not MIN_STOP <= distance <= MAX_STOP:
                trades.append(order | {"ts": bars[i + 1][0], "skip": f"Stop-Abstand {distance:.2f} Punkte ausserhalb 5–100", "net": 0.0})
                break
            budget = (equity + sum(t["net"] for t in trades)) * RISK
            size = min(MAX_CONTRACTS, int(budget // (distance * POINT)))
            if size < 1:
                trades.append(order | {"ts": bars[i + 1][0], "skip": "Stop zu weit für 1 % Risiko", "net": 0.0})
                break
            position = order | {"ts": bars[i + 1][0], "entry": entry, "size": size, "risk": distance, "current": order["stop"], "target": entry + sign * distance,
                                "breakeven": False, "exit": None, "sign": sign}
            break
    return trades


def _close(p, price, ts, reason, slip):
    p["exit"] = price - p["sign"] * TICK * slip
    p["exit_ts"], p["reason"] = ts, reason
    p["net"] = p["sign"] * (p["exit"] - p["entry"]) * POINT * p["size"] - 2 * COMMISSION * p["size"]


def _manage(p, ts, open_, high, low):
    """Careful inside a candle: stop before target, the break-even stop counts from the next candle on."""
    sign = p["sign"]
    adverse, favorable = (low, high) if sign > 0 else (high, low)
    if sign * (adverse - p["current"]) <= 0:
        worse = min if sign > 0 else max
        _close(p, worse(p["current"], open_), ts + 60, "Break-Even" if p["breakeven"] else "Stop", slip=True)
    elif sign * (favorable - p["target"]) >= 0:
        _close(p, p["target"], ts + 60, "Ziel 1:1", slip=False)
    elif not p["breakeven"] and sign * (favorable - p["entry"]) > BE_TRIGGER * p["risk"]:
        p["breakeven"], p["current"] = True, p["entry"] + sign * BE_OFFSET * p["risk"]
