# H-040 US-Session-Momentum

Ein Plausibilitätstest mit Freqtrade 2026.10, Variante v1, Profil normal und Score-Einsatz. Der Zeitraum reicht vom 1. Januar bis zum 31. Dezember 2022 (UTC). Die Aufwärmkerzen stammen aus Dezember 2021. Die 1h-Spot-Kerzen stammen aus dem [öffentlichen Binance-Datenarchiv](https://data.binance.vision/). Die feste Stichprobe umfasst BTC, ETH, BNB, XRP und SOL gegen USDT. Damit lässt sich die Signallogik prüfen. Für eine Bewertung der Strategie wäre auch die historische Top-10-Auswahl nach 24-Stunden-Volumen nötig.

| Kennzahl | Ergebnis |
|---|---:|
| Simuliertes Startguthaben | 10’000 USDT |
| Gebühr | 0,10 % je Seite (0,20 % Kauf und Verkauf) |
| Trades | 179 |
| Trefferquote | 35,8 % |
| Nettoergebnis | −1’850,01 USDT (−18,50 %) |
| Profit-Faktor | 0,52 |
| Maximaler Drawdown (geschlossene Trades) | 23,55 % |
| Durchschnittlicher Bruttoertrag je Trade | −0,47 % |
| Geschätzte Gebühren aus den Ausführungskursen | 812,66 USDT |
| Zeit-Ausstiege um 20 Uhr UTC | 133 |
| Stop-Ausstiege | 46 |

Die Lookahead-Analyse hat 20 Signale geprüft und keinen Befund gemeldet. Alle 179 Käufe erfolgten um 14 Uhr UTC. Es gab keine Übernachtpositionen und höchstens einen Kauf je Coin und UTC-Tag.

Der Test liefert ein negatives Ergebnis. Der durchschnittliche Bruttoertrag liegt unter der vorregistrierten Mindesthürde von +0,40 % je Trade. Die Stichprobe und das einzelne Entwicklungsjahr reichen für die geplante Beurteilung der Hypothese nicht aus. Status bleibt `open` für die Paper-Beobachtung. Es gab keine Parameteroptimierung und keinen Lauf für v2. Das Holdout-Jahr 2023 blieb unberührt.
