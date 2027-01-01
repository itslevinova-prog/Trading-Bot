"""German Markdown report of the London-session NQ bot."""

from datetime import datetime
from zoneinfo import ZoneInfo

import claude
from engine import CONFIG, RETIRED, SIDE_NAME, START_BALANCE, VARIANTS

CH = ZoneInfo("Europe/Zurich")
EXIT = {
    "target": "Ziel 1:1 erreicht",
    "stop": "Stop-Loss hinter dem Sweep erreicht",
    "breakeven": "Break-Even-Stop im Plus erreicht (+5 % des Risikos)",
    "session_end": "Ende der London-Session: Position geschlossen",
}
VARIANT_TEXT = {
    "vorwoche": "Muster aus Di–Fr der Vorwoche (wie in der Vorlage)",
    "3wochen": "Muster aus Di–Fr der letzten 3 Wochen",
    "ohne-filter": "jedes Setup, ohne Musterfilter (Vergleich)",
    "strenger": "wie ohne-filter, aber nicht 09–10 Uhr, nicht am Freitag, Stop-Abstand mindestens 20 Punkte (H-056)",
}


def when(ts, fmt="%d.%m.%Y %H:%M"):
    return datetime.fromtimestamp(ts, CH).strftime(fmt) if ts else "–"


def money(value):
    return f"{value:,.2f}".replace(",", "’") + " USD"


def pct(value):
    return f"{value:+.2%}".replace(".", ",")


# Display names chosen by the repo owner; the keys in state.json stay unchanged.
CLAUDE_NAME = {
    "claude": "Claude Regel Bot",
    "claude-trend": "Claude Regel Bot Trend",
    "claude-nacht": "Claude Regel Bot Nacht",
}
CLAUDE_TEXT = {
    "claude": "US-Momentum, eigener Einstieg (H-047)",
    "claude-trend": "wie Claude Regel Bot, aber nur in Richtung des 50-Tage-Trends",
    "claude-nacht": "wie Claude Regel Bot, zusätzlich über Nacht Long, solange NQ über dem 200-Tage-Schnitt schliesst",
}
CLAUDE_EXIT = {
    "momentum_weg": "Kurs zurück in der normalen Schwankung oder hinter dem VWAP",
    "stop": "Not-Stop erreicht",
    "session_end": "US-Börsenschluss",
    "night_end": "Nacht-Position zur US-Eröffnung geschlossen",
}


def claude_section(name, book):
    lines = ["", f"## {CLAUDE_NAME[name]} (US-Session, H-047)", "",
             "Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute "
             f"nachgespielt. Ausgewertete Sessions: {book['sessions']}, letzte: {book['last_day'] or 'noch keine'}.", ""]
    for trade in reversed(book["closed"][-10:]):
        lines += [
            f"### {trade['day']} · {CLAUDE_NAME[name]} · {SIDE_NAME[trade['side']]} · {money(trade['pnl'])} ({trade['r']:+.2f} R)", "",
            f"- **Einstieg:** {when(trade['entry_ts'])}, {trade['qty']} MNQ zu {trade['entry']:.2f}",
            f"- **Warum:** {trade['reason']}",
            f"- **Ausstieg:** {when(trade['exit_ts'])} zu {trade['exit']:.2f} – {CLAUDE_EXIT[trade['exit_reason']]}", ""]
    return lines


def render(state):
    lines = [
        "# London-Session NQ (H-044)",
        "",
        "Paper Trading mit gratis 1-Minuten-Kursen von Yahoo Finance (NQ und ES, Positionen in MNQ) · "
        f"{money(START_BALANCE)} Startkapital je Variante · London-Session 08:00–12:00 Uhr Londoner Zeit "
        "(09:00–13:00 Uhr Schweizer Zeit) · nie über Mittag hinaus.",
        "",
        f"Letzter Check: {when(state['last_check'])} (Schweizer Zeit).",
        "",
        "## Kontostand",
        "",
        "| Variante | Regel | Kontostand | Rendite | Trades | Ziel erreicht | Break-Even | Stop |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name in [n for n in VARIANTS if n not in RETIRED]:
        trades = [t for t in state["closed"] if t["variant"] == name]
        count = {reason: sum(t["exit_reason"] == reason for t in trades) for reason in ("target", "breakeven", "stop")}
        balance = state["balances"][name]
        lines.append(f"| {name} | {VARIANT_TEXT[name]} | {money(balance)} | {pct(balance / START_BALANCE - 1)} | "
                     f"{len(trades)} | {count['target']} | {count['breakeven']} | {count['stop']} |")
    books = {name: state[name] for name in CLAUDE_TEXT if name in state and name not in claude.RETIRED}
    for name, book in books.items():
        trades = book["closed"]
        lines.append(f"| **{CLAUDE_NAME[name]}** (seit {book['since']}) | {CLAUDE_TEXT[name]} | {money(book['balance'])} | "
                     f"{pct(book['balance'] / START_BALANCE - 1)} | {len(trades)} | – | – | "
                     f"{sum(t['exit_reason'] == 'stop' for t in trades)} |")
    lines += ["", "Stillgelegt seit 22.12.2026 (keine neuen Trades):", ""]
    for name, reason in RETIRED.items():
        count = sum(t["variant"] == name for t in state["closed"])
        lines.append(f"- {name}: {reason} · {money(state['balances'][name])}, {count} Trades")
    for name, reason in claude.RETIRED.items():
        if name in state:
            lines.append(f"- {CLAUDE_NAME[name]}: {reason} · {money(state[name]['balance'])}, {len(state[name]['closed'])} Trades")
    for name, book in books.items():
        lines += claude_section(name, book)
    today = state.get("today")
    lines += ["", f"## Heutige Session ({today['day'] if today else '–'})", ""]
    if not today or not today.get("result"):
        lines.append("Noch keine Daten. Der Bot startet jeden Werktag kurz vor 09:00 Uhr (Schweizer Zeit).")
    else:
        result = today["result"]
        status = "abgeschlossen" if today["final"] else f"läuft, Stand {when(result.get('checked'), '%H:%M')}"
        lines += [f"Status: {status}. Vollständige Setups (Sweep + SMT + BOS): {result['events']}.", ""]
        for name, block in result["variants"].items():
            for decision in block["decisions"]:
                mark = "✅ gehandelt" if decision["taken"] else f"⏭️ {decision['reason']}"
                lines.append(f"- {when(decision['ts'], '%H:%M')} · {name} · {SIDE_NAME[decision['side']]} · "
                             f"{decision['pattern']} · {mark}")
            for trade in block["trades"]:
                if trade["status"] == "offen":
                    lines.append(f"- Offen ({name}): {SIDE_NAME[trade['side']]} {trade['qty']} MNQ zu {trade['entry']:.2f}, "
                                 f"Kurs {trade['mark']:.2f}, Stop {trade['be_stop'] if trade['be_active'] else trade['stop_initial']:.2f}, "
                                 f"Ziel {trade['target']:.2f}")
        if result["notes"]:
            lines += ["", "<details><summary>Beobachtungen des Bots (Sweeps, verworfene Setups)</summary>", ""]
            lines += [f"- {when(note['ts'], '%H:%M')}: {note['text']}" for note in result["notes"]]
            lines += ["", "</details>"]
        learned = [name for name in ("vorwoche", "3wochen") if name not in RETIRED]
        lines += ["", "### Gelernte Muster", "",
                  f"Vergleichs-Sessions: {', '.join(today['history_days'])}. Ein Muster wird nur gehandelt, wenn es "
                  f"mindestens {CONFIG['min_samples']}× vorkam und in mindestens {CONFIG['min_tp_rate']:.0%} der Fälle "
                  "das Ziel 1:1 erreichte.", ""] if learned else [""]
        for name in learned:
            stats = today["stats"].get(name, {})
            lines += [f"**{name}:** " + (f"{sum(e['n'] for e in stats.values())} Setups in {len(stats)} Mustern"
                                          if stats else "keine vollständigen Setups gefunden"), ""]
            if stats:
                lines += ["| Muster | Anzahl | Ziel | Break-Even | Stop | Trefferquote | Handelbar |",
                          "| --- | ---: | ---: | ---: | ---: | ---: | --- |"]
                for key, entry in sorted(stats.items(), key=lambda item: -item[1]["n"]):
                    lines.append(f"| {key} | {entry['n']} | {entry['target']} | {entry['breakeven']} | {entry['stop']} | "
                                 f"{entry['tp_rate']:.0%} | {'ja' if entry['eligible'] else 'nein'} |")
                lines.append("")
    lines += ["", "## Letzte 15 Trades mit Begründung", ""]
    recent = state["closed"][-15:]
    if not recent:
        lines.append("Noch keine abgeschlossenen Trades.")
    for trade in reversed(recent):
        lines += [
            f"### {trade['day']} · {trade['variant']} · {SIDE_NAME[trade['side']]} · {money(trade['pnl'])} ({trade['r']:+.2f} R)",
            "",
            f"- **Einstieg:** {when(trade['entry_ts'])}, {trade['qty']} MNQ zu {trade['entry']:.2f}",
            f"- **Warum:** {trade['reason']}",
            "- **Break-Even:** " + (f"aktiviert {when(trade['be_ts'], '%H:%M')}, Stop auf {trade['be_stop']:.2f}"
                                     if trade["be_active"] else "nicht erreicht"),
            f"- **Ausstieg:** {when(trade['exit_ts'])} zu {trade['exit']:.2f} – {EXIT.get(trade['exit_reason'], trade['exit_reason'])}",
            *([f"- **Korrektur:** {trade['correction']}"] if trade.get("correction") else []),
            "",
        ]
    c = CONFIG
    lines += [
        "## Regeln",
        "",
        "1. Nur London-Session, nur 1-Minuten-Kerzen. Ein Swing-Hoch/-Tief braucht 2 Kerzen links und rechts.",
        f"2. Wichtiges Level: Swing, der zugleich Extrem der letzten {c['level_lookback']} Kerzen ist und mindestens "
        "durchschnittliches Volumen hat (Annahme).",
        f"3. Sweep: Docht mindestens {c['min_penetration_ticks']} Tick hinter das Level, Schlusskurs innerhalb von "
        f"{c['reclaim_bars']} Kerzen wieder davor. {c['breakout_closes']} Schlusskurse dahinter = Ausbruch.",
        "4. SMT: Nur wenn ES sein entsprechendes Hoch/Tief im selben Moment nicht genommen hat.",
        f"5. BOS: Eine 1-Minuten-Kerze schliesst hinter dem letzten Swing (innerhalb von {c['bos_max_bars']} Kerzen). "
        "Einstieg sofort mit der nächsten Kerze.",
        f"6. Stop {c['stop_margin_ticks']} Ticks hinter dem Sweep-Extrem, Ziel 1:1. Stop-Abstand "
        f"{c['min_risk_points']:g}–{c['max_risk_points']:g} Punkte, sonst kein Trade.",
        "7. Läuft der Kurs mehr als 50 % Richtung Ziel, wandert der Stop auf Einstieg + 5 % des Stop-Abstands.",
        f"8. Risiko {c['risk_per_trade']:.0%} pro Trade, max. {c['max_trades_per_session']} Trades und 1 Position "
        f"gleichzeitig, Tagesverlust max. {c['max_daily_loss']:.0%}. Datei `ldn-nq/STOP` = Not-Aus für neue Einstiege.",
        f"9. Kosten: {c['slippage_ticks']} Tick Slippage je Markt-Ausführung, {c['commission_per_side']:.2f} USD "
        "Kommission je Kontrakt und Ausführung.",
        "",
    ]
    return "\n".join(lines)
