# Claude Trend Bot (H-052)

Ein Paper-Konto mit 25’000 USD: eine Hälfte Bitcoin, eine Hälfte Nasdaq 100 (QQQ). Kein echtes Geld, keine Keys, nur gratis Kurse (Binance Spot, Yahoo Finance). Stand und Trades mit Begründung: Branch `trend-bot-state`, Datei `trend-bot/REPORT.md`.

## Regeln

**Bitcoin (steigend und fallend), alle 8 Stunden:** 18 Trendregeln stimmen ab: Kurs über/unter Durchschnitt, Kurs höher/tiefer als vor n Tagen, letzter Ausbruch nach oben/unten, je für 10, 20, 30, 50, 100 und 200 Tage. Zielgrösse = Durchschnitt der Stimmen × (40 % ÷ Schwankung der letzten 30 Tage, höchstens 1). Entscheid um 01, 09 und 17 Uhr UTC mit fertigen Stundenkerzen, Ausführung eine Stunde später.

**Nasdaq (nur steigend), jeden Börsentag:** Anteil der Durchschnitte (50, 100, 150, 200 Tage), über denen der Kurs liegt × (20 % ÷ Schwankung der letzten 20 Tage, höchstens 1,5). Entscheid zum Schlusskurs, Ausführung zum nächsten Schlusskurs.

Gehandelt wird nur, wenn sich die Zielgrösse um mindestens einen Zehntel der Hälfte ändert.

**Kosten:** Bitcoin 0,10 %, QQQ 0,05 % je Seite. Dazu 5 % pro Jahr auf jede Bitcoin-Position in beide Richtungen und auf den Nasdaq-Teil über seiner Hälfte (vorsichtige Annahme statt echtem Funding).

## Backtest

Nachgespielt mit dem Live-Code (`rules.py`, `book.py`), 1.1.2018 bis 30.12.2026, Bitcoin-Minutendaten von Bitstamp, QQQ-Tageskurse:

| | Normal | Doppelte Kosten |
| --- | ---: | ---: |
| Rendite pro Jahr | +20,6 % | +17,4 % |
| Grösster Rückgang | 16,3 % | 18,0 % |
| Brutto-Vorteil ÷ Kosten | 5,0× | 3,1× |

| 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| +4 % | +31 % | +61 % | +19 % | −3 % | +35 % | +29 % | −2 % | +25 % |

Ab 2022 allein: +15,5 % pro Jahr.

## Was dagegen spricht

- Bitcoin halten brachte seit 2019 mehr (rund +38 % pro Jahr), allerdings mit rund 77 % Rückgang.
- 2026 kam der Gewinn des Bitcoin-Teils praktisch nur von fallenden Kursen. Bei einer schnellen Wende verliert der Bot zuerst.
- Im Bärenmarkt 2022 verdiente der Bitcoin-Teil nichts (rund −3 %).
- Zufallsprobe mit 30-Tage-Blöcken (Version mit täglichem Entscheid): rund 18 % der simulierten Jahre endeten im Minus.
- Die Nasdaq-Hälfte kam nach Blick auf die Daten dazu, sie ist nicht unabhängig geprüft.
- Der 8-Stunden-Takt wurde mit 2015–2021 aus den zeitlichen Varianten gewählt. Der Nutzen ist klein und verschwindet beim Bitcoin-Teil mit doppelten Kosten fast.

## Getestet und verworfen

Auswahl nur mit 2015–2021, Kontrolle ab 2022 (Bitcoin-Teil). 11 Änderungen an Signal und Grösse: kein klarer Mehrgewinn. Ein- und Ausstieg: fester Stop (kein Unterschied), Nachzieh-Stop, halbe Gewinnmitnahme, auf Rücksetzer warten, RSI-Grenze, Signal glätten, Wochenende flach (meist weniger Gewinn).

## Betrieb

- Workflow `trend-bot.yml`, pünktlich gestartet durch den [Wecker](../wecker/README.md). Verpasste Läufe werden Kerze für Kerze nachgeholt.
- Not-Aus für neue und grössere Positionen: Datei `trend-bot/STOP` anlegen.
- Tests: `cd trend-bot && python -m unittest discover -s tests`.
