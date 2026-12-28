"""Render the German report from persisted paper trades."""

from datetime import datetime, timezone

from engine import BTC, D2_RULE, F_RULE, RETIRED_SINCE, START_BALANCE, STOP_ATR, equity, fee_rate, is_retired
from market import HL_PREFIX, TRADER_COUNT

EXIT_REASONS = {
    "stop": "Stop erreicht",
    "time": "Maximale Haltedauer erreicht",
    "sources": "Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel)",
    "target": "Ziel erreicht",
    "trail": "Nachziehender Stop erreicht",
}
LAB = "https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md"


def stop_text(trade):
    variant = trade["account"].split("/")[0]
    if trade.get("stop") is None:
        return "kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen"
    if trade.get("trailed"):
        return f"nachziehender Stop {amount(trade['stop'], 8)} USDT"
    return f"Stop {amount(trade['stop'], 8)} USDT aus {STOP_ATR.get(variant) or trade.get('trail_atr')} × ATR"


def size_text(trade):
    if trade.get("stake") is not None:
        return f"Einsatz {percent(trade['stake'])} des Kontos"
    if trade.get("risk") is None:
        return "ohne geplantes Verlustrisiko"
    return f"geplantes Verlustrisiko {amount(trade['risk'])} USDT"


def stamp(epoch):
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%d.%m.%Y %H:%M UTC")


def address(wallet):
    return f"`{wallet[:8]}…{wallet[-4:]}`"


def amount(value, digits=2):
    return f"{value:,.{digits}f}".replace(",", "’").replace(".", ",")


def percent(value):
    return f"{amount(value * 100)} %"


COMMODITIES = {
    "GOLD", "SILVER", "PLATINUM", "PALLADIUM", "COPPER", "ALUMINIUM", "ALUMINUM", "URANIUM",
    "CL", "OIL", "WTI", "BRENT", "NATGAS", "GAS", "CORN", "WHEAT", "SOYBEAN", "SOYBEANS",
    "COFFEE", "COCOA", "SUGAR", "COTTON", "XAU", "XAG",
}
INDICES = {
    "XYZ100", "SP500", "SPX", "US500", "US100", "NDX", "NAS100", "DJI", "US30", "DOW", "RUSSELL",
    "RUT", "DAX", "GER40", "NIKKEI", "JP225", "HSI", "KR200", "KOSPI", "FTSE", "UK100", "VIX",
}
CURRENCIES = {"EUR", "JPY", "GBP", "CHF", "AUD", "CAD", "CNH", "NZD", "MXN", "KRW", "INR", "BRL", "DXY"}


def market_kind(trade, native=()):
    """Short label for where and what was traded; `native` lists Hyperliquid's own crypto perps."""
    symbol = trade["symbol"]
    if not symbol.startswith(HL_PREFIX):
        return "Krypto, Binance-Kurs"
    coin = symbol[len(HL_PREFIX):]
    if ":" not in coin:
        return "Krypto, Hyperliquid"
    dex, name = coin.split(":", 1)
    base = name.upper()
    if base in {coin.upper() for coin in native}:
        kind = "Krypto"
    elif base in COMMODITIES:
        kind = "Rohstoff"
    elif base in INDICES:
        kind = "Index"
    elif base in CURRENCIES or (len(base) == 6 and base[:3] in CURRENCIES and base[3:] in CURRENCIES | {"USD"}):
        kind = "Devisen"
    else:
        kind = "Aktie/Sonstiges"
    return f"{kind}, Hyperliquid-Markt {dex}"


def signal_reason(trade):
    wallets = ", ".join(address(wallet) for wallet in trade["wallets"])
    direction = "steigende" if trade["side"] == "long" else "fallende"
    return (
        f"{len(trade['wallets'])} Konten setzten neu auf {direction} Kurse, "
        f"mindestens {trade['required']} verlangt ({wallets}). "
        + (
            f"Beim Folgecheck: Hyperliquid-Kurs {amount(trade['entry'], 8)} USDT (Ausführung dort, "
            f"Gebühr {amount(fee_rate(trade['symbol']) * 100, 3)} % je Seite). "
            if trade["symbol"].startswith(HL_PREFIX) else
            f"Beim Folgecheck: Binance-Kurs {amount(trade['entry'], 8)}, "
            f"Hyperliquid-Kurs {amount(trade['mid'], 8)} USDT. "
        ) +
        f"{stop_text(trade)} (ATR {amount(trade['atr'], 8)}), Menge {amount(trade['quantity'], 8)}, "
        f"Einsatz {amount(trade['quantity'] * trade['entry'])} USDT, "
        f"{size_text(trade)}, "
        f"Einstiegsgebühr {amount(trade['entry_fee'])} USDT."
    )


def render(state):
    title = [
        "# Copy-Bot",
        "",
        "H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto",
        "",
    ]
    last_check = state["last_check"]
    if last_check is None:
        return "\n".join(title + [
            "Der erste Check steht aus. Der laufende Bericht erscheint nach dem Start "
            "[auf dem Branch `copy-bot-state`](https://github.com/itslevinova-prog/Trading-Bot/"
            "blob/copy-bot-state/copy-bot/REPORT.md).",
            "",
        ])

    marks = state["marks"]
    native = state.get("native_coins", [])
    prices = {symbol: mark[0] for symbol, mark in marks.items()}
    btc_return = prices[BTC] / state["btc_start"] - 1 if BTC in prices else None
    lines = title + [
        f"Letzter Check: {stamp(last_check)}.",
        "",
        "## Kontostand im Vergleich mit Bitcoin",
        "",
    ]
    if btc_return is not None:
        lines += [
            f"10’000 USDT in Bitcoin wären heute {amount(START_BALANCE * (1 + btc_return))} "
            f"USDT wert ({percent(btc_return)}, Kursstand {stamp(marks[BTC][1])}).",
            "",
        ]
    else:
        lines += ["Der Bitcoin-Vergleich beginnt mit dem ersten verfügbaren Kurs.", ""]
    header = [
        "| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    active, retired = [], []
    open_trades = []
    for account_id, account in state["accounts"].items():
        variant, profile = account_id.split("/")
        balance = equity(account, prices) if all(
            trade["symbol"] in prices for trade in account["open"].values()
        ) else None
        change = balance / START_BALANCE - 1 if balance is not None else None
        own_btc = btc_return
        if account.get("btc_start") and BTC in prices:
            own_btc = prices[BTC] / account["btc_start"] - 1
        elif "since" in account:
            own_btc = None
        difference = (
            f"{amount((change - own_btc) * 100)} Pp."
            if change is not None and own_btc is not None else "—"
        )
        if "since" in account:
            variant = f"{variant} (ab {stamp(account['since'])})"
        closed = [trade for trade in state["closed"] if trade["account"] == account_id]
        closed_fees = sum(trade["entry_fee"] + trade["exit"]["fee"] for trade in closed)
        fees = closed_fees + sum(trade["entry_fee"] for trade in account["open"].values())
        gross = sum(trade["exit"]["gross"] for trade in closed)
        cost_multiple = f"{amount(gross / closed_fees)}×" if closed_fees else "—"
        balance_text = f"{amount(balance)} USDT" if balance is not None else "Kurs fehlt"
        change_text = percent(change) if change is not None else "—"
        (retired if is_retired(account_id) else active).append(
            f"| {variant} | {profile} | {balance_text} | {change_text} | {difference} | "
            f"{len(closed)} | {amount(fees)} USDT | {cost_multiple} |"
        )
        open_trades.extend(account["open"].values())
    lines += ["### Aktive Varianten", ""] + header + active + ["", f"### Stillgelegt (seit {RETIRED_SINCE}, keine neuen Trades)", ""]
    lines += header + retired + [
        "",
        "¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.",
        "² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.",
        "",
        "b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. "
        "Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.",
        "",
        "**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: "
        "e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.",
        "",
        f"**f** (stillgelegt seit 28.12.2026): kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor]({LAB}): {F_RULE}.",
        "",
        f"**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor]({LAB}): {D2_RULE}.",
        "",
        "**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, "
        "verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.",
        "",
        f"**Stillgelegt seit {RETIRED_SINCE}**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und "
        "c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. f sowie d vorsichtig und d normal waren nach 7 bzw. 17 Trades im Minus; d aggressiv läuft weiter. Alle Stillgelegten eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.",
        "",
        "## Offene Positionen",
        "",
    ]
    if not open_trades:
        lines += ["Aktuell ist keine Position offen.", ""]
    for trade in open_trades:
        coin, symbol = trade["coin"], trade["symbol"]
        direction = "steigend" if trade["side"] == "long" else "fallend"
        lines.append(
            f"- **{coin} ({market_kind(trade, native)}), {direction} · {trade['account']}**. "
            f"Einstieg {stamp(trade['entered_at'])}, {stop_text(trade)}, "
            f"Menge {amount(trade['quantity'], 8)}."
        )
        if symbol in marks:
            price, observed_at = marks[symbol]
            lines[-1] += f" Letzter Kurs {amount(price, 8)} USDT ({stamp(observed_at)})."
    if open_trades:
        lines.append("")

    lines += ["## Letzte 15 Trades", ""]
    recent = sorted(
        state["closed"] + open_trades,
        key=lambda trade: trade.get("exit", {}).get("at", trade["entered_at"]),
        reverse=True,
    )[:15]
    if not recent:
        lines += ["Bisher gab es keine simulierten Einstiege.", ""]
    for trade in recent:
        direction = "steigend" if trade["side"] == "long" else "fallend"
        lines += [
            f"- **{trade['coin']} ({market_kind(trade, native)}), {direction} · {trade['account']}**",
            f"  - Einstieg {stamp(trade['entered_at'])}. {signal_reason(trade)}",
        ]
        exit_trade = trade.get("exit")
        if exit_trade:
            lines += [
                f"  - Ausstieg {stamp(exit_trade['at'])}. {EXIT_REASONS[exit_trade['reason']]}. "
                f"Kurs {amount(exit_trade['price'], 8)} USDT, Gebühr {amount(exit_trade['fee'])} USDT, "
                f"Ergebnis vor Gebühren {amount(exit_trade['gross'])} USDT, "
                f"nach Gebühren {amount(exit_trade['net'])} USDT.",
            ]
    if recent:
        lines.append("")

    lines += ["## Aktuell kopierte Konten", ""]
    if state["selection_day"]:
        lines += [f"Letzte abgeschlossene Auswahl: {state['selection_day']} (UTC).", ""]
    progress = state["selection_progress"]
    if progress:
        lines += [
            f"Die Auswahl für {progress['day']} (UTC) läuft. "
            f"{len(progress['qualified'])} von {TRADER_COUNT} Konten bereits bestätigt.",
            "",
        ]
    if not state["traders"]:
        lines += ["Aktuell sind keine Konten in der Auswahl.", ""]
    for trader in state["traders"]:
        lines.append(
            f"- {address(trader['wallet'])} · Kontowert {amount(trader['account_value'])} USD · "
            f"Monatsrendite {percent(trader['monthly_roi'])} · "
            f"Schwankung {percent(trader['volatility'])} · {trader['trades']} Trades in 30 Tagen"
        )
    return "\n".join(lines).rstrip() + "\n"
