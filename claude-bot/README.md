# Claude Tages-Bot (H-053)

Claude entscheidet einmal pro Tag selbst über ein Paper-Konto mit 25’000 USD: kaufen, auf fallende Kurse setzen oder nichts tun. Märkte: Bitcoin, Ethereum, Solana, Nasdaq 100 (QQQ), Gold (GLD). Kein echtes Geld, keine Keys. Stand und Begründungen: Branch `claude-bot-state`, Datei `claude-bot/REPORT.md`.

## Ablauf

1. 17:07 UTC: Der Workflow speichert aktuelle Kurse in `market.json` (Branch `claude-bot-state`).
2. Rund eine Stunde später liest eine geplante Claude-Sitzung ausserhalb dieses Repos die Kurse, [`WISSEN.md`](WISSEN.md) und aktuelle Nachrichten. Sie legt `decisions/JJJJ-MM-TT.json` (UTC-Datum) im Branch `claude-bot-decisions` ab.
3. 19:07 UTC: Der Workflow führt den Entscheid zum Preis dieses Laufs aus. Ist die US-Börse zu, warten QQQ und GLD auf den nächsten Lauf bei offener Börse.

Format: `{"weights": {"BTC": -0.2, "QQQ": 0.3}, "reason": "…"}`. Fehlende Märkte bedeuten 0. Dateien von früheren Tagen werden nie geändert.

**Warum das nicht schummeln kann:** Es gibt keinen Backtest, weil Claude alte Kurse kennt. Gehandelt wird nur nach vorne, und der Ausführungspreis entsteht erst nach dem gespeicherten Entscheid.

## Grenzen im Code

Höchstens 50 % pro Markt, zusammen höchstens 100 % des Kontos, kein Hebel. Ungültige oder mehr als einen Tag alte Entscheide werden nicht gehandelt. Kosten: Coins 0,10 %, ETFs 0,05 % je Seite, dazu 5 % pro Jahr auf Coins und auf alle Wetten auf fallende Kurse. Dividenden von QQQ sind nicht eingerechnet.

Im Repo selbst wird kein Sprachmodell aufgerufen, `AI_ALLOW_REMOTE` bleibt `false`. Ob Claude Kurse vorhersagen kann, ist völlig offen.

Tests: `cd claude-bot && python -m unittest discover -s tests`.
