"""TikTok Strategy (H-054): plays the plan of a Claude agent on one-minute NQ bars. Pure logic, paper only.

The agent plans before the session: a level that must be swept first, the S&P 500 level that must NOT be taken (SMT)
and the trigger (break of structure). Stop, target and break-even are fixed here.
Only bars that start after the plan was stored can trigger, so the plan never knows its own result.
"""

STEPS = 20
START = 25_000.0
TICK, POINT, COMMISSION = 0.25, 2.0, 0.75       # MNQ: 2 USD per point, 0.75 USD per contract and side
RISK, MAX_CONTRACTS = 0.01, 20
MIN_STOP, MAX_STOP = 5.0, 100.0
MAX_PLANS, DAY_LOSS = 3, 0.02
STOP_MARGIN = 2 * TICK                          # stop behind the sweep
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
        side, sign = order["side"], 1 if order["side"] == "long" else -1
        sweep, trigger, spx = (float(order[k]) for k in ("sweep", "trigger", "es_level"))
        if side not in ("long", "short") or not all(0 < v < 1e6 for v in (sweep, trigger, spx)) or sign * (trigger - sweep) <= 0:
            raise ValueError("Richtung, Sweep-Level und Auslöser passen nicht zusammen")
        clean.append({"side": side, "sweep": sweep, "es_level": spx, "trigger": trigger, "why": str(order.get("why", ""))[:600]})
    return clean


def watch(order, high, low, close, spx):
    """Follow one waiting order for one candle. Returns "enter", a reason to drop the order, or None."""
    sign = 1 if order["side"] == "long" else -1
    reach, inside = (low, high)[sign < 0], sign * (close - order["sweep"]) > 0
    if sign * (reach - order["sweep"]) < 0:
        order["extreme"] = reach if order["extreme"] is None else (min if sign > 0 else max)(order["extreme"], reach)
    if order["extreme"] is None:
        return None
    if spx is None:
        order["blind"] = True           # without the S&P 500 a divergence cannot be confirmed
    elif sign * ((spx[3] if sign > 0 else spx[2]) - order["es_level"]) < 0:
        return "S&P 500 nahm sein Level auch, keine SMT-Divergenz"
    order["outside"] = 0 if inside else order["outside"] + 1
    if order["outside"] >= 4:
        return "Ausbruch statt Sweep"
    if inside and sign * (close - order["trigger"]) > 0:
        return "keine S&P-500-Kurse, SMT nicht prüfbar" if order.get("blind") else "enter"
    return None


def play(orders, bars, spx, stored, end, equity):
    """Replay the session: sweep without the S&P 500, back inside, close beyond the trigger, entry at the next open."""
    first, trades, position, limit = stored + DELAY, [], None, equity * DAY_LOSS
    waiting, spx = [o | {"extreme": None, "outside": 0} for o in orders], {b[0]: b for b in spx}
    bars = [b for b in bars if first <= b[0] < end]
    for i, (ts, open_, high, low, close, *_) in enumerate(bars):
        if position:
            _manage(position, ts, open_, high, low)
            if position["exit"] is None and i == len(bars) - 1:
                _close(position, close, end, "Sessionende", slip=True)
            if position["exit"] is not None:
                trades.append(position)
                position = None
        busy = position is not None or i + 1 >= len(bars) or -sum(t["net"] for t in trades) >= limit
        for order in list(waiting):
            sign, verdict = 1 if order["side"] == "long" else -1, watch(order, high, low, close, spx.get(ts))
            if verdict is None:
                continue
            waiting.remove(order)
            if verdict != "enter" or busy:
                trades.append(order | {"ts": ts, "skip": verdict if verdict != "enter" else "schon eine Position offen oder Schluss für heute", "net": 0.0})
                continue
            order["stop"] = order["extreme"] - sign * STOP_MARGIN
            entry = bars[i + 1][1] + sign * TICK
            distance = sign * (entry - order["stop"])
            if not MIN_STOP <= distance <= MAX_STOP:
                trades.append(order | {"ts": bars[i + 1][0], "skip": f"Stop-Abstand {distance:.2f} Punkte ausserhalb 5–100", "net": 0.0})
                continue
            budget = (equity + sum(t["net"] for t in trades)) * RISK
            size = min(MAX_CONTRACTS, int(budget // (distance * POINT)))
            if size < 1:
                trades.append(order | {"ts": bars[i + 1][0], "skip": "Stop zu weit für 1 % Risiko", "net": 0.0})
                continue
            position = order | {"ts": bars[i + 1][0], "entry": entry, "size": size, "risk": distance, "current": order["stop"], "target": entry + sign * distance,
                                "breakeven": False, "exit": None, "sign": sign}
            busy = True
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
