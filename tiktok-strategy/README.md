# TikTok Strategy (H-054)

Ein Claude-Agent handelt den Nasdaq-Future (gerechnet in MNQ) in der London-Session, mit 25’000 USD Spielgeld. Vor jedem Plan geht er die [20 Schritte](STEPS.md) durch. Fehlt einer, handelt der Code nicht. Stand und Begründungen: Branch `tiktok-strategy-state`, Datei `tiktok-strategy/REPORT.md`.

Der Unterschied zu `ldn-nq/`: Dort laufen dieselben Ideen als starre Regeln, hier urteilt ein Agent.

## Ablauf an Werktagen

1. 08:07 und 09:07 UTC: Der Workflow speichert die 1-Minuten-Kerzen von NQ und ES, die erkannten Setups von heute und die der Vorwoche in `market.json`.
2. Rund eineinhalb Stunden nach Beginn der Session legt eine geplante Claude-Sitzung ausserhalb dieses Repos `tiktok/JJJJ-MM-TT.json` im Branch `claude-bot-decisions` ab.
3. 12:17 UTC: Der Workflow spielt die Session ab dem Zeitpunkt des Commits Minute für Minute nach.

Format: `{"steps": {"1": "…", …, "20": "…"}, "orders": [{"side": "short", "trigger": 28100, "stop": 28130, "why": "…"}], "summary": "…"}`. `orders` darf leer sein.

## Was der Code festlegt

Auslöser ist eine fertige 1-Minuten-Kerze, die hinter dem Auslöser schliesst, Einstieg zur nächsten Eröffnung. Ziel 1:1, Break-Even nach mehr als 50 % des Wegs auf +5 % des Stop-Abstands, Schluss um 12:00 Uhr London. 1 % Risiko, höchstens 3 Aufträge, eine Position gleichzeitig, Schluss bei 2 % Tagesverlust, Stop 5–100 Punkte entfernt. Kosten: 1 Tick Slippage je Markt-Ausführung, 0,75 USD je Kontrakt und Seite.

## Grenzen

- Yahoo-Kurse für Futures sind einige Minuten verzögert, und es gibt keine Bid/Ask-Daten.
- Der Agent plant nur einmal pro Tag. Setups, die später neu entstehen, verpasst er.
- Als starre Regeln verlor die Strategie 2021–2026 (H-044). Ob Urteil hilft, ist offen. Kein Backtest, weil Claude alte Kurse kennt.

Tests: `cd tiktok-strategy && python -m unittest discover -s tests`.
