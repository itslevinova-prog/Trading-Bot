# Backtest London-Session NQ (H-044)

Quelle: Yahoo Finance NQ=F / ES=F (Futures, 1 Minute, letzte ~29 Tage). Zeitraum 2026-12-22 bis 2026-12-31, 6 London-Sessions (08:00–12:00 Ortszeit). Je Variante 25’000 USD Startkapital, 1 % Risiko pro Trade, Kosten wie im Paper-Bot (1 Tick Slippage je Markt-Ausführung, 0,75 USD Kommission je Kontrakt und Ausführung). Jede Session wird nur mit Mustern aus den Wochen davor entschieden (Walk-forward, kein Blick in die Zukunft).

Erstellt 01.01.2027 14:26 UTC in 2 s.

## Übersicht

| Variante | Regel | Trades | Trefferquote | Ziel 1:1 | Break-Even | Stop | Profit-Faktor | Ø R | Netto | Endkapital | Max. Drawdown | Brutto-Vorteil ÷ Kosten | Ø Dauer |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie Vorlage) | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 0 | – | – | – | – | – | – | – | 25’000 USD | – | – | – |
| ohne-filter | jedes Setup (Sweep + SMT + BOS) | 6 | 66,7% | 3 | 3 | 0 | 198,59 | +0.41 | 622 USD | 25’622 USD | 0,0% | 10,4× | 15 Min. |
| strenger | wie ohne-filter, ohne erste Stunde, ohne Freitag, Stop-Abstand ab 20 Punkten (H-056) | 1 | 100,0% | 1 | 0 | 0 | – | +0.68 | 169 USD | 25’169 USD | 0,0% | 43,2× | 15 Min. |
| ohne-SMT | wie ohne-filter, aber ohne SMT-Bedingung (zeigt, was SMT bringt) | 8 | 75,0% | 4 | 4 | 0 | 274,61 | +0.43 | 862 USD | 25’862 USD | 0,0% | 11,6× | 14 Min. |

Trefferquote = Anteil Trades mit Gewinn nach Kosten (Ziel oder Break-Even im Plus). Brutto-Vorteil ÷ Kosten: Regel im Repo verlangt mindestens 2×.

## Trichter (alle Sessions)

- Sweeps mit SMT-Divergenz: 24
- Sweeps ohne SMT-Divergenz (verworfen): 15
- Ausbrüche statt Sweeps: 23
- Setups verworfen (Kurs über/unter Sweep-Extrem vor dem BOS): 13
- Kein BOS innert 15 Kerzen: 2
- Vollständige Setups (Sweep + SMT + BOS): 6

## Nach Jahr (Variante ohne-filter)

| Jahr | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2026 | 6 | 66,7% | 50,0% | 198,59 | +0.41 | 622 USD |

## Nach Wochentag (Variante ohne-filter)

| Tag | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 Di | 4 | 50,0% | 50,0% | 127,94 | +0.40 | 400 USD |
| 2 Mi | 1 | 100,0% | 100,0% | – | +0.85 | 217 USD |
| 3 Do | 1 | 100,0% | 0,0% | – | +0.02 | 6 USD |

## Nach Uhrzeit (Ortszeit der Session, Einstieg) (Variante ohne-filter)

| Stunde | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 08:00 | 3 | 66,7% | 33,3% | 228,14 | +0.32 | 238 USD |
| 09:00 | 2 | 100,0% | 100,0% | – | +0.77 | 386 USD |
| 10:00 | 1 | 0,0% | 0,0% | 0,00 | -0.01 | -2 USD |

## Nach Richtung (Variante ohne-filter)

| Richtung | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Long | 2 | 0,0% | 0,0% | 0,00 | -0.01 | -3 USD |
| Short | 4 | 100,0% | 75,0% | – | +0.62 | 626 USD |

## Nach Muster (Variante ohne-filter)

| Muster | Trades | Trefferquote | Ziel erreicht | Profit-Faktor | Ø R | Netto |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 2 | 0,0% | 0,0% | 0,00 | -0.01 | -3 USD |
| short|BOS nach 0-2 Kerzen|Anlauf 3+ | 1 | 100,0% | 100,0% | – | +0.93 | 234 USD |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 1 | 100,0% | 0,0% | – | +0.02 | 6 USD |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 1 | 100,0% | 100,0% | – | +0.85 | 217 USD |
| short|BOS nach 6+ Kerzen|Anlauf 3+ | 1 | 100,0% | 100,0% | – | +0.68 | 169 USD |

## Letzte 20 Trades (ohne-filter)

| Tag | Einstieg | Richtung | MNQ | Stop-Abstand | Ausstieg | Ergebnis |
| --- | --- | --- | ---: | ---: | --- | ---: |
| 2026-12-31 | 09:35 | Short | 3 | 38.5 Pkt. | Break-Even | 6 USD |
| 2026-12-30 | 10:59 | Short | 7 | 16.2 Pkt. | Ziel 1:1 | 217 USD |
| 2026-12-29 | 11:20 | Long | 7 | 17.0 Pkt. | Break-Even | -2 USD |
| 2026-12-29 | 09:46 | Short | 4 | 30.0 Pkt. | Ziel 1:1 | 234 USD |
| 2026-12-22 | 10:34 | Short | 2 | 43.0 Pkt. | Ziel 1:1 | 169 USD |
| 2026-12-22 | 09:53 | Long | 6 | 18.2 Pkt. | Break-Even | -1 USD |

## Hinweise

- Dukascopy liefert Index-Kurse (Nasdaq 100, S&P 500), keine Futures. NQ und ES folgen ihnen eng, liegen aber um einen kleinen, gleichmässigen Abstand daneben; das Volumen ist Tick-Volumen.
- Innerhalb einer Kerze wird vorsichtig gerechnet: Stop vor Ziel, Break-Even-Stop erst ab der nächsten Kerze.
- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
