"""Exit lab: replay every past copy-bot entry with different exit rules (paper research only).

For each entry recorded in the copy-bot state, the lab loads five-minute candles from the
entry onward and the copied traders' own fills, so it knows when each trader really closed.
It then applies several exit rules to the same entries and compares the results after fees.
Free public data only (Hyperliquid info API, Binance spot klines), no keys.

Usage: python exit_lab.py <state.json> <out dir> [--nur-mehrheit]
"""

from collections import defaultdict
import math
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import time
from urllib.parse import urlencode

from engine import fee_rate
from market import BINANCE, HL_PREFIX, HYPERLIQUID_INFO, MarketDataError, read_json

FIVE_MINUTES = 300
HORIZON = 7 * 86_400          # follow each entry for at most a week
HL_PAUSE = 0.35               # stay well below the public rate limit


def http(url, payload=None, tries=3):
    for attempt in range(tries):
        try:
            return read_json(url, payload)
        except MarketDataError:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def candles(symbol, start, end):
    """Five-minute candles [(open_time_s, open, high, low, close)] from start to end."""
    rows = []
    if symbol.startswith(HL_PREFIX):
        data = http(HYPERLIQUID_INFO, {"type": "candleSnapshot", "req": {
            "coin": symbol[len(HL_PREFIX):], "interval": "5m", "startTime": start * 1000, "endTime": end * 1000}})
        time.sleep(HL_PAUSE)
        for row in data if isinstance(data, list) else []:
            rows.append((row["t"] // 1000, float(row["o"]), float(row["h"]), float(row["l"]), float(row["c"])))
    else:
        cursor = start * 1000
        while cursor < end * 1000:
            params = urlencode({"symbol": symbol, "interval": "5m", "startTime": cursor,
                                "endTime": end * 1000, "limit": 1000})
            data = http(f"{BINANCE}/klines?{params}")
            if not data:
                break
            rows += [(row[0] // 1000, float(row[1]), float(row[2]), float(row[3]), float(row[4])) for row in data]
            cursor = data[-1][0] + FIVE_MINUTES * 1000
            if len(data) < 1000:
                break
    return sorted({row[0]: row for row in rows if row[0] + FIVE_MINUTES > start}.values())


def fills(wallet, start, end):
    """All fills of one wallet between start and end (paginated)."""
    found, cursor = [], start * 1000
    while cursor < end * 1000:
        data = http(HYPERLIQUID_INFO, {"type": "userFillsByTime", "user": wallet,
                                       "startTime": cursor, "endTime": end * 1000})
        time.sleep(HL_PAUSE)
        if not isinstance(data, list) or not data:
            break
        found += data
        last = max(row["time"] for row in data)
        if len(data) < 2000 or last <= cursor:
            break
        cursor = last + 1
    return found


def trader_exit(wallet_fills, coin, side, after):
    """First time after `after` at which the wallet no longer holds `coin` in direction `side`."""
    sign = 1 if side == "long" else -1
    for row in sorted(wallet_fills, key=lambda r: r["time"]):
        if row.get("coin") != coin or row["time"] // 1000 < after:
            continue
        start = float(row["startPosition"])
        size = float(row["sz"]) * (1 if row["side"] == "B" else -1)
        if sign * (start + size) <= 0:
            return row["time"] // 1000
    return None


def entries(state):
    """Unique entries per entry rule (a/c copy single traders, b/d need a majority)."""
    found = {}
    trades = state["closed"] + [t for account in state["accounts"].values() for t in account["open"].values()]
    for trade in trades:
        rule = "mehrheit" if trade["account"][0] in "bdef" else "einzeln"
        key = (rule, trade["coin"], trade["side"], trade["entered_at"])
        found.setdefault(key, {"rule": rule, "coin": trade["coin"], "side": trade["side"],
                               "symbol": trade["symbol"], "at": trade["entered_at"], "entry": trade["entry"],
                               "atr": trade["atr"], "wallets": list(trade["wallets"])})
    return sorted(found.values(), key=lambda e: e["at"])


def simulate(entry, path, exits, rule, now):
    """Net return on the entry's notional for one exit rule; None if no price data."""
    if not path:
        return None
    sign = 1 if entry["side"] == "long" else -1
    price, atr = entry["entry"], entry["atr"]
    stop = price - sign * rule["stop"] * atr if rule.get("stop") else None
    target = price + sign * rule["target"] * atr if rule.get("target") else None
    trail = rule.get("trail")
    best = price
    limit = entry["at"] + rule["hold"] if rule.get("hold") else None
    trader_at = None
    if rule.get("trader"):
        times = [exits.get(w) for w in entry["wallets"]]
        if rule["trader"] == "erster":
            known = [t for t in times if t is not None]
            trader_at = min(known) if known else None
        elif rule["trader"] == "alle":  # everyone has to be out
            trader_at = None if any(t is None for t in times) else max(times)
        else:  # share: leave once at least this share of the copied traders is out
            needed = max(1, math.ceil(rule["trader"] * len(times) - 1e-9))
            known = sorted(t for t in times if t is not None)
            trader_at = known[needed - 1] if len(known) >= needed else None
    exit_price, reason, open_at_end = None, None, False
    for start, open_, high, low, close in path:
        if limit and start >= limit:
            exit_price, reason = open_, "zeit"
            break
        if trader_at is not None and start + FIVE_MINUTES > trader_at:
            exit_price, reason = close, "trader"
            break
        adverse, favorable = (low, high) if sign > 0 else (high, low)
        if stop is not None and sign * (adverse - stop) <= 0:
            exit_price, reason = (min(stop, open_) if sign > 0 else max(stop, open_)), "stop"
            break
        if target is not None and sign * (favorable - target) >= 0:
            exit_price, reason = (max(target, open_) if sign > 0 else min(target, open_)), "ziel"
            break
        if trail:
            best = max(best, high) if sign > 0 else min(best, low)
            stop = best - sign * trail * atr if stop is None else (
                max(stop, best - trail * atr) if sign > 0 else min(stop, best + trail * atr))
    if exit_price is None:
        exit_price, reason, open_at_end = path[-1][4], "offen", True
    rate = fee_rate(entry["symbol"])
    return {"net": sign * (exit_price - price) / price - 2 * rate, "reason": reason, "open": open_at_end}


RULES = {
    "Wie die Trader (alle draussen), kein Stop": {"trader": "alle"},
    "Wie die Trader (erster draussen), kein Stop": {"trader": "erster"},
    "Trader + Stop 3× ATR (wie a/b)": {"trader": "alle", "stop": 3},
    "Trader + Stop 6× ATR (wie c/d)": {"trader": "alle", "stop": 6},
    "Trader + Stop 12× ATR": {"trader": "alle", "stop": 12},
    "Trader + Stop 20× ATR (nur Notfall)": {"trader": "alle", "stop": 20},
    "Trader + Ziel 6× ATR": {"trader": "alle", "target": 6},
    "Trader + Ziel 12× ATR": {"trader": "alle", "target": 12},
    "Trader + nachziehender Stop 6× ATR": {"trader": "alle", "trail": 6},
    "Trader + nachziehender Stop 12× ATR": {"trader": "alle", "trail": 12},
    "Trader + max. 1 Tag": {"trader": "alle", "hold": 86_400},
    "Trader + max. 3 Tage": {"trader": "alle", "hold": 3 * 86_400},
    "Trader + Stop 6× ATR + max. 3 Tage (heute bei c/d)": {"trader": "alle", "stop": 6, "hold": 3 * 86_400},
    "Hälfte der Trader draussen, kein Stop": {"trader": 0.5},
    "Hälfte draussen + Stop 6× ATR": {"trader": 0.5, "stop": 6},
    "Hälfte draussen + Stop 6× ATR + max. 3 Tage": {"trader": 0.5, "stop": 6, "hold": 3 * 86_400},
    "Hälfte draussen + Stop 6× ATR + max. 5 Tage": {"trader": 0.5, "stop": 6, "hold": 5 * 86_400},
    "Hälfte draussen + max. 3 Tage": {"trader": 0.5, "hold": 3 * 86_400},
    "Hälfte draussen + max. 5 Tage": {"trader": 0.5, "hold": 5 * 86_400},
    "Hälfte draussen + Stop 10× ATR + max. 5 Tage": {"trader": 0.5, "stop": 10, "hold": 5 * 86_400},
    "Erster draussen + Stop 6× ATR + max. 3 Tage": {"trader": "erster", "stop": 6, "hold": 3 * 86_400},
    "Trader + Stop 4× ATR + max. 3 Tage": {"trader": "alle", "stop": 4, "hold": 3 * 86_400},
    "Trader + Stop 8× ATR + max. 3 Tage": {"trader": "alle", "stop": 8, "hold": 3 * 86_400},
    "Trader + Stop 10× ATR + max. 3 Tage": {"trader": "alle", "stop": 10, "hold": 3 * 86_400},
    "Trader + Stop 6× ATR + max. 2 Tage": {"trader": "alle", "stop": 6, "hold": 2 * 86_400},
    "Trader + Stop 6× ATR + max. 5 Tage": {"trader": "alle", "stop": 6, "hold": 5 * 86_400},
    "Trader + Stop 6× ATR + max. 7 Tage": {"trader": "alle", "stop": 6, "hold": 7 * 86_400},
    "Trader + Stop 6× ATR + Ziel 12× ATR + max. 3 Tage": {"trader": "alle", "stop": 6, "target": 12, "hold": 3 * 86_400},
    "Nur Zeit: 4 Stunden halten": {"hold": 4 * 3600},
    "Nur Zeit: 1 Tag halten": {"hold": 86_400},
    "Nur Zeit: 3 Tage halten": {"hold": 3 * 86_400},
}


def summary(results):
    if not results:
        return None
    nets = [r["net"] for r in results]
    wins = sum(n > 0 for n in nets)
    gains, losses = sum(n for n in nets if n > 0), -sum(n for n in nets if n <= 0)
    return {"n": len(nets), "sum": sum(nets), "avg": sum(nets) / len(nets), "win": wins / len(nets),
            "worst": min(nets), "pf": gains / losses if losses else None, "open": sum(r["open"] for r in results)}


def pct(value, digits=1):
    return f"{value * 100:+.{digits}f} %".replace(".", ",")


def table(results):
    """Machine-readable summary per entry rule and exit rule (input for choosing variant f)."""
    data = {}
    for rule_name in ("einzeln", "mehrheit"):
        data[rule_name] = {}
        for name in RULES:
            items = results[rule_name][name]
            s = summary(items)
            if not s:
                continue
            half = len(items) // 2
            first, second = summary(items[:half]), summary(items[half:])
            data[rule_name][name] = {**s, "account": s["sum"] * 0.05,
                                     "half1": first["sum"] * 0.05 if first else None,
                                     "half2": second["sum"] * 0.05 if second else None}
    return data


def render(results, counts, now):
    lines = [
        "# Ausstiegs-Labor Copy-Bot", "",
        f"Stand {datetime.fromtimestamp(now, timezone.utc):%d.%m.%Y %H:%M} UTC. Alle bisherigen Einstiege des Copy-Bots "
        "wurden mit verschiedenen Ausstiegsregeln nachgerechnet (5-Minuten-Kerzen, Ausstiege der Trader aus ihren "
        "echten Ausführungen, Gebühren wie im Bot). Innerhalb einer Kerze zählt der Stop vor dem Ziel. Noch offene "
        "Positionen sind zum letzten Kurs bewertet.", "",
        "**Kontorendite** = Summe aller Trades bei 5 % Einsatz pro Trade (ohne Zinseszins). "
        "**Hälfte 1/2** = ältere und neuere Hälfte der Einstiege: Eine gute Regel sollte in beiden Hälften vorne sein.", "",
    ]
    for rule_name in ("einzeln", "mehrheit"):
        title = ("Einstieg wie a/c (ein Trader eröffnet neu)" if rule_name == "einzeln"
                 else "Einstieg wie b/d (mindestens 3 Trader halten dieselbe Position)")
        lines += [f"## {title}: {counts[rule_name]} Einstiege", "",
                  "| Regel | Trades | Kontorendite (5 % Einsatz) | Ø pro Trade | Gewinner | Profit-Faktor | "
                  "Schlechtester Trade | Hälfte 1 | Hälfte 2 | noch offen |",
                  "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
        rows = []
        for name in RULES:
            items = results[rule_name][name]
            s = summary(items)
            if not s:
                continue
            half = len(items) // 2
            first, second = summary(items[:half]), summary(items[half:])
            rows.append((s["sum"], name, s, first, second))
        for _, name, s, first, second in sorted(rows, key=lambda row: -row[0]):
            pf = "–" if s["pf"] is None else f"{s['pf']:.2f}".replace(".", ",")
            lines.append(
                f"| {name} | {s['n']} | {pct(s['sum'] * 0.05, 2)} | {pct(s['avg'], 2)} | {s['win']:.0%} | {pf} | "
                f"{pct(s['worst'])} | {pct(first['sum'] * 0.05, 2) if first else '–'} | "
                f"{pct(second['sum'] * 0.05, 2) if second else '–'} | {s['open']} |")
        lines.append("")
    return "\n".join(lines)


def main():
    state = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    now = int(time.time())
    todo = entries(state)
    if "--nur-mehrheit" in sys.argv[3:]:  # faster: only majority entries (d, e, f)
        todo = [e for e in todo if e["rule"] == "mehrheit"]
    if not todo:
        sys.exit("Keine Einstiege im State.")
    wallet_fills = {}
    start = min(e["at"] for e in todo) - 3600
    for wallet in sorted({w for e in todo for w in e["wallets"]}):
        try:
            wallet_fills[wallet] = fills(wallet, start, now)
        except MarketDataError as error:
            print(f"fills {wallet}: {error}")
            wallet_fills[wallet] = None
    results = {"einzeln": defaultdict(list), "mehrheit": defaultdict(list)}
    counts = defaultdict(int)
    skipped = 0
    for entry in todo:
        if any(wallet_fills.get(w) is None for w in entry["wallets"]):
            skipped += 1
            continue
        try:
            path = candles(entry["symbol"], entry["at"], min(now, entry["at"] + HORIZON))
        except (MarketDataError, KeyError, ValueError, TypeError) as error:
            print(f"candles {entry['symbol']}: {error}")
            skipped += 1
            continue
        exits = {w: trader_exit(wallet_fills[w], entry["coin"], entry["side"], entry["at"]) for w in entry["wallets"]}
        counts[entry["rule"]] += 1
        for name, rule in RULES.items():
            result = simulate(entry, path, exits, rule, now)
            if result:
                results[entry["rule"]][name].append(result)
    out.mkdir(parents=True, exist_ok=True)
    report = render(results, counts, now) + f"\nÜbersprungen (Daten fehlten): {skipped} Einstiege.\n"
    (out / "EXIT_LAB.md").write_text(report, encoding="utf-8")
    data = {"at": now, "entries": dict(counts), "skipped": skipped, "rules": table(results)}
    (out / "exit_lab.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
