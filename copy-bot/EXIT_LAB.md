# Ausstiegs-Labor Copy-Bot

Stand 17.12.2026 10:07 UTC. Alle bisherigen Einstiege des Copy-Bots wurden mit verschiedenen Ausstiegsregeln nachgerechnet (5-Minuten-Kerzen, Ausstiege der Trader aus ihren echten Ausführungen, Gebühren wie im Bot). Innerhalb einer Kerze zählt der Stop vor dem Ziel. Noch offene Positionen sind zum letzten Kurs bewertet.

**Kontorendite** = Summe aller Trades bei 5 % Einsatz pro Trade (ohne Zinseszins). **Hälfte 1/2** = ältere und neuere Hälfte der Einstiege: Eine gute Regel sollte in beiden Hälften vorne sein.

## Einstieg wie a/c (ein Trader eröffnet neu): 0 Einstiege

| Regel | Trades | Kontorendite (5 % Einsatz) | Ø pro Trade | Gewinner | Profit-Faktor | Schlechtester Trade | Hälfte 1 | Hälfte 2 | noch offen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |

## Einstieg wie b/d (mindestens 3 Trader halten dieselbe Position): 20 Einstiege

| Regel | Trades | Kontorendite (5 % Einsatz) | Ø pro Trade | Gewinner | Profit-Faktor | Schlechtester Trade | Hälfte 1 | Hälfte 2 | noch offen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Nur Zeit: 4 Stunden halten | 20 | -0,37 % | -0,37 % | 30% | 0,46 | -4,9 % | -0,16 % | -0,22 % | 0 |
| Trader + max. 1 Tag | 20 | -0,56 % | -0,56 % | 25% | 0,56 | -6,7 % | -0,28 % | -0,28 % | 0 |
| Nur Zeit: 1 Tag halten | 20 | -0,56 % | -0,56 % | 25% | 0,56 | -6,7 % | -0,28 % | -0,28 % | 0 |
| Trader + Stop 6× ATR + max. 2 Tage | 20 | -0,67 % | -0,67 % | 30% | 0,65 | -9,5 % | -0,18 % | -0,49 % | 0 |
| Trader + Stop 6× ATR + max. 3 Tage (heute bei c/d) | 20 | -0,68 % | -0,68 % | 30% | 0,66 | -9,5 % | -0,12 % | -0,56 % | 2 |
| Trader + Stop 4× ATR + max. 3 Tage | 20 | -0,73 % | -0,73 % | 25% | 0,64 | -6,4 % | -0,37 % | -0,36 % | 2 |
| Trader + Stop 8× ATR + max. 3 Tage | 20 | -0,80 % | -0,80 % | 30% | 0,63 | -9,2 % | -0,12 % | -0,68 % | 4 |
| Trader + Stop 10× ATR + max. 3 Tage | 20 | -0,94 % | -0,94 % | 30% | 0,59 | -9,2 % | -0,12 % | -0,82 % | 4 |
| Trader + max. 3 Tage | 20 | -0,95 % | -0,95 % | 35% | 0,59 | -9,2 % | -0,12 % | -0,83 % | 4 |
| Nur Zeit: 3 Tage halten | 20 | -1,04 % | -1,04 % | 35% | 0,55 | -9,2 % | -0,16 % | -0,89 % | 4 |
| Erster draussen + Stop 6× ATR + max. 3 Tage | 20 | -1,13 % | -1,13 % | 25% | 0,38 | -9,5 % | -0,09 % | -1,05 % | 0 |
| Trader + Stop 6× ATR + Ziel 12× ATR + max. 3 Tage | 20 | -1,14 % | -1,14 % | 30% | 0,44 | -9,5 % | -0,12 % | -1,01 % | 2 |
| Hälfte draussen + Stop 6× ATR + max. 3 Tage | 20 | -1,19 % | -1,19 % | 35% | 0,37 | -9,5 % | -0,07 % | -1,12 % | 2 |
| Trader + Stop 3× ATR (wie a/b) | 20 | -1,24 % | -1,24 % | 25% | 0,46 | -5,7 % | -1,15 % | -0,09 % | 4 |
| Trader + Stop 6× ATR + max. 5 Tage | 20 | -1,28 % | -1,28 % | 40% | 0,56 | -9,5 % | -0,38 % | -0,90 % | 2 |
| Hälfte draussen + Stop 6× ATR + max. 5 Tage | 20 | -1,41 % | -1,41 % | 40% | 0,45 | -9,5 % | +0,05 % | -1,46 % | 2 |
| Trader + Ziel 6× ATR | 20 | -1,43 % | -1,43 % | 50% | 0,59 | -9,3 % | -0,23 % | -1,20 % | 11 |
| Trader + nachziehender Stop 6× ATR | 20 | -1,44 % | -1,44 % | 30% | 0,44 | -9,3 % | -0,88 % | -0,56 % | 2 |
| Hälfte draussen + max. 3 Tage | 20 | -1,46 % | -1,46 % | 40% | 0,33 | -9,2 % | -0,07 % | -1,39 % | 4 |
| Hälfte draussen + Stop 6× ATR | 20 | -1,71 % | -1,71 % | 40% | 0,36 | -9,5 % | -0,25 % | -1,46 % | 6 |
| Trader + Stop 6× ATR (wie c/d) | 20 | -1,97 % | -1,97 % | 35% | 0,41 | -9,5 % | -1,07 % | -0,90 % | 7 |
| Trader + Stop 6× ATR + max. 7 Tage | 20 | -1,97 % | -1,97 % | 35% | 0,41 | -9,5 % | -1,07 % | -0,90 % | 7 |
| Hälfte draussen + Stop 10× ATR + max. 5 Tage | 20 | -2,16 % | -2,16 % | 40% | 0,35 | -11,3 % | -0,25 % | -1,92 % | 4 |
| Wie die Trader (erster draussen), kein Stop | 20 | -2,26 % | -2,26 % | 20% | 0,22 | -9,3 % | -0,50 % | -1,76 % | 6 |
| Hälfte draussen + max. 5 Tage | 20 | -2,28 % | -2,28 % | 40% | 0,34 | -9,6 % | -0,16 % | -2,12 % | 8 |
| Hälfte der Trader draussen, kein Stop | 20 | -2,51 % | -2,51 % | 40% | 0,28 | -9,3 % | -0,40 % | -2,11 % | 15 |
| Trader + nachziehender Stop 12× ATR | 20 | -2,53 % | -2,53 % | 35% | 0,35 | -10,2 % | -1,19 % | -1,34 % | 11 |
| Trader + Stop 12× ATR | 20 | -2,68 % | -2,68 % | 35% | 0,34 | -9,3 % | -1,23 % | -1,44 % | 14 |
| Trader + Ziel 12× ATR | 20 | -2,76 % | -2,76 % | 45% | 0,27 | -9,3 % | -1,23 % | -1,53 % | 16 |
| Wie die Trader (alle draussen), kein Stop | 20 | -2,78 % | -2,78 % | 35% | 0,33 | -9,3 % | -1,23 % | -1,55 % | 18 |
| Trader + Stop 20× ATR (nur Notfall) | 20 | -2,94 % | -2,94 % | 35% | 0,32 | -11,9 % | -1,23 % | -1,70 % | 15 |

Übersprungen (Daten fehlten): 2 Einstiege.
