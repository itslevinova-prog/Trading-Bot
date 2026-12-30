# TikTok Strategy (H-054)

Ein Claude-Agent handelt den Nasdaq-Future (gerechnet in MNQ) in der London-Session, mit 25’000 USD Spielgeld. Vor jedem Plan geht er die [20 Schritte](STEPS.md) durch. Fehlt einer, handelt der Code nicht. Stand und Begründungen: Branch `tiktok-strategy-state`, Datei `tiktok-strategy/REPORT.md`.

Der Unterschied zu `ldn-nq/`: Dort laufen dieselben Ideen als starre Regeln, hier urteilt ein Agent.

## Ablauf an Werktagen

1. 03:07 und 04:07 UTC: Der Workflow speichert die Kurse von NQ und ES seit der letzten London-Session und die erkannten Setups der Vorwoche in `market.json`.
2. Um 05:30 Uhr Schweizer Zeit, vor der Session, legt eine geplante Claude-Sitzung ausserhalb dieses Repos `tiktok/JJJJ-MM-TT.json` im Branch `claude-bot-decisions` ab.
3. 12:17 UTC: Der Workflow spielt die Session Minute für Minute nach.

Format: `{"steps": {"1": "…", …, "20": "…"}, "orders": [{"side": "short", "sweep": 28150, "es_level": 7420, "trigger": 28110, "why": "…"}], "summary": "…"}`. `orders` darf leer sein.

## Was der Code festlegt

Ein Auftrag wird erst scharf, wenn NQ das Level `sweep` durchsticht. Nimmt ES dabei oder danach `es_level` auch, verfällt er (keine SMT-Divergenz). Schliessen 4 Kerzen in Folge hinter dem Level, gilt es als Ausbruch. Kommt der Kurs zurück und schliesst eine 1-Minuten-Kerze hinter `trigger`, folgt der Einstieg zur nächsten Eröffnung. Stop 2 Ticks hinter dem Sweep-Extrem. Ziel 1:1, Break-Even nach mehr als 50 % des Wegs auf +5 % des Stop-Abstands, Schluss um 12:00 Uhr London. 1 % Risiko, höchstens 3 Aufträge, eine Position gleichzeitig, Schluss bei 2 % Tagesverlust, Stop 5–100 Punkte entfernt. Kosten: 1 Tick Slippage je Markt-Ausführung, 0,75 USD je Kontrakt und Seite.

## Grenzen

- Yahoo-Kurse für Futures sind einige Minuten verzögert, und es gibt keine Bid/Ask-Daten.
- Der Agent plant nur einmal, vor der Session. Levels, die erst während der Session entstehen, kennt er nicht.
- Als starre Regeln verlor die Strategie 2021–2026 (H-044). Ob Urteil hilft, ist offen. Kein Backtest, weil Claude alte Kurse kennt.

Tests: `cd tiktok-strategy && python -m unittest discover -s tests`.
