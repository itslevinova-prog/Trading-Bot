"""Walk-forward backtest of H-044 with the live engine (paper only, no network except data download).

Each London session is decided with pattern statistics from the weeks *before* it,
exactly like the live bot, so every trade is out of sample. Sources:
  --source yahoo        last ~29 days of NQ=F/ES=F one-minute futures data
  --source csv --data D nq.csv.gz / es.csv.gz from fetch_history.cjs (Dukascopy index data)
"""

import argparse
from bisect import bisect_left
from collections import defaultdict
import csv
from datetime import date, datetime, timezone
import gzip
import json
from pathlib import Path
import time

import engine
from features import features
from engine import CONFIG, START_BALANCE, US_SESSION, VARIANTS, history_days, local, session_bounds

SIDE = {"long": "Long", "short": "Short"}
EXIT = {"target": "Ziel 1:1", "breakeven": "Break-Even", "stop": "Stop", "session_end": "Sessionende"}
WEEKDAYS = ["Mo", "Di", "Mi", "Do", "Fr"]
EXTRA = {"ohne-SMT": "wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt)"}
VARIANT_TEXT = {
    "vorwoche": "Muster aus Di–Fr der Vorwoche (wie Vorlage)",
    "3wochen": "Muster aus Di–Fr der letzten 3 Wochen",
    "ohne-filter": "jedes Setup (Sweep + SMT + BOS)",
    "strenger": "wie ohne-filter, ohne erste Stunde, ohne Freitag, Stop-Abstand ab 20 Punkten (H-056)",
} | EXTRA


def load_csv(directory):
    data = {}
    for key in ("nq", "es"):
        with gzip.open(Path(directory) / f"{key}.csv.gz", "rt") as handle:
            data[key] = [(int(row[0]), *map(float, row[1:6])) for row in csv.reader(handle) if row]
        data[key].sort()
    return data


def load_yahoo(now):
    import market
    frame = market.yf.download(list(market.SYMBOLS.values()), interval="1m", period="8d", group_by="ticker",
                               auto_adjust=False, prepost=True, progress=False, threads=False)
    return {key: market._bars(frame[symbol]) for key, symbol in market.SYMBOLS.items()}


class Series:
    """Fast per-session slices of a long bar list."""

    def __init__(self, bars):
        self.bars = bars
        self.stamps = [bar[0] for bar in bars]

    def window(self, start, end):
        return self.bars[bisect_left(self.stamps, start):bisect_left(self.stamps, end)]


def costs(trade, cfg):
    fills = 1 + (trade["exit_reason"] != "target")
    return trade["qty"] * (2 * cfg["commission_per_side"] + fills * cfg["slippage_ticks"] * cfg["tick"] * cfg["point_value"])


def rescale(bars, factor):
    return [(bar[0], *(price * factor for price in bar[1:5]), bar[5]) for bar in bars]


def backtest(data, first=None, last=None, cfg=CONFIG, export=None, level=None):
    """`level`: rescale every session to this index level, so costs and point limits match today's."""
    nq, es = Series(data["nq"]), Series(data["es"])
    days = sorted({local(ts, cfg).date() for ts in nq.stamps if local(ts, cfg).weekday() < 5})
    if first:
        days = [d for d in days if d >= first]
    if last:
        days = [d for d in days if d <= last]
    no_smt = dict(cfg, smt_required=False)
    outcomes, sessions = {}, []
    balances = {name: START_BALANCE for name in list(VARIANTS) + list(EXTRA)}
    trades = defaultdict(list)
    funnel = defaultdict(int)
    for day in days:
        start, end = session_bounds(day, cfg)
        lo = start - cfg["preload_minutes"] * 60
        day_nq, day_es = nq.window(lo, end), es.window(lo, end)
        if sum(bar[0] >= start for bar in day_nq) < 0.8 * (end - start) / 60:
            continue  # holiday or incomplete data
        sessions.append(day)
        if level:
            factor = level / day_nq[0][1]
            day_nq, day_es = rescale(day_nq, factor), rescale(day_es, factor)
        events, notes = engine.find_setups(day_nq, day_es, day, cfg)
        for note in notes:
            for text, label in (("SMT-Divergenz mit ES bestätigt", "sweep_smt"), ("keine SMT-Divergenz", "no_smt"),
                                ("Ausbruch statt Sweep", "breakout"), ("Setup verworfen", "invalidated"),
                                ("Setup verfallen", "no_bos")):
                if text in note["text"]:
                    funnel[label] += 1
        funnel["setups"] += len(events)
        for name, variant in VARIANTS.items():
            history = [o for d in history_days(day, variant["weeks"]) for o in outcomes.get(d, [])]
            stats = engine.summarize(history, cfg) if variant["filter"] else {}
            made, _ = engine.run_session(events, stats, variant["filter"], balances[name], cfg, end, final=True,
                                         avoid=variant.get("avoid", False))
            for trade in made:
                balances[name] += trade["pnl"]
                trades[name].append(trade | {"day": str(day), "balance": balances[name]})
        loose, _ = engine.find_setups(day_nq, day_es, day, no_smt)
        if export is not None:
            for event in loose:
                single, _ = engine.run_session([event], {}, False, START_BALANCE, no_smt, end, final=True)
                if single:
                    row = {"day": str(day)} | features(event, start, cfg["session_name"] == "US")
                    export.append(row | {"exit": single[0]["exit_reason"], "r": single[0]["r"],
                                         "target": int(single[0]["exit_reason"] == "target")})
        made, _ = engine.run_session(loose, {}, False, balances["ohne-SMT"], no_smt, end, final=True)
        for trade in made:
            balances["ohne-SMT"] += trade["pnl"]
            trades["ohne-SMT"].append(trade | {"day": str(day), "balance": balances["ohne-SMT"]})
        outcomes[day] = engine.outcomes_for_day(events, day, cfg)
    return sessions, trades, balances, dict(funnel)


def metrics(trades, cfg=CONFIG):
    n = len(trades)
    if not n:
        return {"trades": 0}
    pnl = [t["pnl"] for t in trades]
    wins = [p for p in pnl if p > 0]
    losses = [p for p in pnl if p <= 0]
    equity, peak, dd = START_BALANCE, START_BALANCE, 0.0
    for p in pnl:
        equity += p
        peak = max(peak, equity)
        dd = max(dd, (peak - equity) / peak)
    cost = sum(costs(t, cfg) for t in trades)
    gross = sum(pnl) + cost
    return {
        "trades": n, "wins": len(wins), "losses": len(losses), "win_rate": len(wins) / n,
        "target_rate": sum(t["exit_reason"] == "target" for t in trades) / n,
        "breakeven": sum(t["be_active"] for t in trades),
        "exits": {reason: sum(t["exit_reason"] == reason for t in trades) for reason in EXIT},
        "profit_factor": (sum(wins) / -sum(losses)) if losses and sum(losses) < 0 else None,
        "avg_r": sum(t["r"] for t in trades) / n,
        "net": sum(pnl), "costs": cost, "gross": gross,
        "edge_vs_costs": (gross / cost) if cost else None,
        "max_drawdown": dd,
        "avg_minutes": sum((t["exit_ts"] - t["entry_ts"]) / 60 for t in trades) / n,
    }


def fmt_pf(value):
    return "–" if value is None else f"{value:.2f}".replace(".", ",")


def money(value):
    return f"{value:,.0f}".replace(",", "’") + " USD"


def pct(value):
    return f"{value:.1%}".replace(".", ",")


def table_by(trades, label, key):
    groups = defaultdict(list)
    for trade in trades:
        groups[key(trade)].append(trade)
    lines = [f"| {label} | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for name in sorted(groups):
        m = metrics(groups[name])
        lines.append(f"| {name} | {m['trades']} | {pct(m['win_rate'])} | {pct(m['target_rate'])} | "
                     f"{fmt_pf(m['profit_factor'])} | {m['avg_r']:+.2f} | {money(m['net'])} |")
    return lines


def render(source, sessions, trades, balances, funnel, seconds, cfg=CONFIG):
    first, last = (sessions[0], sessions[-1]) if sessions else ("–", "–")
    lines = [
        f"# Backtest {cfg['session_name']}-Session NQ (H-044)",
        "",
        f"Quelle: {source}. Zeitraum {first} bis {last}, {len(sessions)} {cfg['session_name']}-Sessions "
        f"({cfg['session_start']:%H:%M}–{cfg['session_end']:%H:%M} Ortszeit). "
        f"Je Variante {money(START_BALANCE)} Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot "
        "(1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). "
        "Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).",
        "",
        f"Erstellt {datetime.now(timezone.utc):%d.%m.%Y %H:%M} UTC in {seconds:.0f} s.",
        "",
        "## Übersicht",
        "",
        "| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | "
        "Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, text in VARIANT_TEXT.items():
        m = metrics(trades.get(name, []))
        if not m["trades"]:
            lines.append(f"| {name} | {text} | 0 | – | – | – | – | – | – | – | {money(balances[name])} | – | – | – |")
            continue
        edge = "–" if m["edge_vs_costs"] is None else f"{m['edge_vs_costs']:.1f}×".replace(".", ",")
        lines.append(
            f"| {name} | {text} | {m['trades']} | {pct(m['win_rate'])} | {m['exits']['target']} | "
            f"{m['exits']['breakeven']} | {m['exits']['stop']} | {fmt_pf(m['profit_factor'])} | {m['avg_r']:+.2f} | "
            f"{money(m['net'])} | {money(balances[name])} | {pct(m['max_drawdown'])} | {edge} | {m['avg_minutes']:.0f} Min. |")
    lines += [
        "",
        "Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). "
        "Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.",
        "",
        "## Trichter (alle Sessions)",
        "",
        f"- Sweeps mit SMT-Divergenz: {funnel.get('sweep_smt', 0)}",
        f"- Sweeps ohne SMT-Divergenz (verworfen): {funnel.get('no_smt', 0)}",
        f"- Ausbrüche statt Sweeps: {funnel.get('breakout', 0)}",
        f"- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): {funnel.get('invalidated', 0)}",
        f"- Kein BOS innert 15 Kerzen: {funnel.get('no_bos', 0)}",
        f"- Vollständige Setups (Sweep + SMT + BOS): {funnel.get('setups', 0)}",
        "",
    ]
    main = trades.get("ohne-filter", [])
    for title, label, key in (
        ("Nach Jahr", "Jahr", lambda t: t["day"][:4]),
        ("Nach Wochentag", "Tag", lambda t: f"{date.fromisoformat(t['day']).weekday()} {WEEKDAYS[date.fromisoformat(t['day']).weekday()]}"),
        ("Nach Uhrzeit (Ortszeit der Session, Einstieg)", "Stunde", lambda t: f"{local(t['entry_ts'], cfg).hour:02d}:00"),
        ("Nach Richtung", "Richtung", lambda t: SIDE[t["side"]]),
        ("Nach Muster", "Muster", lambda t: t["pattern"]),
    ):
        if main:
            lines += [f"## {title} (Variante ohne-filter)", ""] + table_by(main, label, key) + [""]
    filtered = trades.get("3wochen", [])
    if filtered:
        lines += ["## Nach Muster (Variante 3wochen)", ""] + table_by(filtered, "Muster", lambda t: t["pattern"]) + [""]
    lines += ["## Letzte 20 Trades (ohne-filter)", "",
              "| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |",
              "| --- | --- | --- | ---: | ---: | --- | ---: |"]
    for trade in main[-20:][::-1]:
        lines.append(f"| {trade['day']} | {engine.hm(trade['entry_ts'])} | {SIDE[trade['side']]} | {trade['qty']} | "
                     f"{trade['risk_points']:.1f} Pkt. | {EXIT[trade['exit_reason']]} | {money(trade['pnl'])} |")
    lines += [
        "",
        "## Hinweise",
        "",
        "- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, "
        "liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.",
        "- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.",
        "- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", choices=("yahoo", "csv"), required=True)
    parser.add_argument("--data", type=Path)
    parser.add_argument("--from", dest="first", type=date.fromisoformat)
    parser.add_argument("--to", dest="last", type=date.fromisoformat)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--session", choices=("london", "us"), default="london")
    parser.add_argument("--export", type=Path, help="CSV with features and outcome of every setup (for ml.py)")
    parser.add_argument("--level", type=float, help="Rescale every session to this index level")
    parser.add_argument("--trades", type=Path, help="JSON with every simulated trade of the variants")
    args = parser.parse_args()
    started = time.time()
    if args.source == "yahoo":
        data, source = load_yahoo(int(started)), "Yahoo Finance NQ=F / ES=F (Futures, 1 Minute, letzte ~29 Tage)"
    else:
        data, source = load_csv(args.data), "Dukascopy USATECH.IDX / USA500.IDX (Indizes, 1 Minute, gratis)"
    cfg = CONFIG | US_SESSION if args.session == "us" else CONFIG
    rows = [] if args.export else None
    sessions, trades, balances, funnel = backtest(data, args.first, args.last, cfg, rows, args.level)
    if args.trades:
        keys = ("day", "side", "entry_ts", "exit_ts", "exit_reason", "risk_points", "qty", "pnl", "r", "pattern")
        args.trades.parent.mkdir(parents=True, exist_ok=True)
        args.trades.write_text(json.dumps({name: [[t[k] for k in keys] for t in items] for name, items in trades.items()
                                           if name in ("ohne-filter", "strenger")}), encoding="utf-8")
    if args.export:
        args.export.parent.mkdir(parents=True, exist_ok=True)
        with args.export.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else ["day"])
            writer.writeheader()
            writer.writerows(rows)
    args.out.mkdir(parents=True, exist_ok=True)
    report = render(source, sessions, trades, balances, funnel, time.time() - started, cfg)
    (args.out / "BACKTEST.md").write_text(report, encoding="utf-8")
    summary = {name: metrics(items) for name, items in trades.items()}
    (args.out / "backtest.json").write_text(json.dumps({"source": source, "sessions": len(sessions), "funnel": funnel,
                                                         "balances": balances, "metrics": summary}, indent=1),
                                            encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
