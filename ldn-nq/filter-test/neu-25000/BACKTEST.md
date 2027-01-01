# Backtest London-Session NQ (H-044)

Quelle: Dukascopy USATECH.IDX / USA500.IDX (Indizes, 1 Minute, gratis). Zeitraum 2015-01-02 bis 2020-12-31, 1540 London-Sessions (08:00–12:00 Ortszeit). Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 01.01.2027 14:26 UTC in 7 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 455 | 50,8% | 144 | 119 | 150 | 0,89 | -0.03 | -3’507 USD | 21’493 USD | 18,2% | 0,4× | 22 Min. |
| strenger | wie ohne-filter, ohne erste Stunde, ohne Freitag, Stop-Abstand ab 20 Punkten (H-056) | 113 | 61,9% | 31 | 33 | 34 | 0,86 | -0.04 | -1’095 USD | 23’905 USD | 7,8% | -0,2× | 25 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 1349 | 49,5% | 391 | 396 | 436 | 0,80 | -0.06 | -13’605 USD | 11’395 USD | 58,5% | -0,0× | 23 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 2537
- Sweeps ohne SMT-Divergenz (verworfen): 4463
- Ausbrüche statt Sweeps: 6228
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 1689
- Kein BOS innert 15 Kerzen: 257
- Vollständige Setups (Sweep + SMT + BOS): 469

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2015 | 61 | 50,8% | 26,2% | 0,65 | -0.11 | -1’668 USD |
| 2016 | 85 | 52,9% | 29,4% | 0,81 | -0.06 | -1’134 USD |
| 2017 | 67 | 44,8% | 32,8% | 1,01 | +0.01 | 41 USD |
| 2018 | 86 | 46,5% | 31,4% | 0,80 | -0.07 | -1’260 USD |
| 2019 | 75 | 49,3% | 41,3% | 1,25 | +0.07 | 1’099 USD |
| 2020 | 81 | 59,3% | 28,4% | 0,88 | -0.03 | -585 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 Mo | 66 | 42,4% | 27,3% | 0,56 | -0.17 | -2’565 USD |
| 1 Di | 100 | 58,0% | 36,0% | 1,20 | +0.05 | 1’135 USD |
| 2 Mi | 90 | 52,2% | 36,7% | 0,95 | -0.00 | -319 USD |
| 3 Do | 112 | 50,0% | 29,5% | 0,94 | -0.02 | -417 USD |
| 4 Fr | 87 | 48,3% | 27,6% | 0,79 | -0.07 | -1’341 USD |

## Nach Uhrzeit (Ortszeit der Session, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08:00 | 167 | 53,9% | 38,9% | 1,01 | +0.01 | 99 USD |
| 09:00 | 99 | 43,4% | 30,3% | 0,71 | -0.10 | -2’225 USD |
| 10:00 | 90 | 46,7% | 31,1% | 0,77 | -0.08 | -1’608 USD |
| 11:00 | 99 | 56,6% | 21,2% | 1,04 | +0.01 | 227 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 227 | 54,2% | 31,7% | 0,97 | -0.01 | -471 USD |
| Short | 228 | 47,4% | 31,6% | 0,82 | -0.05 | -3’036 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf 3+ | 13 | 69,2% | 46,2% | 1,36 | +0.12 | 321 USD |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 35 | 51,4% | 34,3% | 1,11 | +0.03 | 254 USD |
| long|BOS nach 3-5 Kerzen|Anlauf 3+ | 17 | 47,1% | 29,4% | 0,88 | -0.03 | -149 USD |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 60 | 46,7% | 26,7% | 0,67 | -0.11 | -1’442 USD |
| long|BOS nach 6+ Kerzen|Anlauf 3+ | 34 | 55,9% | 23,5% | 0,87 | -0.03 | -265 USD |
| long|BOS nach 6+ Kerzen|Anlauf <3 | 68 | 60,3% | 36,8% | 1,21 | +0.06 | 810 USD |
| short|BOS nach 0-2 Kerzen|Anlauf 3+ | 14 | 64,3% | 42,9% | 2,88 | +0.24 | 716 USD |
| short|BOS nach 0-2 Kerzen|Anlauf <3 | 38 | 39,5% | 21,1% | 0,43 | -0.22 | -1’883 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 27 | 37,0% | 29,6% | 0,74 | -0.09 | -542 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 43 | 37,2% | 25,6% | 0,53 | -0.18 | -1’811 USD |
| short|BOS nach 6+ Kerzen|Anlauf 3+ | 34 | 64,7% | 41,2% | 1,88 | +0.17 | 1’330 USD |
| short|BOS nach 6+ Kerzen|Anlauf <3 | 72 | 50,0% | 34,7% | 0,85 | -0.05 | -846 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2020-12-28 | 10:46 | Long | 4 | 23.0 Pkt. | Ziel 1:1 | 178 USD |
| 2020-12-17 | 09:38 | Short | 10 | 9.4 Pkt. | Ziel 1:1 | 172 USD |
| 2020-12-09 | 12:55 | Long | 15 | 6.3 Pkt. | Stop | -219 USD |
| 2020-12-07 | 12:41 | Short | 6 | 16.4 Pkt. | Stop | -209 USD |
| 2020-12-04 | 12:26 | Short | 6 | 15.9 Pkt. | Stop | -203 USD |
| 2020-12-04 | 10:57 | Short | 7 | 13.2 Pkt. | Ziel 1:1 | 174 USD |
| 2020-12-03 | 10:21 | Short | 2 | 37.8 Pkt. | Break-Even | 4 USD |
| 2020-11-26 | 10:15 | Long | 3 | 32.0 Pkt. | Break-Even | 4 USD |
| 2020-11-25 | 12:21 | Long | 4 | 22.1 Pkt. | Sessionende | 54 USD |
| 2020-11-20 | 09:55 | Long | 3 | 32.3 Pkt. | Stop | -200 USD |
| 2020-11-11 | 12:55 | Long | 2 | 40.5 Pkt. | Sessionende | 41 USD |
| 2020-11-05 | 12:00 | Long | 1 | 64.1 Pkt. | Stop | -130 USD |
| 2020-11-05 | 09:56 | Short | 2 | 46.5 Pkt. | Break-Even | 5 USD |
| 2020-11-05 | 09:12 | Long | 1 | 79.2 Pkt. | Break-Even | 6 USD |
| 2020-10-23 | 10:04 | Short | 4 | 25.4 Pkt. | Stop | -212 USD |
| 2020-10-22 | 12:38 | Short | 5 | 21.2 Pkt. | Break-Even | 1 USD |
| 2020-10-22 | 09:46 | Short | 3 | 32.2 Pkt. | Break-Even | 4 USD |
| 2020-10-19 | 11:31 | Short | 2 | 41.1 Pkt. | Break-Even | 4 USD |
| 2020-10-15 | 12:16 | Short | 2 | 42.8 Pkt. | Stop | -175 USD |
| 2020-10-13 | 11:58 | Long | 4 | 22.1 Pkt. | Ziel 1:1 | 171 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
