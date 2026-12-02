"""Daily report for the Daytrading-Lab tournament (Issue #60).

Usage: python3 tournament/report.py <state_dir> <output_dir>
Reads every bot's SQLite DB, marks open positions to the current public
Binance price and writes README.md plus days/YYYY-MM-DD.md (German).
"""

import json
import sqlite3
import sys
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

from bots import STRATEGIES, bots

WALLET = 10_000.0
FEE = 0.001
TICKER = "https://data-api.binance.vision/api/v3/ticker/price?symbol={}"
MIN_DAYS, MIN_TRADES = 60, 100
MAX_DD_NORMAL = 0.15


def price(pair: str) -> float | None:
    try:
        with urllib.request.urlopen(TICKER.format(pair.replace("/", "")), timeout=20) as response:
            return float(json.load(response)["price"])
    except Exception:
        return None


def trades(db: Path) -> list[dict]:
    if not db.exists():
        return []
    with sqlite3.connect(db) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT pair, is_open, open_rate, close_rate, amount, stake_amount, open_date, close_date, "
            "close_profit_abs, exit_reason, enter_tag FROM trades ORDER BY open_date").fetchall()
    return [dict(r) for r in rows]


def stats(rows: list[dict], prices: dict) -> dict:
    closed = [r for r in rows if not r["is_open"]]
    opened = [r for r in rows if r["is_open"]]
    realized = sum(r["close_profit_abs"] or 0.0 for r in closed)
    unrealized, missing = 0.0, []
    for r in opened:
        p = prices.get(r["pair"])
        if p is None:
            missing.append(r["pair"])
            continue
        unrealized += r["amount"] * p * (1 - FEE) - r["amount"] * r["open_rate"] * (1 + FEE)
    wins = sum(r["close_profit_abs"] for r in closed if (r["close_profit_abs"] or 0) > 0)
    losses = -sum(r["close_profit_abs"] for r in closed if (r["close_profit_abs"] or 0) < 0)
    equity, peak, max_dd = WALLET, WALLET, 0.0
    for r in sorted(closed, key=lambda x: x["close_date"]):
        equity += r["close_profit_abs"] or 0.0
        peak = max(peak, equity)
        max_dd = max(max_dd, (peak - equity) / peak)
    total = WALLET + realized + unrealized
    fees = sum(FEE * r["amount"] * (r["open_rate"] + (r["close_rate"] or r["open_rate"])) for r in rows)
    return {
        "equity": total, "return": total / WALLET - 1, "trades": len(closed), "open": len(opened),
        "winRate": (sum(1 for r in closed if (r["close_profit_abs"] or 0) > 0) / len(closed)) if closed else None,
        "profitFactor": (wins / losses) if losses > 0 else (None if wins == 0 else float("inf")),
        "maxDrawdown": max_dd, "fees": fees, "missingPrices": missing,
        "last": sorted(closed, key=lambda x: x["close_date"])[-5:],
    }


def coverage(state: Path, group: str, since: datetime, now: datetime) -> float | None:
    path = state / f"coverage-{group}.jsonl"
    if not path.exists():
        return None
    covered = 0.0
    for line in path.read_text().splitlines():
        item = json.loads(line)
        start = max(datetime.fromisoformat(item["start"]), since)
        covered += max(0.0, (datetime.fromisoformat(item["end"]) - start).total_seconds())
    span = (now - since).total_seconds()
    return min(1.0, covered / span) if span > 0 else None


def fmt_pct(x):
    return "–" if x is None else f"{x * 100:+.2f} %"


def fmt_pf(x):
    return "–" if x is None else ("∞" if x == float("inf") else f"{x:.2f}")


def main() -> None:
    state, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    now = datetime.now(UTC)
    bench_file = state / "benchmark.json"
    if bench_file.exists():
        bench = json.loads(bench_file.read_text())
    else:
        bench = {"start": now.isoformat(), "btcStart": None}
    if bench.get("btcStart") is None:
        bench["btcStart"] = price("BTC/USDT")
        bench["btcStartTime"] = now.isoformat()
    bench_file.write_text(json.dumps(bench))
    since = datetime.fromisoformat(bench["start"])
    days = (now - since).total_seconds() / 86400

    all_bots = bots()
    rows = {b["name"]: trades(state / f"{b['name']}.sqlite") for b in all_bots}
    pairs = {r["pair"] for rs in rows.values() for r in rs if r["is_open"]}
    prices = {p: price(p) for p in pairs}
    results = {b["name"]: stats(rows[b["name"]], prices) for b in all_bots}

    eliminated_file = state / "eliminated.json"
    eliminated = set(json.loads(eliminated_file.read_text())) if eliminated_file.exists() else set()
    reasons = {}
    for strategy in STRATEGIES:
        normal = results[f"{strategy}-normal"]
        if normal["maxDrawdown"] >= MAX_DD_NORMAL:
            reasons[strategy] = f"Drawdown Profil normal {normal['maxDrawdown'] * 100:.1f} % ≥ 15 %"
        elif (days >= MIN_DAYS or normal["trades"] >= MIN_TRADES) and normal["profitFactor"] is not None \
                and normal["profitFactor"] < 1.0:
            reasons[strategy] = f"Profit-Faktor {normal['profitFactor']:.2f} < 1,0 nach Mindestdauer"
        if strategy in reasons:
            eliminated |= {b["name"] for b in all_bots if b["strategy"] == strategy}
    eliminated_file.write_text(json.dumps(sorted(eliminated)))

    btc_now = price("BTC/USDT")
    btc_ret = (btc_now / bench["btcStart"] - 1) if btc_now and bench.get("btcStart") else None
    ranking = sorted(all_bots, key=lambda b: results[b["name"]]["equity"], reverse=True)

    lines = [
        "# Daytrading-Lab – Bot-Turnier (Dry-Run)", "",
        f"Stand: {now:%Y-%m-%d %H:%M} UTC · Turnier seit {since:%Y-%m-%d} ({days:.1f} Tage) · Start je Bot 10'000 USDT",
        "",
        "> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. "
        "Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.",
        "",
        "## Rangliste", "",
        "| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |",
        "|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for i, b in enumerate(ranking, 1):
        s = results[b["name"]]
        status = []
        if b["shadow"]:
            status.append(f"👻 Backtest: {b['status']}")
        if b["paused_reason"]:
            status.append("⏸️ pausiert")
        if b["name"] in eliminated:
            status.append("❌ ausgeschieden")
        lines.append(
            f"| {i} | {b['strategy']} {b['title']} ({b['variant']}, {b['sizing']}) | {b['profile']} | "
            f"{s['equity']:,.2f} | {fmt_pct(s['return'])} | {s['trades']} | {s['open']} | "
            f"{fmt_pct(s['winRate']).replace('+', '')} | {fmt_pf(s['profitFactor'])} | "
            f"{s['maxDrawdown'] * 100:.2f} % | {s['fees']:.2f} | {' · '.join(status) or '✅'} |")
    lines += ["", "## Vergleich", "",
              f"- BTC kaufen und halten seit Turnierstart: {fmt_pct(btc_ret)}"
              f" (≙ {WALLET * (1 + btc_ret):,.2f} USDT)" if btc_ret is not None else "- BTC kaufen und halten: Preis nicht verfügbar",
              "- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).",
              "", "## Laufzeit-Abdeckung", "",
              "GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. "
              "In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.", ""]
    for strategy, meta in STRATEGIES.items():
        cov = coverage(state, meta["group"], since, now)
        lines.append(f"- {strategy}: {'–' if cov is None else f'{cov * 100:.1f} %'}")
    paused = [b for b in all_bots if b["paused_reason"]]
    if paused:
        lines += ["", "## Pausiert", "", f"- {paused[0]['strategy']}: {paused[0]['paused_reason']}"]
    if reasons:
        lines += ["", "## Ausgeschieden", ""] + [f"- {k}: {v}" for k, v in reasons.items()]
    lines += ["", "## Letzte Trades", ""]
    for b in ranking:
        last = results[b["name"]]["last"]
        if not last:
            continue
        lines.append(f"**{b['name']}**")
        for t in last:
            lines.append(f"- {t['close_date'][:16]} {t['pair']} {t['enter_tag'] or ''} → {t['exit_reason']}: "
                         f"{t['close_profit_abs']:+.2f} USDT")
        lines.append("")
    missing = sorted({p for s in results.values() for p in s["missingPrices"]})
    if missing:
        lines += ["", f"Hinweis: Für {', '.join(missing)} war kein aktueller Preis abrufbar; offene Positionen dort ohne Bewertung."]
    text = "\n".join(lines) + "\n"
    (out / "README.md").write_text(text)
    (out / "days").mkdir(exist_ok=True)
    (out / "days" / f"{now:%Y-%m-%d}.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
