"""German Markdown report of the stock bot."""

from datetime import datetime
from zoneinfo import ZoneInfo

from engine import PROFILES, START_BALANCE, TOP_N

CH = ZoneInfo("Europe/Zurich")
REASONS = {
    "stop": "Stop erreicht (andere Seite der ersten 5 Minuten)",
    "close": "Börsenschluss: Position vor 22:00 Uhr (Schweizer Zeit) geschlossen",
}


def when(ts):
    return datetime.fromtimestamp(ts, CH).strftime("%d.%m.%Y %H:%M") if ts else "–"


def money(value):
    return f"{value:,.2f}".replace(",", "’") + " USD"


def pct(value):
    return f"{value:+.2%}".replace(".", ",")


def side(value):
    return "Long (Kauf)" if value == "long" else "Short (Wette auf fallend)"


def render(state):
    lines = [
        "# Aktien-Bot – Aktien im Fokus (H-043)",
        "",
        "Paper Trading mit gratis Kursdaten von Yahoo Finance · 10’000 USD Startkapital je Profil · "
        "US-Börse Mo–Fr 15:30–22:00 Uhr (Schweizer Zeit) · nie über Nacht.",
        "",
        f"Letzter Check: {when(state['last_check'])} (Schweizer Zeit).",
        "",
        "## Kontostand",
        "",
    ]
    bench = state.get("benchmark")
    spy = bench["last"] / bench["start"] - 1 if bench else None
    if bench:
        lines.append(f"Zum Vergleich: S&P 500 (SPY) seit Start ({when(bench['start_time'])}): {pct(spy)}.")
        lines.append("")
    lines += [
        "| Profil | Risiko pro Trade | Kontostand | Rendite | Abgeschlossene Trades | Trefferquote | Offen |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, (risk, exposure) in PROFILES.items():
        account = state["accounts"][name]
        trades = [t for t in state["closed"] if t["account"] == name]
        wins = sum(t["pnl"] > 0 for t in trades)
        rate = f"{wins / len(trades):.0%}" if trades else "–"
        lines.append(
            f"| {name} | {risk:.1%}".replace(".", ",") + f" (max. {exposure:g}× Kapital) | {money(account['balance'])} | "
            f"{pct(account['balance'] / START_BALANCE - 1)} | {len(trades)} | {rate} | {len(account['open'])} |"
        )
    lines += ["", f"## Heutige Auswahl ({state['day'] or '–'}, US-Datum)", ""]
    if state["plan"]:
        lines += [
            f"Die {TOP_N} Aktien mit dem im Vergleich zu normal höchsten Volumen in den ersten 5 Minuten. "
            "Richtung = Richtung der ersten 5-Minuten-Kerze.",
            "",
            "| Rang | Aktie | Volumen × normal | Erste 5 Min. | Richtung | Einstieg bei | Stop | Status |",
            "| ---: | --- | ---: | ---: | --- | ---: | ---: | --- |",
        ]
        for plan in sorted(state["plan"].values(), key=lambda p: p["rank"]):
            lines.append(
                f"| {plan['rank']} | {plan['ticker']} | {plan['rvol']:.1f}× | {pct(plan['first_move'])} | "
                f"{side(plan['side'])} | {plan['trigger']:.2f} | {plan['stop']:.2f} | {plan['status']} |"
            )
    elif state["plan_done"]:
        lines.append("Heute keine Auswahl (Feiertag, keine Daten oder keine Aktie erfüllt die Regeln).")
    else:
        lines.append("Die Auswahl entsteht jeden Börsentag um 15:36 Uhr (Schweizer Zeit).")
    lines += ["", "## Offene Positionen (Profil normal)", ""]
    normal = state["accounts"]["normal"]["open"]
    if normal:
        lines += ["| Aktie | Richtung | Stück | Einstieg | Stop | Kurs |", "| --- | --- | ---: | ---: | ---: | ---: |"]
        for trade in normal.values():
            mark = state["marks"].get(trade["ticker"], trade["entry"])
            lines.append(
                f"| {trade['ticker']} | {side(trade['side'])} | {trade['qty']} | {trade['entry']:.2f} | "
                f"{trade['stop']:.2f} | {mark:.2f} |"
            )
    else:
        lines.append("Keine offene Position.")
    lines += [
        "",
        "## Letzte 15 Trades mit Begründung (Profil normal)",
        "",
        "Die Profile vorsichtig und aggressiv machen dieselben Trades, nur mit kleinerer oder grösserer Stückzahl.",
        "",
    ]
    recent = [t for t in state["closed"] if t["account"] == "normal"][-15:]
    if not recent:
        lines.append("Noch keine abgeschlossenen Trades.")
    for trade in reversed(recent):
        lines += [
            f"### {trade['ticker']} · {side(trade['side'])} · {money(trade['pnl'])}",
            "",
            f"- **Einstieg:** {when(trade['entry_time'])}, {trade['qty']} Stück zu {trade['entry']:.2f} USD",
            f"- **Warum:** {trade['reason']}",
            f"- **Ausstieg:** {when(trade['exit_time'])} zu {trade['exit']:.2f} USD – "
            f"{REASONS.get(trade['exit_reason'], trade['exit_reason'])}",
            "",
        ]
    lines += [
        "## Regeln",
        "",
        "1. Jeden Börsentag um 15:36 Uhr: von rund 100 grossen US-Aktien die 20 mit dem höchsten Volumen der "
        "ersten 5 Minuten im Vergleich zu den letzten 14 Tagen (mindestens normal), Kurs ≥ 5 USD, "
        "≥ 1 Mio. Aktien pro Tag, Tagesschwankung ≥ 0,50 USD.",
        "2. Erste 5-Minuten-Kerze gestiegen: Kauf, sobald der Kurs ihr Hoch übersteigt. Gefallen: Short, sobald der "
        "Kurs ihr Tief unterschreitet.",
        "3. Stop auf der anderen Seite der ersten 5 Minuten. Spätestens um 21:55 Uhr wird alles geschlossen.",
        "4. Grösse: Verlust bis zum Stop höchstens 0,5 % / 1 % / 2 % des Kontos "
        "(vorsichtig / normal / aggressiv), Gesamtposition höchstens 1× / 2× / 4× das Kapital.",
        "5. Kosten: 0,02 % Slippage pro Kauf und Verkauf, keine Kommission (wie bei gängigen US-Brokern).",
        "",
        "Quelle der Idee: Zarattini, Barbon & Aziz (2023), *A Profitable Day Trading Strategy for the U.S. "
        "Equity Market*.",
        "",
    ]
    return "\n".join(lines)
