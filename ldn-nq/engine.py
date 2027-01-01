"""H-044 London session on Nasdaq futures: liquidity sweep + SMT divergence (ES) + 1m break of structure.

Pure, deterministic logic without network access. Bars are tuples
(start_epoch_seconds, open, high, low, close, volume) of one-minute candles,
sorted by time. A bar is only used once it is complete (start + 60 <= decision
time), so every decision uses information that existed at that moment.

Rules come from a specification handed to the repo owner plus the trader's
answers to follow-up questions. Everything the specification left open is a
documented, configurable assumption in CONFIG (see README.md).
"""

from datetime import date, datetime, time as dtime, timedelta
import math
from zoneinfo import ZoneInfo

LONDON = ZoneInfo("Europe/London")
NEW_YORK = ZoneInfo("America/New_York")
ZURICH = ZoneInfo("Europe/Zurich")  # all times in texts are Swiss time

CONFIG = {
    # Session (local time of session_tz, DST handled by zoneinfo)
    "session_name": "London",
    "session_tz": LONDON,
    "session_start": dtime(8, 0),
    "session_end": dtime(12, 0),
    "preload_minutes": 60,          # assumption: bars before the open that may form liquidity levels
    # Swings (trader: two candles on each side)
    "swing_left": 2,
    "swing_right": 2,
    # Liquidity level = "important" swing (trader: by volume and by how extreme it is)
    "level_lookback": 20,           # assumption: swing must be the extreme of the last 20 candles
    "level_volume_window": 60,      # assumption: volume around the swing vs. mean of the 60 candles before
    "level_volume_factor": 1.0,
    # Sweep
    "tick": 0.25,
    "min_penetration_ticks": 1,     # assumption
    "reclaim_bars": 3,              # assumption: close back inside within 3 candles
    "breakout_closes": 2,           # assumption: 2 closes beyond the level = breakout, not a sweep
    # SMT (trader: NQ sweeps, ES does not)
    "smt_required": True,
    # Break of structure (trader: 1m close beyond the last swing, enter right away)
    "bos_max_bars": 15,             # assumption
    # Stop / target / break-even (specification + trader)
    "stop_margin_ticks": 2,         # assumption
    "min_risk_points": 5.0,         # assumption
    "max_risk_points": 100.0,       # assumption (real NQ sweeps were 40–75 points away)
    "rr": 1.0,
    "be_trigger": 0.5,              # more than 50 % of the way to the target
    "be_offset": 0.05,              # 5 % of the stop distance (trader confirmed)
    # Costs and sizing (MNQ)
    "slippage_ticks": 1,            # per market fill (entry, stop, session end); no bid/ask in free data
    "point_value": 2.0,             # MNQ: 2 USD per index point
    "commission_per_side": 0.75,    # USD per contract and fill, incl. exchange fees (assumption)
    "risk_per_trade": 0.01,
    "max_contracts": 20,
    # Risk limits
    "max_trades_per_session": 3,
    "max_daily_loss": 0.02,
    # Historical reliability filter
    "min_samples": 5,
    "min_tp_rate": 0.55,
}

# US session as suggested by the trader after the London backtest (New York morning).
US_SESSION = {"session_name": "US", "session_tz": NEW_YORK, "session_start": dtime(9, 30), "session_end": dtime(12, 0)}

START_BALANCE = 25_000.0
# Variants compared side by side. "vorwoche" follows the specification exactly.
VARIANTS = {
    "vorwoche": {"weeks": 1, "filter": True},
    "3wochen": {"weeks": 3, "filter": True},
    "ohne-filter": {"weeks": 1, "filter": False},
    "strenger": {"weeks": 1, "filter": False, "avoid": True},  # H-056, own account next to "ohne-filter"
}
# H-056: situations the variant "strenger" skips, fixed before its first test.
AVOID = {"first_hour_end": dtime(9, 0), "weekday": 4, "min_risk_points": 20.0}
# Kept with their history, but without new trades since 22.12.2026.
RETIRED = {
    "vorwoche": "fand nie genug Muster, darum kein einziger Trade",
    "3wochen": "fand nie genug Muster, darum kein einziger Trade",
}
SIDE_NAME = {"long": "Long (Kauf)", "short": "Short (Wette auf fallend)"}


def london(ts):
    return datetime.fromtimestamp(ts, LONDON)


def local(ts, cfg=None):
    """Time in the session's own time zone."""
    return datetime.fromtimestamp(ts, (cfg or CONFIG)["session_tz"])


def hm(ts):
    return datetime.fromtimestamp(ts, ZURICH).strftime("%H:%M")


def session_bounds(day, cfg=CONFIG):
    start = int(datetime.combine(day, cfg["session_start"], cfg["session_tz"]).timestamp())
    end = int(datetime.combine(day, cfg["session_end"], cfg["session_tz"]).timestamp())
    return start, end


def history_days(day, weeks):
    """Tuesday to Friday of the `weeks` trading weeks before the week of `day`."""
    monday = day - timedelta(days=day.weekday())
    return [monday - timedelta(weeks=w) + timedelta(days=d) for w in range(weeks, 0, -1) for d in (1, 2, 3, 4)]


def pattern_key(event):
    """Pattern = direction, candles from sweep to BOS (bucketed) and whether 3+ candles ran into the level."""
    k = event["k"]
    bucket = "0-2" if k <= 2 else "3-5" if k <= 5 else "6+"
    run = "3+" if event["run"] >= 3 else "<3"
    return f"{event['side']}|BOS nach {bucket} Kerzen|Anlauf {run}"


def avoid_reason(event, trade, cfg=CONFIG):
    """Why the variant "strenger" skips this setup, or None. Only uses facts known at the entry."""
    moment = local(event["entry_ts"], cfg)
    if moment.weekday() == AVOID["weekday"]:
        return "Freitag"
    if moment.time() < AVOID["first_hour_end"]:
        return "Erste Stunde der Session"
    if trade["risk_points"] < AVOID["min_risk_points"]:
        return f"Stop-Abstand unter {AVOID['min_risk_points']:g} Punkten, Gebühren zu hoch"
    return None


def _is_swing(bars, i, left, right, field, better):
    value = bars[i][field]
    return all(better(value, bars[k][field]) for k in range(i - left, i + right + 1) if k != i)


def _significant(bars, i, kind, cfg):
    field = 2 if kind == "high" else 3
    lo = max(0, i - cfg["level_lookback"] + 1)
    window = [bar[field] for bar in bars[lo:i + 1]]
    extreme = max(window) if kind == "high" else min(window)
    if bars[i][field] != extreme:
        return False
    around = [bar[5] for bar in bars[i - cfg["swing_left"]:i + cfg["swing_right"] + 1]]
    before = [bar[5] for bar in bars[max(0, i - cfg["swing_left"] - cfg["level_volume_window"]):i - cfg["swing_left"]]]
    if len(before) < 10 or not any(before) or not any(around):
        return True  # not enough volume information: judge by price only
    return sum(around) / len(around) >= cfg["level_volume_factor"] * sum(before) / len(before)


def _es_extreme(es, stamps, kind):
    values = [es[ts][2 if kind == "high" else 3] for ts in stamps if ts in es]
    if len(values) != len(stamps) or not values:
        return None
    return max(values) if kind == "high" else min(values)


def find_setups(nq, es, day, cfg=CONFIG, upto=None):
    """Chronological scan of one London session. Returns (events, notes).

    An event is a complete setup (sweep of an important level, SMT check, BOS)
    whose entry candle (the candle after the BOS candle) is already known.
    Notes explain every sweep, rejection and expiry in German for the report.
    """
    start, end = session_bounds(day, cfg)
    limit = end if upto is None else min(end, upto)
    bars = [bar for bar in nq if start - cfg["preload_minutes"] * 60 <= bar[0] and bar[0] + 60 <= limit]
    es_map = {bar[0]: bar for bar in es}
    tick, left, right = cfg["tick"], cfg["swing_left"], cfg["swing_right"]
    penetration = cfg["min_penetration_ticks"] * tick
    swing_highs, swing_lows, levels, armed = [], [], [], {}
    events, notes = [], []

    def note(ts, text):
        notes.append({"ts": ts, "text": text})

    for j, bar in enumerate(bars):
        ts, _, high, low, close, _ = bar
        # 1. Swing confirmed now (needs `right` later candles, so no look-ahead).
        i = j - right
        if i - left >= 0:
            for kind, field, better, store in (("high", 2, lambda a, b: a > b, swing_highs),
                                               ("low", 3, lambda a, b: a < b, swing_lows)):
                if _is_swing(bars, i, left, right, field, better):
                    store.append({"idx": i, "price": bars[i][field], "ts": bars[i][0]})
                    if _significant(bars, i, kind, cfg):
                        stamps = [b[0] for b in bars[i - left:i + right + 1]]
                        levels.append({"kind": kind, "price": bars[i][field], "ts": bars[i][0], "idx": i,
                                       "es_ref": _es_extreme(es_map, stamps, kind), "pierce": None})
        in_session = ts >= start
        # 2. Sweeps and breakouts of liquidity levels.
        swept = []
        for level in list(levels):
            if level["idx"] >= j:
                continue
            sign = 1 if level["kind"] == "high" else -1
            beyond = (high if sign > 0 else low)
            inside = close < level["price"] if sign > 0 else close > level["price"]
            outside = close > level["price"] if sign > 0 else close < level["price"]
            pierce = level["pierce"]
            if pierce is None:
                if sign * (beyond - level["price"]) < penetration:
                    continue
                if not in_session:
                    levels.remove(level)  # taken before the session: no longer fresh liquidity
                    continue
                pierce = level["pierce"] = {"idx": j, "extreme": beyond, "outside": 0}
            else:
                pierce["extreme"] = max(pierce["extreme"], beyond) if sign > 0 else min(pierce["extreme"], beyond)
            if inside:
                levels.remove(level)
                swept.append(level)
            elif outside:
                pierce["outside"] += 1
                if pierce["outside"] >= cfg["breakout_closes"]:
                    levels.remove(level)
                    note(ts, f"Ausbruch statt Sweep: {_level_text(level)} – {cfg['breakout_closes']} Schlusskurse dahinter.")
            if level in levels and j - pierce["idx"] >= cfg["reclaim_bars"]:
                levels.remove(level)
                note(ts, f"Kein bestätigter Sweep: {_level_text(level)} – Kurs kam nicht innerhalb von "
                         f"{cfg['reclaim_bars']} Kerzen zurück.")
        for kind in ("high", "low"):
            candidates = [level for level in swept if level["kind"] == kind]
            if not candidates:
                continue
            level = max(candidates, key=lambda l: l["price"]) if kind == "high" else min(candidates, key=lambda l: l["price"])
            setup = _arm(bars, j, level, es_map, swing_highs, swing_lows, cfg, note)
            if setup:
                if setup["side"] in armed:
                    note(ts, "Neuer Sweep ersetzt den vorherigen in dieselbe Richtung.")
                armed[setup["side"]] = setup
        # 3. Break of structure for armed setups.
        fired = []
        for side, setup in list(armed.items()):
            if j < setup["sweep_idx"]:
                continue
            sign = 1 if side == "long" else -1
            if j > setup["sweep_idx"] and sign * (setup["extreme"] - (low if sign > 0 else high)) > 0:
                del armed[side]
                note(ts, f"Setup verworfen: Kurs ging über das Sweep-Extrem {setup['extreme']:.2f} hinaus.")
            elif sign * (close - setup["structure"]) > 0:
                del armed[side]
                fired.append(setup | {"bos_idx": j})
            elif j - setup["sweep_idx"] >= cfg["bos_max_bars"]:
                del armed[side]
                note(ts, f"Setup verfallen: kein BOS innerhalb von {cfg['bos_max_bars']} Kerzen nach dem Sweep.")
        if len(fired) > 1:
            note(ts, "Widersprüchliche Signale (Long und Short gleichzeitig): beide ignoriert.")
            fired = []
        for setup in fired:
            event = _event(bars, setup, end, note)
            if event:
                events.append(event)
    return events, notes


def _level_text(level):
    return f"{'Hoch' if level['kind'] == 'high' else 'Tief'} {level['price']:.2f} ({hm(level['ts'])})"


def _arm(bars, j, level, es_map, swing_highs, swing_lows, cfg, note):
    ts = bars[j][0]
    kind = level["kind"]
    side = "short" if kind == "high" else "long"
    pierce = level["pierce"]
    sweep_stamps = [b[0] for b in bars[pierce["idx"]:j + 1]]
    es_extreme = _es_extreme(es_map, sweep_stamps, kind)
    if level["es_ref"] is None or es_extreme is None:
        smt = None
    else:
        smt = es_extreme <= level["es_ref"] if kind == "high" else es_extreme >= level["es_ref"]
    text = (f"Sweep von {_level_text(level)}: Extrem {pierce['extreme']:.2f} "
            f"({abs(pierce['extreme'] - level['price']):.2f} Punkte dahinter), zurück innerhalb um "
            f"{hm(ts)}.")
    if cfg["smt_required"] and smt is not True:
        note(ts, text + (" ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup." if smt is None
                         else " ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup."))
        return None
    swings = swing_lows if side == "short" else swing_highs
    prior = [s for s in swings if s["idx"] < pierce["idx"]]
    if not prior:
        note(ts, text + " Kein bestätigter Swing für den BOS vorhanden, kein Setup.")
        return None
    structure = prior[-1]
    run = 0
    candle_sign = 1 if kind == "high" else -1
    leading = bars[:pierce["idx"] + 1]
    if leading and candle_sign * (leading[-1][4] - leading[-1][1]) <= 0:
        leading = leading[:-1]  # the rejection candle itself does not count as a run into the level
    for b in reversed(leading):
        if candle_sign * (b[4] - b[1]) > 0:
            run += 1
        else:
            break
    note(ts, text + f" SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs "
                    f"{'unter' if side == 'short' else 'über'} {structure['price']:.2f}.")
    return {
        "side": side, "level": level["price"], "level_ts": level["ts"], "sweep_ts": bars[pierce["idx"]][0],
        "sweep_idx": j, "confirm_ts": ts, "extreme": pierce["extreme"],
        "penetration": abs(pierce["extreme"] - level["price"]), "smt": smt, "es_ref": level["es_ref"],
        "es_extreme": es_extreme,
        "structure": structure["price"], "structure_ts": structure["ts"], "run": run,
    }


def _event(bars, setup, end, note):
    j = setup["bos_idx"]
    if j + 1 >= len(bars):
        return None  # entry candle not known yet
    entry_bar = bars[j + 1]
    if entry_bar[0] >= end or entry_bar[0] - bars[j][0] > 300:
        note(bars[j][0], "BOS erkannt, aber keine Einstiegskerze in der Session (Datenlücke oder Sessionende).")
        return None
    return setup | {
        "bos_ts": bars[j][0], "bos_close": bars[j][4], "k": j - setup["sweep_idx"],
        "entry_idx": j + 1, "entry_ts": entry_bar[0], "entry_open": entry_bar[1], "bars": bars,
    }


def simulate(event, cfg=CONFIG, end=None, final=False):
    """Paper-trade one event on its own bars. Conservative inside a candle: stop before target,
    break-even stop only from the next candle on. Returns None if the risk is out of range."""
    bars = event["bars"]
    sign = 1 if event["side"] == "long" else -1
    tick = cfg["tick"]
    slip = cfg["slippage_ticks"] * tick
    entry = event["entry_open"] + sign * slip
    stop = event["extreme"] - sign * cfg["stop_margin_ticks"] * tick
    risk = sign * (entry - stop)
    if not cfg["min_risk_points"] <= risk <= cfg["max_risk_points"]:
        return {"skip": f"Stop-Abstand {risk:.2f} Punkte ausserhalb {cfg['min_risk_points']:g}–"
                        f"{cfg['max_risk_points']:g} Punkte"}
    target = entry + sign * cfg["rr"] * risk
    be_trigger = entry + sign * cfg["be_trigger"] * risk
    be_stop = entry + sign * cfg["be_offset"] * risk
    trade = {"entry": entry, "stop_initial": stop, "target": target, "risk_points": risk,
             "be_trigger": be_trigger, "be_stop": be_stop, "be_active": False, "be_ts": None,
             "status": "offen", "exit": None, "exit_ts": None, "exit_reason": None,
             "mark": event["entry_open"]}
    current = stop
    last = None
    for bar in bars[event["entry_idx"]:]:
        ts, open_, high, low, close, _ = bar
        if end is not None and ts >= end:
            break
        last = bar
        trade["mark"] = close
        adverse, favorable = (low, high) if sign > 0 else (high, low)
        if sign * (adverse - current) <= 0:
            fill = min(current, open_) if sign > 0 else max(current, open_)
            reason = "breakeven" if trade["be_active"] else "stop"
            return trade | {"status": "geschlossen", "exit": fill - sign * slip, "exit_ts": ts + 60, "exit_reason": reason}
        if sign * (favorable - target) >= 0:
            fill = max(target, open_) if sign > 0 else min(target, open_)
            return trade | {"status": "geschlossen", "exit": fill, "exit_ts": ts + 60, "exit_reason": "target"}
        if not trade["be_active"] and sign * (favorable - be_trigger) > 0:
            trade["be_active"], trade["be_ts"] = True, ts + 60
            current = be_stop
    if last is not None and end is not None and (last[0] + 60 >= end or final):
        return trade | {"status": "geschlossen", "exit": last[4] - sign * slip, "exit_ts": end,
                        "exit_reason": "session_end"}
    return trade


def outcomes_for_day(events, day, cfg=CONFIG):
    """Outcome of every setup of a complete past session, each counted on its own."""
    _, end = session_bounds(day, cfg)
    found = []
    for event in events:
        result = simulate(event, cfg, end, final=True)
        if "skip" in result or result["status"] != "geschlossen":
            continue
        found.append({"key": pattern_key(event), "exit": result["exit_reason"], "day": str(day), "bos": hm(event["bos_ts"])})
    return found


def summarize(outcomes, cfg=CONFIG):
    """Statistics per pattern from outcomes (see outcomes_for_day)."""
    stats = {}
    for outcome in outcomes:
        entry = stats.setdefault(outcome["key"], {"n": 0, "target": 0, "breakeven": 0, "stop": 0,
                                                  "session_end": 0, "examples": []})
        entry["n"] += 1
        entry[outcome["exit"]] += 1
        entry["examples"].append({"day": outcome["day"], "bos": outcome["bos"], "exit": outcome["exit"]})
    for entry in stats.values():
        entry["tp_rate"] = entry["target"] / entry["n"]
        entry["eligible"] = entry["n"] >= cfg["min_samples"] and entry["tp_rate"] >= cfg["min_tp_rate"]
    return stats


def learn(nq, es, days, cfg=CONFIG):
    """Statistics per pattern from complete past London sessions."""
    outcomes = []
    for day in days:
        events, _ = find_setups(nq, es, day, cfg)
        outcomes += outcomes_for_day(events, day, cfg)
    return summarize(outcomes, cfg)


def explain(event, trade, key, stat, filtered):
    side = event["side"]
    level = "Hoch" if side == "short" else "Tief"
    hist = (f"Muster «{key}»: in den Vergleichs-Sessions {stat['n']}× aufgetreten, Ziel 1:1 in "
            f"{stat['tp_rate']:.0%} erreicht." if stat else f"Muster «{key}»: ohne Musterfilter gehandelt.")
    if filtered and stat:
        hist += " Erfüllt die Mindestanforderung."
    return (
        f"Liquidity Sweep am wichtigen {level} bei {event['level']:.2f} ({hm(event['level_ts'])}), "
        f"Extrem {event['extreme']:.2f}, Kurs um {hm(event['confirm_ts'])} wieder innerhalb. "
        f"SMT: ES hat sein entsprechendes {level} nicht genommen. "
        f"BOS um {hm(event['bos_ts'])}: Schlusskurs {event['bos_close']:.2f} "
        f"{'unter' if side == 'short' else 'über'} dem letzten Swing {event['structure']:.2f}, "
        f"{event['k']} Kerzen nach dem Sweep. {hist} "
        f"Einstieg sofort in der nächsten Kerze zu {trade['entry']:.2f}, Stop {trade['stop_initial']:.2f} "
        f"(hinter dem Sweep), Ziel {trade['target']:.2f} (1:1), Break-Even ab {trade['be_trigger']:.2f} "
        f"→ Stop auf {trade['be_stop']:.2f}."
    )


def trade_pnl(trade, price, cfg=CONFIG):
    sign = 1 if trade["side"] == "long" else -1
    return (sign * (price - trade["entry"]) * cfg["point_value"] - 2 * cfg["commission_per_side"]) * trade["qty"]


def continue_trade(trade, nq, equity, cfg=CONFIG, end=None, final=False):
    """Carry on a trade of an earlier pass. Closed trades never change; open ones only need NQ candles."""
    if trade["status"] == "geschlossen":
        return trade
    index = next((i for i, bar in enumerate(nq) if bar[0] == trade["entry_ts"]), None)
    if index is None:
        return trade  # entry candle missing in this download: try again in the next pass
    sign = 1 if trade["side"] == "long" else -1
    update = simulate({"bars": nq, "side": trade["side"], "extreme": trade["extreme"], "entry_idx": index,
                       "entry_open": trade["entry"] - sign * cfg["slippage_ticks"] * cfg["tick"]}, cfg, end, final)
    pnl = trade_pnl(trade, update["exit"] if update["status"] == "geschlossen" else update["mark"], cfg)
    return trade | update | {"pnl": pnl, "r": pnl / (equity * cfg["risk_per_trade"])}


def run_session(events, stats, filtered, equity, cfg=CONFIG, end=None, kill=False, final=False, locked=(), avoid=False):
    """Decide on every setup of one session for one variant. Returns (trades, decisions).

    `locked` are the trades of earlier passes: they stay, even if their setup is missing in this download."""
    trades, decisions = list(locked), []
    known = {(t["entry_ts"], t["side"]) for t in locked}
    found = {(event["entry_ts"], event["side"]) for event in events}
    for t in locked:
        if (t["entry_ts"], t["side"]) not in found:
            decisions.append({"ts": t["entry_ts"], "side": t["side"], "pattern": t["pattern"], "taken": True,
                              "reason": "Trade eröffnet"})
    day_pnl = sum(t["pnl"] for t in locked if t["status"] == "geschlossen")
    for event in events:
        key = pattern_key(event)
        if (event["entry_ts"], event["side"]) in known:
            decisions.append({"ts": event["entry_ts"], "side": event["side"], "pattern": key, "taken": True,
                              "reason": "Trade eröffnet"})
            continue
        stat = stats.get(key) if stats else None
        when = event["entry_ts"]

        def skip(reason):
            decisions.append({"ts": when, "side": event["side"], "pattern": key, "taken": False, "reason": reason})

        busy = [t for t in trades if t["status"] == "offen" or (t["exit_ts"] or 0) > when]
        if kill:
            skip("Not-Aus aktiv: keine neuen Einstiege")
            continue
        if busy:
            skip("Es ist bereits eine Position offen")
            continue
        if len(trades) >= cfg["max_trades_per_session"]:
            skip(f"Maximal {cfg['max_trades_per_session']} Trades pro Session erreicht")
            continue
        if day_pnl <= -cfg["max_daily_loss"] * equity:
            skip("Tagesverlustlimit erreicht")
            continue
        if filtered and not (stat and stat["eligible"]):
            seen = f"{stat['n']}×, Ziel in {stat['tp_rate']:.0%}" if stat else "nie"
            skip(f"Muster nicht zuverlässig genug (Vergleichs-Sessions: {seen}; nötig ≥ {cfg['min_samples']}× "
                 f"und ≥ {cfg['min_tp_rate']:.0%})")
            continue
        trade = simulate(event, cfg, end, final)
        if "skip" in trade:
            skip(trade["skip"])
            continue
        reason = avoid_reason(event, trade, cfg) if avoid else None
        if reason:
            skip(reason)
            continue
        per_contract = trade["risk_points"] * cfg["point_value"] + 2 * cfg["commission_per_side"]
        qty = min(cfg["max_contracts"], math.floor(equity * cfg["risk_per_trade"] / per_contract))
        if qty < 1:
            skip("Konto zu klein für 1 Kontrakt bei diesem Stop")
            continue
        sign = 1 if event["side"] == "long" else -1
        price = trade["exit"] if trade["status"] == "geschlossen" else trade["mark"]
        pnl = sign * (price - trade["entry"]) * cfg["point_value"] * qty - 2 * cfg["commission_per_side"] * qty
        record = trade | {
            "side": event["side"], "qty": qty, "entry_ts": event["entry_ts"], "pattern": key,
            "pnl": pnl, "r": pnl / (equity * cfg["risk_per_trade"]),
            "level": event["level"], "extreme": event["extreme"], "penetration": event["penetration"],
            "structure": event["structure"], "k": event["k"], "run": event["run"],
            "sample": stat["n"] if stat else 0, "tp_rate": stat["tp_rate"] if stat else None,
            "reason": explain(event, trade, key, stat, filtered),
        }
        trades.append(record)
        if record["status"] == "geschlossen":
            day_pnl += pnl
        decisions.append({"ts": when, "side": event["side"], "pattern": key, "taken": True, "reason": "Trade eröffnet"})
    return sorted(trades, key=lambda t: t["entry_ts"]), sorted(decisions, key=lambda d: d["ts"])


def strip(event):
    return {k: v for k, v in event.items() if k != "bars"}


def evaluate_day(nq, es, day, history, now, balances, cfg=CONFIG, kill=False, final=False, locked=None):
    """Everything for one session and all variants. `history` maps variant -> stats,
    `locked` variant -> trades of earlier passes."""
    start, end = session_bounds(day, cfg)
    events, notes = find_setups(nq, es, day, cfg, upto=now)
    result = {"day": str(day), "events": len(events), "notes": notes, "variants": {}}
    for name, variant in VARIANTS.items():
        if name in RETIRED:
            continue
        kept = [continue_trade(trade, nq, balances[name], cfg, end, final) for trade in (locked or {}).get(name, [])]
        trades, decisions = run_session(events, history.get(name, {}), variant["filter"], balances[name], cfg, end, kill,
                                        final, kept, variant.get("avoid", False))
        result["variants"][name] = {"trades": trades, "decisions": decisions}
    return result


def last_session_day(now, cfg=CONFIG):
    day = london(now).date()
    while True:
        if day.weekday() < 5 and session_bounds(day, cfg)[1] + 600 <= now:
            return day
        day -= timedelta(days=1)


def is_trading_day(day):
    return isinstance(day, date) and day.weekday() < 5
