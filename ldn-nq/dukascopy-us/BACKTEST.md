# Backtest US-Session NQ (H-044)

Quelle: Dukascopy USATECH.IDX / USA500.IDX (Indizes, 1 Minute, gratis). Zeitraum 2021-01-04 bis 2026-12-14, 1534 US-Sessions (09:30–12:00 Ortszeit). Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 15.12.2026 12:38 UTC in 5 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 429 | 63,2% | 111 | 152 | 136 | 0,83 | -0.04 | -4’456 USD | 20’544 USD | 24,1% | -0,6× | 16 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 1041 | 62,6% | 297 | 349 | 332 | 0,88 | -0.03 | -7’497 USD | 17’503 USD | 33,5% | -0,2× | 17 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 2356
- Sweeps ohne SMT-Divergenz (verworfen): 3295
- Ausbrüche statt Sweeps: 4040
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 1608
- Kein BOS innert 15 Kerzen: 153
- Vollständige Setups (Sweep + SMT + BOS): 458

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2021 | 94 | 62,8% | 23,4% | 0,89 | -0.03 | -706 USD |
| 2022 | 63 | 66,7% | 20,6% | 0,79 | -0.05 | -774 USD |
| 2023 | 96 | 61,5% | 24,0% | 0,67 | -0.10 | -2’112 USD |
| 2024 | 63 | 61,9% | 28,6% | 0,92 | -0.02 | -281 USD |
| 2025 | 59 | 66,1% | 23,7% | 0,73 | -0.07 | -899 USD |
| 2026 | 54 | 61,1% | 38,9% | 1,10 | +0.03 | 315 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 Mo | 90 | 58,9% | 28,9% | 0,76 | -0.06 | -1’545 USD |
| 1 Di | 102 | 70,6% | 31,4% | 1,31 | +0.07 | 1’536 USD |
| 2 Mi | 78 | 62,8% | 23,1% | 0,69 | -0.09 | -1’603 USD |
| 3 Do | 72 | 68,1% | 26,4% | 0,94 | -0.02 | -234 USD |
| 4 Fr | 87 | 55,2% | 18,4% | 0,55 | -0.13 | -2’611 USD |

## Nach Uhrzeit (Ortszeit der Session, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 09:00 | 200 | 67,5% | 31,0% | 0,99 | -0.00 | -77 USD |
| 10:00 | 174 | 62,6% | 24,7% | 0,71 | -0.08 | -3’450 USD |
| 11:00 | 55 | 49,1% | 10,9% | 0,71 | -0.09 | -928 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 240 | 65,0% | 23,3% | 0,85 | -0.04 | -2’108 USD |
| Short | 189 | 60,8% | 29,1% | 0,81 | -0.05 | -2’348 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf 3+ | 10 | 60,0% | 0,0% | 0,04 | -0.34 | -717 USD |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 72 | 66,7% | 33,3% | 1,10 | +0.02 | 410 USD |
| long|BOS nach 3-5 Kerzen|Anlauf 3+ | 21 | 47,6% | 14,3% | 0,45 | -0.20 | -973 USD |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 41 | 65,9% | 29,3% | 0,90 | -0.02 | -252 USD |
| long|BOS nach 6+ Kerzen|Anlauf 3+ | 40 | 60,0% | 20,0% | 0,66 | -0.09 | -883 USD |
| long|BOS nach 6+ Kerzen|Anlauf <3 | 56 | 73,2% | 16,1% | 1,15 | +0.02 | 305 USD |
| short|BOS nach 0-2 Kerzen|Anlauf 3+ | 14 | 64,3% | 28,6% | 0,96 | -0.02 | -34 USD |
| short|BOS nach 0-2 Kerzen|Anlauf <3 | 58 | 53,4% | 29,3% | 0,65 | -0.12 | -1’717 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 17 | 52,9% | 35,3% | 0,81 | -0.07 | -262 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 46 | 73,9% | 28,3% | 1,73 | +0.10 | 985 USD |
| short|BOS nach 6+ Kerzen|Anlauf 3+ | 22 | 63,6% | 13,6% | 0,33 | -0.18 | -981 USD |
| short|BOS nach 6+ Kerzen|Anlauf <3 | 32 | 56,2% | 37,5% | 0,88 | -0.05 | -339 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2026-12-11 | 15:31 | Long | 1 | 75.3 Pkt. | Break-Even | 6 USD |
| 2026-11-02 | 17:54 | Long | 2 | 34.8 Pkt. | Stop | -143 USD |
| 2026-11-02 | 16:13 | Long | 1 | 85.8 Pkt. | Ziel 1:1 | 170 USD |
| 2026-10-26 | 15:11 | Long | 1 | 94.8 Pkt. | Ziel 1:1 | 188 USD |
| 2026-10-23 | 16:17 | Short | 1 | 80.4 Pkt. | Stop | -163 USD |
| 2026-10-21 | 15:33 | Short | 1 | 65.5 Pkt. | Ziel 1:1 | 130 USD |
| 2026-10-07 | 15:38 | Short | 1 | 65.0 Pkt. | Break-Even | 5 USD |
| 2026-10-02 | 15:55 | Short | 2 | 43.5 Pkt. | Ziel 1:1 | 171 USD |
| 2026-10-01 | 16:31 | Long | 1 | 77.8 Pkt. | Ziel 1:1 | 154 USD |
| 2026-09-28 | 15:55 | Long | 1 | 70.4 Pkt. | Stop | -143 USD |
| 2026-09-22 | 16:49 | Long | 2 | 42.6 Pkt. | Break-Even | 5 USD |
| 2026-09-18 | 16:11 | Long | 2 | 40.9 Pkt. | Stop | -167 USD |
| 2026-09-18 | 15:51 | Short | 2 | 47.8 Pkt. | Ziel 1:1 | 188 USD |
| 2026-09-16 | 15:33 | Short | 2 | 35.8 Pkt. | Stop | -147 USD |
| 2026-09-07 | 16:57 | Short | 4 | 20.1 Pkt. | Ziel 1:1 | 155 USD |
| 2026-09-04 | 15:46 | Short | 1 | 51.6 Pkt. | Stop | -105 USD |
| 2026-09-02 | 15:55 | Short | 1 | 89.4 Pkt. | Stop | -181 USD |
| 2026-08-24 | 15:59 | Long | 1 | 85.4 Pkt. | Ziel 1:1 | 169 USD |
| 2026-08-10 | 17:16 | Long | 2 | 47.5 Pkt. | Stop | -194 USD |
| 2026-08-10 | 15:49 | Long | 1 | 91.8 Pkt. | Break-Even | 7 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
