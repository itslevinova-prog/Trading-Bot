# Backtest London-Session NQ (H-044)

Quelle: Yahoo Finance NQ=F / ES=F (Futures, 1 Minute, letzte ~29 Tage). Zeitraum 2026-11-17 bis 2026-12-15, 19 London-Sessions. Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 15.12.2026 11:42 UTC in 4 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 7 | 42,9% | 1 | 3 | 3 | 0,50 | -0.14 | -244 USD | 24’756 USD | 1,9% | -5,9× | 21 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 16 | 50,0% | 3 | 6 | 7 | 0,42 | -0.19 | -757 USD | 24’243 USD | 4,0% | -6,5× | 20 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 37
- Sweeps ohne SMT-Divergenz (verworfen): 66
- Ausbrüche statt Sweeps: 74
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 26
- Kein BOS innert 15 Kerzen: 2
- Vollständige Setups (Sweep + SMT + BOS): 7

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026 | 7 | 42,9% | 14,3% | 0,50 | -0.14 | -244 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Di | 3 | 66,7% | 33,3% | 11,74 | +0.29 | 215 USD |
| 2 Mi | 2 | 0,0% | 0,0% | 0,00 | -0.56 | -279 USD |
| 3 Do | 1 | 0,0% | 0,0% | 0,00 | -0.75 | -185 USD |
| 4 Fr | 1 | 100,0% | 0,0% | – | +0.02 | 5 USD |

## Nach Uhrzeit (Londoner Zeit, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08:00 | 1 | 0,0% | 0,0% | 0,00 | -0.51 | -126 USD |
| 09:00 | 1 | 100,0% | 0,0% | – | +0.02 | 5 USD |
| 10:00 | 4 | 50,0% | 25,0% | 0,70 | -0.10 | -102 USD |
| 11:00 | 1 | 0,0% | 0,0% | 0,00 | -0.08 | -20 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 3 | 66,7% | 33,3% | 1,54 | +0.11 | 82 USD |
| Short | 4 | 25,0% | 0,0% | 0,02 | -0.33 | -326 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 2 | 100,0% | 50,0% | – | +0.48 | 235 USD |
| long|BOS nach 6+ Kerzen|Anlauf <3 | 1 | 0,0% | 0,0% | 0,00 | -0.61 | -152 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 2 | 0,0% | 0,0% | 0,00 | -0.41 | -205 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 2 | 50,0% | 0,0% | 0,04 | -0.24 | -121 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2026-12-15 | 11:55 | Long | 4 | 29.5 Pkt. | Ziel 1:1 | 230 USD |
| 2026-12-10 | 11:13 | Short | 2 | 45.2 Pkt. | Stop | -185 USD |
| 2026-12-04 | 11:39 | Short | 2 | 46.8 Pkt. | Break-Even | 5 USD |
| 2026-12-01 | 12:50 | Short | 4 | 26.0 Pkt. | Break-Even | -20 USD |
| 2026-11-25 | 11:39 | Long | 1 | 75.2 Pkt. | Stop | -152 USD |
| 2026-11-24 | 10:14 | Long | 1 | 68.8 Pkt. | Break-Even | 5 USD |
| 2026-11-18 | 09:36 | Short | 1 | 62.2 Pkt. | Stop | -126 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
