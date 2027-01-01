# Backtest London-Session NQ (H-044)

Quelle: Dukascopy USATECH.IDX / USA500.IDX (Indizes, 1 Minute, gratis). Zeitraum 2015-01-02 bis 2020-12-31, 1540 London-Sessions (08:00–12:00 Ortszeit). Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 01.01.2027 14:26 UTC in 7 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 231 | 34,2% | 61 | 65 | 84 | 0,59 | -0.15 | -7’574 USD | 17’426 USD | 31,3% | -0,3× | 30 Min. |
| strenger | wie ohne-filter, ohne erste Stunde, ohne Freitag, Stop-Abstand ab 20 Punkten (H-056) | 12 | 58,3% | 3 | 2 | 5 | 0,71 | -0.10 | -318 USD | 24’682 USD | 2,5% | -1,8× | 33 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 816 | 35,0% | 231 | 239 | 268 | 0,65 | -0.11 | -14’901 USD | 10’099 USD | 61,3% | -0,0× | 29 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 1833
- Sweeps ohne SMT-Divergenz (verworfen): 4020
- Ausbrüche statt Sweeps: 7224
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 1199
- Kein BOS innert 15 Kerzen: 207
- Vollständige Setups (Sweep + SMT + BOS): 352

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2015 | 20 | 30,0% | 20,0% | 0,40 | -0.28 | -1’369 USD |
| 2016 | 27 | 25,9% | 22,2% | 0,38 | -0.27 | -1’671 USD |
| 2017 | 5 | 60,0% | 20,0% | 1,49 | +0.11 | 115 USD |
| 2018 | 54 | 35,2% | 29,6% | 0,64 | -0.14 | -1’677 USD |
| 2019 | 52 | 36,5% | 34,6% | 0,82 | -0.06 | -628 USD |
| 2020 | 73 | 34,2% | 21,9% | 0,52 | -0.17 | -2’345 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 Mo | 38 | 34,2% | 28,9% | 0,49 | -0.25 | -1’986 USD |
| 1 Di | 43 | 37,2% | 27,9% | 0,68 | -0.10 | -971 USD |
| 2 Mi | 46 | 30,4% | 23,9% | 0,49 | -0.20 | -2’082 USD |
| 3 Do | 56 | 33,9% | 23,2% | 0,60 | -0.13 | -1’513 USD |
| 4 Fr | 48 | 35,4% | 29,2% | 0,70 | -0.10 | -1’022 USD |

## Nach Uhrzeit (Ortszeit der Session, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08:00 | 88 | 33,0% | 28,4% | 0,51 | -0.21 | -3’950 USD |
| 09:00 | 57 | 31,6% | 28,1% | 0,55 | -0.16 | -2’071 USD |
| 10:00 | 42 | 47,6% | 38,1% | 1,24 | +0.06 | 555 USD |
| 11:00 | 44 | 27,3% | 9,1% | 0,36 | -0.23 | -2’109 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 116 | 37,9% | 26,7% | 0,74 | -0.08 | -2’007 USD |
| Short | 115 | 30,4% | 26,1% | 0,47 | -0.23 | -5’567 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf 3+ | 7 | 71,4% | 57,1% | 117,82 | +0.55 | 771 USD |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 15 | 33,3% | 26,7% | 0,85 | -0.04 | -107 USD |
| long|BOS nach 3-5 Kerzen|Anlauf 3+ | 14 | 42,9% | 28,6% | 0,49 | -0.23 | -704 USD |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 27 | 25,9% | 22,2% | 0,46 | -0.21 | -1’200 USD |
| long|BOS nach 6+ Kerzen|Anlauf 3+ | 18 | 38,9% | 16,7% | 0,60 | -0.13 | -477 USD |
| long|BOS nach 6+ Kerzen|Anlauf <3 | 35 | 40,0% | 28,6% | 0,86 | -0.04 | -290 USD |
| short|BOS nach 0-2 Kerzen|Anlauf 3+ | 6 | 66,7% | 66,7% | 2,46 | +0.34 | 366 USD |
| short|BOS nach 0-2 Kerzen|Anlauf <3 | 16 | 12,5% | 12,5% | 0,17 | -0.41 | -1’360 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 15 | 26,7% | 20,0% | 0,33 | -0.38 | -1’171 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 22 | 36,4% | 31,8% | 0,53 | -0.21 | -1’026 USD |
| short|BOS nach 6+ Kerzen|Anlauf 3+ | 21 | 33,3% | 28,6% | 0,62 | -0.15 | -644 USD |
| short|BOS nach 6+ Kerzen|Anlauf <3 | 35 | 28,6% | 22,9% | 0,44 | -0.24 | -1’732 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2020-12-28 | 10:46 | Long | 6 | 12.1 Pkt. | Ziel 1:1 | 136 USD |
| 2020-12-17 | 09:38 | Short | 14 | 5.1 Pkt. | Ziel 1:1 | 123 USD |
| 2020-12-07 | 12:41 | Short | 9 | 8.6 Pkt. | Stop | -173 USD |
| 2020-12-04 | 10:57 | Short | 11 | 7.0 Pkt. | Ziel 1:1 | 137 USD |
| 2020-12-03 | 10:21 | Short | 4 | 19.2 Pkt. | Break-Even | -0 USD |
| 2020-11-26 | 10:15 | Long | 5 | 16.0 Pkt. | Break-Even | -2 USD |
| 2020-11-20 | 09:55 | Long | 5 | 15.9 Pkt. | Stop | -169 USD |
| 2020-11-20 | 09:35 | Short | 7 | 11.1 Pkt. | Stop | -170 USD |
| 2020-11-11 | 12:55 | Long | 4 | 19.3 Pkt. | Sessionende | 33 USD |
| 2020-11-05 | 12:00 | Long | 2 | 31.0 Pkt. | Stop | -128 USD |
| 2020-11-05 | 09:56 | Short | 3 | 22.6 Pkt. | Break-Even | 1 USD |
| 2020-11-05 | 09:12 | Long | 2 | 38.2 Pkt. | Break-Even | 4 USD |
| 2020-11-04 | 09:42 | Short | 1 | 51.3 Pkt. | Stop | -105 USD |
| 2020-10-23 | 10:04 | Short | 6 | 12.3 Pkt. | Stop | -159 USD |
| 2020-10-22 | 12:38 | Short | 8 | 10.3 Pkt. | Break-Even | -8 USD |
| 2020-10-22 | 09:46 | Short | 5 | 15.4 Pkt. | Break-Even | -2 USD |
| 2020-10-19 | 11:31 | Short | 4 | 20.0 Pkt. | Break-Even | -0 USD |
| 2020-10-15 | 12:16 | Short | 4 | 20.8 Pkt. | Stop | -174 USD |
| 2020-10-13 | 11:58 | Long | 7 | 11.1 Pkt. | Ziel 1:1 | 145 USD |
| 2020-10-08 | 12:26 | Long | 7 | 10.7 Pkt. | Break-Even | -6 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
