"""Second lab for the "claude" variant (H-047): where do the losses come from, and does any change help?

Every change below was fixed before the run. Selection is automatic (greedy, by
the t-value of the daily result) on 2021-2023 only; 2024-2026 is the check.
Fixed account size, so all years count equally. 1 R = planned risk per trade.
"""

from collections import defaultdict
import math
import random
import sys

import claude
import engine
from backtest import load_csv
from claude import FEE, LAST_ENTRY, LOOKBACK, POINT, SLIP

SPLIT = "2024"
BASE = {"mult": 1.0, "step": 30, "exit_step": 30, "first": 30, "last": LAST_ENTRY, "max_trades": 99, "stop": 1.0,
        "vwap_entry": False, "es": False, "after_loss": True, "exit": "both", "trend": 0, "body": 0.0, "be": 0.0,
        "min_beyond": 0.0, "max_unit": 0.0}
CHANGES = {
    "hoechstens 1 Trade pro Tag": {"max_trades": 1},
    "hoechstens 2 Trades pro Tag": {"max_trades": 2},
    "kein neuer Trade nach Verlust": {"after_loss": False},
    "Einstieg erst ab 10:30": {"first": 60},
    "Einstieg erst ab 11:00": {"first": 90},
    "letzter Einstieg 14:00": {"last": 270},
    "letzter Einstieg 15:00": {"last": 330},
    "Schwelle 10 % weiter": {"mult": 1.1},
    "Schwelle 25 % weiter": {"mult": 1.25},
    "VWAP muss Richtung bestaetigen": {"vwap_entry": True},
    "S&P 500 muss auch ausbrechen": {"es": True},
    "Ausstieg alle 15 Min. pruefen": {"exit_step": 15},
    "Ausstieg alle 5 Min. pruefen": {"exit_step": 5},
    "Ausstieg nur am VWAP": {"exit": "vwap"},
    "Ausstieg nur an der Schwelle": {"exit": "band"},
    "nur Not-Stop und Boersenschluss": {"exit": "none"},
    "Not-Stop halb so weit": {"stop": 0.5},
    "Not-Stop 0,75": {"stop": 0.75},
    "Break-Even nach 0,5 R": {"be": 0.5},
    "Break-Even nach 1 R": {"be": 1.0},
    "nur mit 10-Tage-Trend": {"trend": 10},
    "nur mit 50-Tage-Trend": {"trend": 50},
    "nicht bei sehr unruhigem Markt": {"max_unit": 1.5},
}


def simulate(start, bars, history, es_bars, es_history, closes, opt):
    recent = history[-LOOKBACK:]
    unit = sum(h["move"] for h in recent) / LOOKBACK
    if opt["max_unit"] and len(history) >= 60:
        usual_unit = sum(h["move"] for h in history[-60:]) / 60
        if unit > opt["max_unit"] * usual_unit:
            return []
    opening, previous = bars[0][1], recent[-1]["close"]
    trend = 0
    if opt["trend"]:
        if len(closes) < opt["trend"]:
            return []
        trend = 1 if previous > sum(closes[-opt["trend"]:]) / opt["trend"] else -1
    es_map = {b[0]: b[4] for b in es_bars} if es_bars else {}
    es_recent = es_history[-LOOKBACK:]
    trades, pos, value, volume = [], None, 0.0, 0.0

    def close(price, ts, reason):
        sign = pos["sign"]
        points = sign * (price - sign * SLIP - pos["entry"])
        trades.append(pos | {"reason": reason, "minutes": (ts - pos["ts"]) / 60, "r": (points * POINT - 2 * FEE) / (unit * POINT + 2 * FEE)})

    for i, bar in enumerate(bars):
        ts, open_, high, low, price, traded = bar
        if pos:
            sign = pos["sign"]
            if sign * ((low if sign > 0 else high) - pos["stop"]) <= 0:
                close(min(open_, pos["stop"]) if sign > 0 else max(open_, pos["stop"]), ts + 60, "stop")
                pos = None
            else:
                best = sign * ((high if sign > 0 else low) - pos["entry"]) / unit
                pos["mfe"] = max(pos["mfe"], best)
                if opt["be"] and pos["mfe"] >= opt["be"]:
                    pos["stop"] = max(pos["stop"], pos["entry"]) if sign > 0 else min(pos["stop"], pos["entry"])
        weight = max(traded, 1e-9)
        value += (high + low + price) / 3 * weight
        volume += weight
        if i == len(bars) - 1:
            if pos:
                close(price, ts + 60, "schluss")
            break
        minute = (ts - start) // 60
        decide, check = (minute + 1) % opt["step"] == 0, (minute + 1) % opt["exit_step"] == 0
        if not decide and not (check and pos):
            continue
        mark = (minute + 1) // 30 * 30 - 1 if minute >= 29 else 29
        usual = sum(h["by_minute"].get(mark, 0.0) for h in recent) / LOOKBACK * opt["mult"]
        upper, lower, vwap = max(opening, previous) * (1 + usual), min(opening, previous) * (1 - usual), value / volume
        following = bars[i + 1]
        want = 1 if price > upper else -1 if price < lower else 0
        if not decide or minute + 1 > opt["last"] or minute + 1 < opt["first"]:
            want = 0
        if pos:
            sign = pos["sign"]
            band, line = (price < upper if sign > 0 else price > lower), (price < vwap if sign > 0 else price > vwap)
            back = {"both": band or line, "vwap": line, "band": band, "none": False}[opt["exit"]]
            if back or (want and want != sign):
                close(following[1], following[0], "zurueck")
                pos = None
        if pos or not want or len(trades) >= opt["max_trades"]:
            continue
        if opt["vwap_entry"] and want * (price - vwap) <= 0 or trend and want != trend:
            continue
        if not opt["after_loss"] and any(t["r"] < 0 for t in trades):
            continue
        if len(es_recent) == LOOKBACK and ts in es_map:
            es_usual = sum(h["by_minute"].get(mark, 0.0) for h in es_recent) / LOOKBACK
            es_open, es_prev, es_price = es_bars[0][1], es_recent[-1]["close"], es_map[ts]
            es_out = es_price > max(es_open, es_prev) * (1 + es_usual) if want > 0 else es_price < min(es_open, es_prev) * (1 - es_usual)
        else:
            es_out = None
        if opt["es"] and es_out is not True:
            continue
        entry = following[1] + want * SLIP
        ma = sum(closes[-50:]) / 50 if len(closes) >= 50 else previous
        pos = {"sign": want, "entry": entry, "ts": following[0], "stop": entry - want * opt["stop"] * unit, "mfe": 0.0,
               "hour": f"{(minute + 1 + 570) // 60:02d}:{(minute + 1 + 570) % 60:02d}", "nr": len(trades) + 1, "es_out": es_out,
               "vwap_ok": want * (price - vwap) > 0, "with_trend": want * (previous - ma) > 0,
               "gap": want * (opening / previous - 1) > 0.002, "against_gap": want * (opening / previous - 1) < -0.002,
               "beyond": want * (price - (upper if want > 0 else lower)) / unit, "weekday": engine.local(ts, claude.CFG).strftime("%a"),
               "after_loss": any(t["r"] < 0 for t in trades)}
    return trades


def prepare(data):
    nq = claude.session_days(data["nq"])
    es = {str(day): (start, bars) for day, start, bars in claude.session_days(data["es"])}
    prepared, history, es_history, closes = [], [], [], []
    for day, start, bars in nq:
        es_bars = es.get(str(day), (None, None))[1]
        if len(history) >= LOOKBACK:
            prepared.append((str(day), start, bars, history[-60:], es_bars, es_history[-LOOKBACK:], closes[-60:]))
        history.append(claude.profile(start, bars))
        if es_bars:
            es_history.append(claude.profile(start, es_bars))
        closes.append(bars[-1][4])
    return prepared


def play(prepared, change):
    opt = BASE | change
    out = []
    for day, *rest in prepared:
        out += [t | {"day": day} for t in simulate(*rest, opt)]
    return out


def score(trades, days):
    daily = defaultdict(float)
    for t in trades:
        daily[t["day"]] += t["r"]
    values = [daily.get(d, 0.0) for d in days]
    mean = sum(values) / len(values)
    sd = math.sqrt(sum((v - mean) ** 2 for v in values) / (len(values) - 1)) or 1
    equity = peak = dd = 0.0
    for v in values:
        equity += v
        peak = max(peak, equity)
        dd = max(dd, peak - equity)
    loss = -sum(t["r"] for t in trades if t["r"] < 0)
    return {"n": len(trades), "sum": equity, "t": mean / sd * math.sqrt(len(values)), "dd": dd,
            "pf": sum(t["r"] for t in trades if t["r"] > 0) / loss if loss else 0, "values": values}


def text(s):
    return f"n={s['n']:4d} Summe={s['sum']:+6.1f}R PF={s['pf']:.2f} t={s['t']:+.2f} Rueckgang={s['dd']:4.1f}R"


def anatomy(trades):
    groups = {"Einstiegszeit": lambda t: t["hour"], "Richtung": lambda t: "Long" if t["sign"] > 0 else "Short",
              "Wievielter Trade": lambda t: min(t["nr"], 4), "Nach Verlust am selben Tag": lambda t: t["after_loss"],
              "S&P bricht mit aus": lambda t: str(t["es_out"]), "VWAP bestaetigt": lambda t: t["vwap_ok"],
              "Mit 50-Tage-Trend": lambda t: t["with_trend"], "Mit Eroeffnungsluecke": lambda t: "mit" if t["gap"] else "gegen" if t["against_gap"] else "keine",
              "Ausstieg": lambda t: t["reason"], "Weit ueber Schwelle": lambda t: "0-0.1" if t["beyond"] < .1 else "0.1-0.3" if t["beyond"] < .3 else ">0.3",
              "Wochentag": lambda t: t["weekday"],
              "Groesster Zwischengewinn": lambda t: "<0.25R" if t["mfe"] < .25 else "0.25-0.5R" if t["mfe"] < .5 else "0.5-1R" if t["mfe"] < 1 else ">1R",
              "Haltedauer": lambda t: "<=30" if t["minutes"] <= 30 else "31-90" if t["minutes"] <= 90 else "91-180" if t["minutes"] <= 180 else ">180"}
    for title, key in groups.items():
        print(f"-- {title}")
        for value in sorted({key(t) for t in trades}, key=str):
            cells = []
            for part in (lambda d: d < SPLIT, lambda d: d >= SPLIT):
                rs = [t["r"] for t in trades if key(t) == value and part(t["day"])]
                cells.append(f"n={len(rs):4d} Summe={sum(rs):+6.1f}R Schnitt={sum(rs) / len(rs) if rs else 0:+.3f}")
            print(f"   {str(value):10s} | 21-23 {cells[0]} | 24-26 {cells[1]}")


def main():
    prepared = prepare(load_csv(sys.argv[1]))
    dev, test = [d[0] for d in prepared if d[0] < SPLIT], [d[0] for d in prepared if d[0] >= SPLIT]

    def both(change):
        trades = play(prepared, change)
        return score([t for t in trades if t["day"] < SPLIT], dev), score([t for t in trades if t["day"] >= SPLIT], test), trades

    base_dev, base_test, trades = both({})
    claude.STOP_SHARE = 1.0  # the lab starts from the first version of the variant
    live = sum(len(claude.trade_session(s, b, h, 1e6)) for _, s, b, h, *_ in prepared)
    print(f"Kontrolle: Labor {len(trades)} Trades, Live-Code {live} Trades")
    print("== Woher kommen Gewinn und Verlust")
    anatomy(trades)
    print("== Einzelne Aenderungen (Auswahl 21-23 | Pruefung 24-26)")
    print(f"{'unveraendert':34s} | {text(base_dev)} | {text(base_test)}")
    for name, change in CHANGES.items():
        a, b, _ = both(change)
        print(f"{name:34s} | {text(a)} | {text(b)}")
    print("== Automatische Auswahl nur mit 21-23")
    chosen, change, best = [], {}, base_dev["t"]
    while len(chosen) < 3:
        options = []
        for name, extra in CHANGES.items():
            if name in chosen or set(extra) & set(change):
                continue
            options.append((both(change | extra)[0]["t"], name))
        t, name = max(options)
        if t < best + 0.2:
            break
        best, change = t, change | CHANGES[name]
        chosen.append(name)
        a, b, _ = both(change)
        print(f"+ {name:32s} | {text(a)} | {text(b)}")
    a, b, new = both(change)
    diff = [x - y for x, y in zip(b["values"], base_test["values"])]
    rng = random.Random(0)
    worse = sum(sum(rng.choices(diff, k=len(diff))) <= 0 for _ in range(2000)) / 2000
    print(f"Gewaehlt: {chosen}; Unterschied 24-26: {sum(diff):+.1f}R, Wahrscheinlichkeit dass nicht besser: {worse:.0%}")
    for label, items in (("alt", trades), ("neu", new)):
        years = defaultdict(float)
        for t in items:
            years[t["day"][:4]] += t["r"]
        print(label, " ".join(f"{y}:{v:+.1f}R" for y, v in sorted(years.items())))


if __name__ == "__main__":
    main()
