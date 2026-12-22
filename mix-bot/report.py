"""German Markdown report of the mix bot (H-048)."""

from datetime import datetime
from zoneinfo import ZoneInfo

import book

CH = ZoneInfo("Europe/Zurich")
NAME = {"treffer": "Claude Treffer Bot", "geld": "Claude Geld Bot", "nasdaq": "Claude Nasdaq Bot", "krypto": "Claude Krypto Bot", "tag": "Claude Daytrading Bot"}
BLOCK = {"dips": "US-Rücksetzer", "night": "US-Nacht", "claude": "Claude Regel (Nasdaq)", "coins": "Krypto-Rücksetzer", "panic": "Panik-Käufe (Krypto)", "funding": "Funding-Ernte (Krypto)"}
GOAL = {"treffer": "möglichst viele Gewinn-Trades", "geld": "möglichst viel Gewinn", "nasdaq": "nur Nasdaq 100, standhaft", "krypto": "nur Krypto, standhaft", "tag": "schnelle Trades, Nasdaq und Krypto"}


def when(ts):
    return datetime.fromtimestamp(ts, CH).strftime("%d.%m.%Y %H:%M") if ts else "–"


def money(value):
    return f"{value:,.2f}".replace(",", "’") + " USD"


def pct(value):
    return f"{value:+.2%}".replace(".", ",")


def hits(trades):
    return f"{sum(t['pnl'] > 0 for t in trades) / len(trades):.0%}" if trades else "–"


def open_lines(account):
    lines = []
    for symbol, p in (account["dips"] | account["coins"]).items():
        lines.append(f"- **{symbol}** Long (Rücksetzer) seit {when(p['ts'])}: {money(p['cost'])}, offen {money(p['units'] * p['mark'] - p['cost'] + p['pnl'])}. {p['reason']}")
    for symbol, p in account["night"].items():
        lines.append(f"- **{symbol}** Long über Nacht seit {when(p['ts'])}: {money(p['size'])}. {p['reason']}")
    for key, p in account["panic"].items():
        lines.append(f"- **{key.split('|')[0]}** Long (Panik-Kauf) seit {when(p['ts'])}: {money(p['size'])} zu {p['entry']:.6g}, offen {money(p['size'] * (p['mark'] / p['entry'] - 1))}. {p['reason']}")
    for coin, p in account["funding"].items():
        gain = p["units"] * ((p["spot_mark"] - p["spot"]) - (p["perp_mark"] - p["perp"])) + p["received"] - p["fee"]
        lines.append(f"- **{coin}** Spot Long / Perpetual Short seit {when(p['ts'])}: {money(p['units'] * p['spot'])}, Funding bisher {money(p['received'])}, offen {money(gain)}. {p['reason']}")
    return lines or ["Keine offenen Positionen."]


def trade_line(t):
    extra = f" Ausstieg: {t['exit_reason']}." if t.get("exit_reason") else ""
    side = " Short" if t.get("side") == "short" else " Long" if t["block"] != "funding" else ""
    return f"- {when(t['entry_ts'])} → {when(t['exit_ts'])} · {BLOCK[t['block']]} · **{t['symbol']}**{side} · **{money(t['pnl'])}** ({pct(t['pct'])}). {t['reason']}{extra}"


def render(state):
    lines = ["# Claude-Bots: Treffer, Geld, Nasdaq, Krypto und Daytrading (H-048 bis H-050)", "",
             f"Nur Paper-Trading mit gratis Kursen, {money(book.START_BALANCE)} Startkapital je Konto, Start {state['since']}. "
             f"Letzter Check: {when(state['last_check'])} (Schweizer Zeit), letzte US-Session: {state['last_day'] or 'noch keine'}.", ""]
    if state["notes"]:
        lines += [f"⚠️ Beim letzten Lauf fehlten Kursdaten für: {', '.join(state['notes'])}. Wird beim nächsten Lauf nachgeholt.", ""]
    lines += ["| Konto | Ziel | Kontostand | Rendite | Fertige Trades | Treffer | Offen |", "| --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    for key, a in state["accounts"].items():
        value = book.equity(a)
        lines.append(f"| **{NAME[key]}** | {GOAL[key]} | {money(value)} | {pct(value / book.START_BALANCE - 1)} | {len(a['closed'])} | {hits(a['closed'])} | "
                     f"{sum(len(a[b]) for b in ('dips', 'night', 'coins', 'panic', 'funding'))} |")
    for key, a in state["accounts"].items():
        lines += ["", f"## {NAME[key]}", "", f"Start: {a['since']}", "", "| Baustein | Einsatz | Trades | Treffer | Gewinn |", "| --- | --- | ---: | ---: | ---: |"]
        for block, label in BLOCK.items():
            weight = a["weights"].get(block, 0)
            if weight:
                trades = [t for t in a["closed"] if t["block"] == block]
                size = f"{weight:.0%} des Kapitals" if block == "funding" else f"bis {weight:g}× Konto"
                lines.append(f"| {label} | {size} | {len(trades)} | {hits(trades)} | {money(sum(t['pnl'] for t in trades))} |")
        lines += ["", "**Offen**", "", *open_lines(a), "", "**Letzte 12 fertige Trades mit Begründung**", ""]
        lines += [trade_line(t) for t in reversed(a["closed"][-12:])] or ["Noch keine fertigen Trades."]
    if state.get("market"):
        m = state["market"]
        best = ", ".join(f"{coin} {rate:.3%}" for coin, rate in m["best"])
        lines += ["", f"Funding-Markt heute: {m['coins']} Coins geprüft, {m['above']} über der Kaufschwelle. Höchste Sätze pro Tag: {best}."]
    if state.get("coin_market"):
        m = state["coin_market"]
        trend = "über dem 200-Tage-Schnitt, neue Käufe erlaubt" if m["calm"] else "unter dem 200-Tage-Schnitt, darum keine neuen Käufe"
        lines += ["", f"Krypto-Rücksetzer heute: {m['checked']} Coins geprüft, {m['active']} mit aktiven Kauf-Stufen. Bitcoin ist {trend}."]
    if state.get("panic_market"):
        m = state["panic_market"]
        lines += ["", f"Panik-Käufe: {m['coins']} Coins geprüft bis {when(state['panic_until'] + 300)}. Grösste Bewegungen der letzten 4 Stunden: " + ", ".join(f"{c} {pct(v)}" for v, c in m["worst"]) + ". Gekauft wird erst ab −10 %."]
    lines += ["", "## Gut zu wissen", "",
              "- Die Trefferquote der Rücksetzer ist hoch, weil nachgekauft und in die Erholung verkauft wird. Das erreicht auch ein Zufallsmarkt; entscheidend ist der Gewinn.",
              "- Alle Konten nutzen Hebel. Ein Crash an einem Tag (1987: −20 %) könnte beim Treffer Bot und beim Nasdaq Bot über die Hälfte und beim Geld Bot das ganze Konto kosten.",
              "- Der Daytrading Bot hält keine Aktien-Position über Nacht. Panik-Käufe haben keinen Stop; fällt der Markt weiter, verlieren viele Coins gleichzeitig.",
              "- Regeln, Backtest und verworfene Ideen: `mix-bot/README.md`.", ""]
    return "\n".join(lines)
