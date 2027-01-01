# Backtest London-Session NQ (H-044)

Quelle: Dukascopy USATECH.IDX / USA500.IDX (Indizes, 1 Minute, gratis). Zeitraum 2021-01-04 bis 2026-12-14, 1535 London-Sessions (08:00–12:00 Ortszeit). Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 01.01.2027 14:26 UTC in 5 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 485 | 41,9% | 130 | 144 | 160 | 0,72 | -0.09 | -8’991 USD | 16’009 USD | 38,4% | -0,2× | 20 Min. |
| strenger | wie ohne-filter, ohne erste Stunde, ohne Freitag, Stop-Abstand ab 20 Punkten (H-056) | 71 | 69,0% | 20 | 23 | 16 | 1,20 | +0.05 | 778 USD | 25’778 USD | 3,0% | 2,3× | 24 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 1495 | 44,7% | 431 | 454 | 481 | 0,80 | -0.06 | -15’651 USD | 9’349 USD | 64,2% | 0,1× | 21 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 2800
- Sweeps ohne SMT-Divergenz (verworfen): 5151
- Ausbrüche statt Sweeps: 6022
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 1906
- Kein BOS innert 15 Kerzen: 262
- Vollständige Setups (Sweep + SMT + BOS): 493

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2021 | 107 | 43,0% | 33,6% | 0,99 | -0.00 | -99 USD |
| 2022 | 71 | 38,0% | 16,9% | 0,42 | -0.22 | -3’663 USD |
| 2023 | 83 | 31,3% | 24,1% | 0,67 | -0.10 | -1’712 USD |
| 2024 | 93 | 40,9% | 30,1% | 0,72 | -0.09 | -1’652 USD |
| 2025 | 60 | 51,7% | 33,3% | 1,09 | +0.03 | 270 USD |
| 2026 | 71 | 49,3% | 19,7% | 0,48 | -0.17 | -2’134 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 Mo | 93 | 44,1% | 24,7% | 0,70 | -0.09 | -1’822 USD |
| 1 Di | 100 | 43,0% | 32,0% | 0,82 | -0.05 | -1’255 USD |
| 2 Mi | 95 | 38,9% | 25,3% | 0,63 | -0.14 | -2’452 USD |
| 3 Do | 91 | 48,4% | 29,7% | 0,95 | -0.01 | -260 USD |
| 4 Fr | 106 | 35,8% | 22,6% | 0,59 | -0.15 | -3’202 USD |

## Nach Uhrzeit (Ortszeit der Session, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08:00 | 170 | 38,8% | 27,6% | 0,62 | -0.15 | -4’926 USD |
| 09:00 | 108 | 47,2% | 30,6% | 0,84 | -0.04 | -1’016 USD |
| 10:00 | 75 | 38,7% | 30,7% | 0,70 | -0.11 | -1’690 USD |
| 11:00 | 132 | 43,2% | 20,5% | 0,82 | -0.04 | -1’359 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 251 | 46,2% | 29,1% | 0,80 | -0.05 | -3’188 USD |
| Short | 234 | 37,2% | 24,4% | 0,65 | -0.13 | -5’803 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf 3+ | 13 | 30,8% | 23,1% | 0,48 | -0.17 | -548 USD |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 43 | 48,8% | 25,6% | 0,82 | -0.04 | -435 USD |
| long|BOS nach 3-5 Kerzen|Anlauf 3+ | 25 | 48,0% | 36,0% | 1,29 | +0.06 | 340 USD |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 54 | 44,4% | 31,5% | 0,89 | -0.04 | -386 USD |
| long|BOS nach 6+ Kerzen|Anlauf 3+ | 49 | 51,0% | 20,4% | 0,54 | -0.12 | -1’512 USD |
| long|BOS nach 6+ Kerzen|Anlauf <3 | 67 | 44,8% | 34,3% | 0,86 | -0.04 | -646 USD |
| short|BOS nach 0-2 Kerzen|Anlauf 3+ | 22 | 40,9% | 27,3% | 0,74 | -0.09 | -412 USD |
| short|BOS nach 0-2 Kerzen|Anlauf <3 | 39 | 30,8% | 25,6% | 0,63 | -0.15 | -1’131 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 23 | 52,2% | 39,1% | 1,18 | +0.07 | 240 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 56 | 28,6% | 17,9% | 0,46 | -0.22 | -2’356 USD |
| short|BOS nach 6+ Kerzen|Anlauf 3+ | 34 | 44,1% | 20,6% | 0,84 | -0.06 | -282 USD |
| short|BOS nach 6+ Kerzen|Anlauf <3 | 60 | 38,3% | 25,0% | 0,58 | -0.15 | -1’861 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2026-12-07 | 10:08 | Long | 1 | 54.0 Pkt. | Ziel 1:1 | 106 USD |
| 2026-11-26 | 12:02 | Long | 3 | 21.9 Pkt. | Ziel 1:1 | 127 USD |
| 2026-11-25 | 11:39 | Long | 1 | 72.3 Pkt. | Stop | -147 USD |
| 2026-11-24 | 10:13 | Long | 1 | 65.9 Pkt. | Break-Even | 5 USD |
| 2026-11-18 | 09:36 | Short | 1 | 64.3 Pkt. | Stop | -131 USD |
| 2026-11-13 | 10:01 | Long | 2 | 38.6 Pkt. | Ziel 1:1 | 152 USD |
| 2026-11-12 | 10:01 | Short | 1 | 47.2 Pkt. | Stop | -96 USD |
| 2026-11-11 | 11:09 | Short | 2 | 34.6 Pkt. | Break-Even | 3 USD |
| 2026-11-10 | 09:17 | Short | 1 | 50.7 Pkt. | Break-Even | 3 USD |
| 2026-11-06 | 09:30 | Short | 1 | 72.2 Pkt. | Stop | -146 USD |
| 2026-11-04 | 11:52 | Long | 2 | 30.0 Pkt. | Break-Even | 2 USD |
| 2026-11-02 | 12:37 | Short | 2 | 27.4 Pkt. | Sessionende | 42 USD |
| 2026-10-27 | 09:56 | Long | 1 | 42.3 Pkt. | Ziel 1:1 | 83 USD |
| 2026-10-15 | 10:26 | Long | 1 | 61.0 Pkt. | Ziel 1:1 | 121 USD |
| 2026-10-15 | 09:09 | Long | 1 | 42.6 Pkt. | Break-Even | 2 USD |
| 2026-10-12 | 09:27 | Short | 3 | 23.8 Pkt. | Break-Even | 1 USD |
| 2026-10-06 | 10:44 | Long | 3 | 20.2 Pkt. | Ziel 1:1 | 117 USD |
| 2026-09-24 | 10:44 | Long | 3 | 24.4 Pkt. | Stop | -152 USD |
| 2026-09-22 | 11:05 | Short | 1 | 42.4 Pkt. | Stop | -87 USD |
| 2026-09-16 | 10:55 | Long | 2 | 38.9 Pkt. | Break-Even | 4 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
