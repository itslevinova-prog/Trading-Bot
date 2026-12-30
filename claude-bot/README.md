# Claude-Agenten (H-053)

Zwei Agenten mit je einem Paper-Konto über 25’000 USD. **Claude Frei** entscheidet ohne Vorgaben, **Claude 18 Regeln** geht vor jedem Entscheid die 18 Trendregeln aus H-052 durch (auf Tageskursen, `trend_rules` in `market.json`). Beide entscheiden einmal pro Tag selbst: kaufen, auf fallende Kurse setzen oder nichts tun. Märkte: Bitcoin, Ethereum, Solana, Nasdaq 100 (QQQ), Gold (GLD). Kein echtes Geld, keine Keys. Stand und Begründungen: Branch `claude-bot-state`, Datei `claude-bot/REPORT.md`.

## Ablauf

1. 08:07 und 09:07 UTC: Der Workflow speichert aktuelle Kurse in `market.json` (Branch `claude-bot-state`).
2. Um 10:24 Uhr Schweizer Zeit liest eine geplante Claude-Sitzung ausserhalb dieses Repos die Kurse und aktuelle Nachrichten. Sie legt `decisions/frei/JJJJ-MM-TT.json` und `decisions/regeln/JJJJ-MM-TT.json` (UTC-Datum) im Branch `claude-bot-decisions` ab.
3. 09:47 UTC: Der Workflow führt den Entscheid für die Coins zum Preis dieses Laufs aus. QQQ und GLD folgen um 15:07 UTC bei offener US-Börse.

Format: `{"weights": {"BTC": -0.2, "QQQ": 0.3}, "reason": "…"}`. Fehlende Märkte bedeuten 0. Dateien von früheren Tagen werden nie geändert.

**Warum das nicht schummeln kann:** Es gibt keinen Backtest, weil Claude alte Kurse kennt. Gehandelt wird nur nach vorne, und der Ausführungspreis entsteht erst nach dem gespeicherten Entscheid.

## Grenzen im Code

Höchstens 50 % pro Markt, zusammen höchstens 100 % des Kontos, kein Hebel. Ungültige oder mehr als einen Tag alte Entscheide werden nicht gehandelt. Kosten: Coins 0,10 %, ETFs 0,05 % je Seite, dazu 5 % pro Jahr auf Coins und auf alle Wetten auf fallende Kurse. Dividenden von QQQ sind nicht eingerechnet.

Im Repo selbst wird kein Sprachmodell aufgerufen, `AI_ALLOW_REMOTE` bleibt `false`. Ob Claude Kurse vorhersagen kann, ist völlig offen.

Tests: `cd claude-bot && python -m unittest discover -s tests`.
