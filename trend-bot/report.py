"""German status report of the trend bot."""

from datetime import datetime, timezone
from zoneinfo import ZoneInfo

import book

ZURICH = ZoneInfo("Europe/Zurich")
NAME = {"BTC": "Bitcoin", "QQQ": "Nasdaq 100 (QQQ)"}


def money(value):
    return f"{value:,.2f}".replace(",", "’") + " USD"


def percent(value):
    return f"{value * 100:+.2f}%".replace(".", ",")


def moment(ts):
    return datetime.fromtimestamp(ts, timezone.utc).astimezone(ZURICH).strftime("%d.%m.%Y %H:%M")


def stance(units):
    return "Wette auf steigend" if units > 0 else "Wette auf fallend" if units < 0 else "keine Position"


def render(state):
    account = state["account"]
    total = book.equity(account)
    lines = ["# Claude Trend Bot (H-052)", "",
             f"Nur Paper-Trading mit gratis Kursen, {money(book.START)} Startkapital, Start {moment(state['since'])}. Letzter Check: {moment(state['last_check'])} (Schweizer Zeit).", ""]
    if state["problems"]:
        lines += [f"> Ohne neue Kurse in diesem Lauf: {', '.join(state['problems'])}. Der nächste Lauf holt alles nach.", ""]
    lines += [f"**Kontostand: {money(total)} ({percent(total / book.START - 1)})** · Trades: {len(account['trades'])} · Kosten bisher: {money(account['costs'])}", "",
              "| Teil | Position | Wert | Gewinn seit Start | Regeln nach oben / unten | Markt seit Start |", "| --- | --- | ---: | ---: | ---: | ---: |"]
    for asset, name in NAME.items():
        votes, start, price = state["votes"].get(asset), state["start"].get(asset), account["mark"][asset]
        lines.append(f"| {name} | {stance(account['units'][asset])} | {money(abs(book.value(account, asset)))} | {money(account['result'][asset])} | "
                     f"{'–' if not votes else str(votes['up']) + ' / ' + str(votes['down'])} | {percent(price / start - 1) if start and price else '–'} |")
    lines += ["", "## Letzte 20 Trades mit Begründung", ""]
    if not account["trades"]:
        lines.append("Noch keine Trades. Bitcoin wird alle 8 Stunden geprüft, der Nasdaq nach jedem Börsentag.")
    for t in reversed(account["trades"][-20:]):
        side = "gekauft" if t["usd"] > 0 else "verkauft"
        lines.append(f"- {moment(t['ts'])} · **{NAME[t['asset']]}** für {money(abs(t['usd']))} {side} zu {money(t['price'])}; Zielgrösse der Hälfte {t['from']:+.0%} → {t['to']:+.0%} ({stance(t['to'])}). {t['why']}")
    lines += ["", "## Gut zu wissen", "",
              "- Je einiger die Regeln, desto grösser die Position; bei starker Schwankung kleiner.",
              "- Im Backtest war der grösste Rückgang rund 17 %, und etwa jedes fünfte bis sechste Jahr endete im Minus. Kein Gewinnversprechen.",
              "- Regeln, Backtest und Grenzen: `trend-bot/README.md`.", ""]
    return "\n".join(lines)
