# Backtest London-Session NQ (H-044)

Quelle: Dukascopy USATECH.IDX / USA500.IDX (Indizes, 1 Minute, gratis). Zeitraum 2021-01-04 bis 2026-12-14, 1535 London-Sessions (08:00–12:00 Ortszeit). Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 01.01.2027 14:26 UTC in 6 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 491 | 49,5% | 135 | 146 | 159 | 0,81 | -0.06 | -6’601 USD | 18’399 USD | 32,5% | -0,1× | 19 Min. |
| strenger | wie ohne-filter, ohne erste Stunde, ohne Freitag, Stop-Abstand ab 20 Punkten (H-056) | 120 | 69,2% | 30 | 39 | 30 | 1,05 | +0.01 | 343 USD | 25’343 USD | 8,1% | 1,3× | 22 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 1525 | 52,4% | 450 | 458 | 485 | 0,87 | -0.04 | -11’823 USD | 13’177 USD | 53,8% | 0,2× | 21 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 2900
- Sweeps ohne SMT-Divergenz (verworfen): 5195
- Ausbrüche statt Sweeps: 5923
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 1973
- Kein BOS innert 15 Kerzen: 272
- Vollständige Setups (Sweep + SMT + BOS): 500

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2021 | 108 | 55,6% | 36,1% | 1,21 | +0.06 | 1’522 USD |
| 2022 | 72 | 54,2% | 19,4% | 0,55 | -0.15 | -2’807 USD |
| 2023 | 85 | 49,4% | 27,1% | 0,80 | -0.06 | -1’208 USD |
| 2024 | 98 | 41,8% | 27,6% | 0,74 | -0.08 | -1’719 USD |
| 2025 | 61 | 50,8% | 32,8% | 1,09 | +0.03 | 341 USD |
| 2026 | 67 | 44,8% | 17,9% | 0,43 | -0.20 | -2’729 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 Mo | 94 | 52,1% | 26,6% | 0,86 | -0.04 | -851 USD |
| 1 Di | 98 | 51,0% | 32,7% | 0,89 | -0.04 | -817 USD |
| 2 Mi | 102 | 48,0% | 26,5% | 0,75 | -0.09 | -1’887 USD |
| 3 Do | 88 | 53,4% | 28,4% | 0,96 | -0.01 | -244 USD |
| 4 Fr | 109 | 44,0% | 23,9% | 0,66 | -0.11 | -2’802 USD |

## Nach Uhrzeit (Ortszeit der Session, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08:00 | 171 | 46,8% | 29,2% | 0,71 | -0.12 | -4’102 USD |
| 09:00 | 104 | 52,9% | 29,8% | 0,93 | -0.02 | -453 USD |
| 10:00 | 81 | 46,9% | 29,6% | 0,71 | -0.09 | -1’803 USD |
| 11:00 | 135 | 51,9% | 22,2% | 0,97 | -0.00 | -244 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 249 | 56,6% | 29,7% | 0,91 | -0.02 | -1’518 USD |
| Short | 242 | 42,1% | 25,2% | 0,72 | -0.10 | -5’084 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf 3+ | 14 | 42,9% | 21,4% | 0,53 | -0.14 | -520 USD |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 43 | 60,5% | 25,6% | 0,92 | -0.01 | -198 USD |
| long|BOS nach 3-5 Kerzen|Anlauf 3+ | 25 | 64,0% | 40,0% | 2,11 | +0.17 | 1’051 USD |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 54 | 53,7% | 31,5% | 0,91 | -0.03 | -369 USD |
| long|BOS nach 6+ Kerzen|Anlauf 3+ | 47 | 57,4% | 19,1% | 0,55 | -0.12 | -1’500 USD |
| long|BOS nach 6+ Kerzen|Anlauf <3 | 66 | 56,1% | 36,4% | 1,00 | +0.00 | 17 USD |
| short|BOS nach 0-2 Kerzen|Anlauf 3+ | 21 | 47,6% | 28,6% | 0,84 | -0.05 | -251 USD |
| short|BOS nach 0-2 Kerzen|Anlauf <3 | 48 | 35,4% | 29,2% | 0,74 | -0.11 | -1’048 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 23 | 52,2% | 39,1% | 1,17 | +0.07 | 259 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 56 | 41,1% | 17,9% | 0,52 | -0.19 | -2’231 USD |
| short|BOS nach 6+ Kerzen|Anlauf 3+ | 34 | 44,1% | 20,6% | 0,77 | -0.08 | -483 USD |
| short|BOS nach 6+ Kerzen|Anlauf <3 | 60 | 41,7% | 25,0% | 0,69 | -0.11 | -1’330 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2026-12-07 | 10:08 | Long | 1 | 50.5 Pkt. | Ziel 1:1 | 99 USD |
| 2026-11-26 | 12:02 | Long | 4 | 21.0 Pkt. | Ziel 1:1 | 162 USD |
| 2026-11-25 | 11:39 | Long | 1 | 70.1 Pkt. | Stop | -142 USD |
| 2026-11-24 | 10:13 | Long | 1 | 61.4 Pkt. | Break-Even | 4 USD |
| 2026-11-18 | 09:36 | Short | 1 | 59.3 Pkt. | Stop | -121 USD |
| 2026-11-13 | 10:01 | Long | 2 | 34.3 Pkt. | Ziel 1:1 | 134 USD |
| 2026-11-12 | 10:01 | Short | 2 | 42.1 Pkt. | Stop | -172 USD |
| 2026-11-11 | 11:09 | Short | 2 | 30.8 Pkt. | Break-Even | 2 USD |
| 2026-11-10 | 09:17 | Short | 1 | 45.5 Pkt. | Break-Even | 3 USD |
| 2026-11-06 | 09:30 | Short | 1 | 67.2 Pkt. | Stop | -136 USD |
| 2026-11-04 | 11:52 | Long | 3 | 26.8 Pkt. | Break-Even | 2 USD |
| 2026-11-02 | 12:37 | Short | 3 | 24.0 Pkt. | Sessionende | 55 USD |
| 2026-10-27 | 09:56 | Long | 2 | 36.4 Pkt. | Ziel 1:1 | 143 USD |
| 2026-10-15 | 09:09 | Long | 2 | 36.0 Pkt. | Break-Even | 3 USD |
| 2026-10-12 | 09:27 | Short | 4 | 19.3 Pkt. | Break-Even | -0 USD |
| 2026-10-06 | 10:44 | Long | 5 | 16.4 Pkt. | Ziel 1:1 | 157 USD |
| 2026-09-22 | 11:05 | Short | 2 | 34.8 Pkt. | Stop | -143 USD |
| 2026-09-16 | 10:55 | Long | 2 | 33.6 Pkt. | Break-Even | 3 USD |
| 2026-09-09 | 09:30 | Long | 2 | 45.2 Pkt. | Stop | -185 USD |
| 2026-09-01 | 09:02 | Long | 4 | 19.5 Pkt. | Break-Even | -0 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
