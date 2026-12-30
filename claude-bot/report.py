"""German status report of the daily Claude bot."""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import book

ZURICH = ZoneInfo("Europe/Zurich")
TITLE = {"frei": "Claude Frei", "regeln": "Claude 18 Regeln"}
NAME = {"BTC": "Bitcoin", "ETH": "Ethereum", "SOL": "Solana", "QQQ": "Nasdaq 100 (QQQ)", "GLD": "Gold (GLD)"}


def money(value):
    return f"{value:,.2f}".replace(",", "’") + " USD"


def percent(value):
    return f"{value * 100:+.2f}%".replace(".", ",")


def moment(ts):
    return datetime.fromtimestamp(ts, timezone.utc).astimezone(ZURICH).strftime("%d.%m.%Y %H:%M")


def render(agents):
    parts = ["# Claude-Agenten (H-053)", "", "Claude entscheidet einmal pro Tag selbst. Nur Paper-Trading. **Claude Frei** hat keine Vorgaben, **Claude 18 Regeln** geht vor jedem Entscheid die 18 Trendregeln durch.", ""]
    for name, state in agents.items():
        parts.append(section(TITLE[name], state))
    return "\n".join(parts + ["Regeln und Grenzen: `claude-bot/README.md`. Kein Gewinnversprechen.", ""])


def section(title, state):
    account = state["account"]
    total = book.equity(account)
    lines = [f"## {title}", "",
             f"{money(book.START)} Startkapital, Start {moment(state['since'])}. Letzter Check: {moment(state['last_check'])} (Schweizer Zeit).", "",
             f"**Kontostand: {money(total)} ({percent(total / book.START - 1)})** · Entscheide: {len(state['log'])} · Trades: {len(account['trades'])} · Kosten: {money(account['costs'])}", "",
             "| Markt | Position | Anteil am Konto | Markt seit Start |", "| --- | --- | ---: | ---: |"]
    for asset, name in NAME.items():
        units, price = account["units"].get(asset, 0.0), account["mark"].get(asset)
        stance = "Wette auf steigend" if units > 0 else "Wette auf fallend" if units < 0 else "–"
        lines.append(f"| {name} | {stance} | {percent(units * price / total) if units else '–'} | {percent(price / state['start'][asset] - 1) if price else '–'} |")
    lines += ["", "### Letzte 15 Entscheide", ""]
    if not state["log"]:
        lines.append("Noch kein Entscheid.")
    for entry in reversed(state["log"][-15:]):
        if entry["problem"]:
            lines.append(f"- **{entry['day']}**: ungültig, nichts gehandelt ({entry['problem']}).")
        else:
            chosen = ", ".join(f"{NAME[a]} {w:+.0%}" for a, w in entry["weights"].items() if w) or "alles in Cash"
            lines.append(f"- **{entry['day']}**: {chosen}. {entry['reason']}")
    lines += ["", "### Letzte 20 Trades", ""]
    lines += [f"- {moment(t['ts'])} · {NAME[t['asset']]} für {money(abs(t['usd']))} {'gekauft' if t['usd'] > 0 else 'verkauft'} zu {money(t['price'])} (Entscheid {t['decision']})" for t in reversed(account["trades"][-20:])] or ["Noch keine Trades."]
    return "\n".join(lines + [""])
