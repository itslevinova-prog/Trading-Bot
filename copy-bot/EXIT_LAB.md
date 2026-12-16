# Ausstiegs-Labor Copy-Bot

Stand 16.12.2026 21:25 UTC. Alle bisherigen Einstiege des Copy-Bots wurden mit verschiedenen Ausstiegsregeln nachgerechnet (5-Minuten-Kerzen, Ausstiege der Trader aus ihren echten Ausführungen, Gebühren wie im Bot). Innerhalb einer Kerze zählt der Stop vor dem Ziel. Noch offene Positionen sind zum letzten Kurs bewertet.

**Kontorendite** = Summe aller Trades bei 5 % Einsatz pro Trade (ohne Zinseszins). **Hälfte 1/2** = ältere und neuere Hälfte der Einstiege: Eine gute Regel sollte in beiden Hälften vorne sein.

## Einstieg wie a/c (ein Trader eröffnet neu): 726 Einstiege

| Regel | Trades | Kontorendite (5 % Einsatz) | Ø pro Trade | Gewinner | Profit-Faktor | Schlechtester Trade | Hälfte 1 | Hälfte 2 | noch offen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trader + Ziel 6× ATR | 726 | -2,41 % | -0,07 % | 47% | 0,97 | -31,0 % | +1,50 % | -3,92 % | 57 |
| Trader + nachziehender Stop 12× ATR | 726 | -4,24 % | -0,12 % | 45% | 0,94 | -25,4 % | -0,23 % | -4,01 % | 64 |
| Trader + Stop 12× ATR | 726 | -4,75 % | -0,13 % | 45% | 0,93 | -27,6 % | -0,74 % | -4,01 % | 79 |
| Trader + Stop 20× ATR (nur Notfall) | 726 | -5,75 % | -0,16 % | 45% | 0,92 | -30,8 % | -1,74 % | -4,01 % | 85 |
| Trader + max. 3 Tage | 726 | -5,82 % | -0,16 % | 45% | 0,90 | -42,3 % | -1,81 % | -4,01 % | 21 |
| Wie die Trader (alle draussen), kein Stop | 726 | -6,24 % | -0,17 % | 45% | 0,91 | -31,0 % | -2,23 % | -4,01 % | 87 |
| Wie die Trader (erster draussen), kein Stop | 726 | -6,24 % | -0,17 % | 45% | 0,91 | -31,0 % | -2,23 % | -4,01 % | 87 |
| Nur Zeit: 3 Tage halten | 726 | -6,55 % | -0,18 % | 46% | 0,90 | -42,3 % | -3,10 % | -3,46 % | 455 |
| Trader + Ziel 12× ATR | 726 | -7,60 % | -0,21 % | 45% | 0,89 | -31,0 % | -3,58 % | -4,01 % | 83 |
| Trader + max. 1 Tag | 726 | -8,00 % | -0,22 % | 46% | 0,85 | -23,1 % | -3,99 % | -4,01 % | 13 |
| Nur Zeit: 4 Stunden halten | 726 | -8,80 % | -0,24 % | 43% | 0,76 | -14,4 % | -4,58 % | -4,22 % | 71 |
| Nur Zeit: 1 Tag halten | 726 | -9,66 % | -0,27 % | 45% | 0,83 | -23,1 % | -6,20 % | -3,46 % | 445 |
| Trader + Stop 6× ATR (wie c/d) | 726 | -11,26 % | -0,31 % | 43% | 0,85 | -23,2 % | -6,62 % | -4,64 % | 52 |
| Trader + Stop 6× ATR + max. 3 Tage (heute bei c/d) | 726 | -12,51 % | -0,34 % | 44% | 0,81 | -23,2 % | -7,87 % | -4,64 % | 21 |
| Trader + Stop 3× ATR (wie a/b) | 726 | -14,38 % | -0,40 % | 40% | 0,78 | -16,4 % | -9,07 % | -5,30 % | 33 |
| Trader + nachziehender Stop 6× ATR | 726 | -21,75 % | -0,60 % | 42% | 0,69 | -22,5 % | -17,01 % | -4,74 % | 25 |

## Einstieg wie b/d (mindestens 3 Trader halten dieselbe Position): 15 Einstiege

| Regel | Trades | Kontorendite (5 % Einsatz) | Ø pro Trade | Gewinner | Profit-Faktor | Schlechtester Trade | Hälfte 1 | Hälfte 2 | noch offen |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trader + Stop 6× ATR + max. 3 Tage (heute bei c/d) | 15 | +0,31 % | +0,41 % | 27% | 1,33 | -3,7 % | +0,11 % | +0,20 % | 0 |
| Trader + max. 3 Tage | 15 | +0,01 % | +0,02 % | 33% | 1,01 | -8,8 % | +0,11 % | -0,09 % | 0 |
| Nur Zeit: 3 Tage halten | 15 | -0,14 % | -0,18 % | 33% | 0,89 | -8,8 % | +0,07 % | -0,21 % | 1 |
| Trader + nachziehender Stop 6× ATR | 15 | -0,16 % | -0,22 % | 27% | 0,88 | -5,4 % | -0,04 % | -0,12 % | 3 |
| Trader + Stop 6× ATR (wie c/d) | 15 | -0,26 % | -0,34 % | 33% | 0,86 | -6,9 % | +0,28 % | -0,54 % | 6 |
| Nur Zeit: 4 Stunden halten | 15 | -0,26 % | -0,35 % | 27% | 0,36 | -3,7 % | -0,14 % | -0,12 % | 0 |
| Trader + nachziehender Stop 12× ATR | 15 | -0,26 % | -0,35 % | 33% | 0,86 | -6,9 % | +0,32 % | -0,58 % | 8 |
| Trader + max. 1 Tag | 15 | -0,28 % | -0,37 % | 20% | 0,59 | -3,3 % | -0,12 % | -0,16 % | 0 |
| Nur Zeit: 1 Tag halten | 15 | -0,28 % | -0,37 % | 20% | 0,59 | -3,3 % | -0,12 % | -0,16 % | 0 |
| Trader + Ziel 6× ATR | 15 | -0,33 % | -0,44 % | 53% | 0,81 | -9,6 % | +0,95 % | -1,27 % | 8 |
| Trader + Stop 3× ATR (wie a/b) | 15 | -0,41 % | -0,55 % | 20% | 0,74 | -5,7 % | -0,45 % | +0,04 % | 3 |
| Trader + Stop 12× ATR | 15 | -0,47 % | -0,62 % | 33% | 0,77 | -7,2 % | +0,28 % | -0,74 % | 9 |
| Wie die Trader (alle draussen), kein Stop | 15 | -0,74 % | -0,98 % | 33% | 0,68 | -9,6 % | +0,28 % | -1,01 % | 13 |
| Trader + Ziel 12× ATR | 15 | -0,80 % | -1,06 % | 47% | 0,61 | -9,6 % | +0,28 % | -1,07 % | 11 |
| Trader + Stop 20× ATR (nur Notfall) | 15 | -0,84 % | -1,12 % | 33% | 0,65 | -11,9 % | +0,28 % | -1,12 % | 11 |
| Wie die Trader (erster draussen), kein Stop | 15 | -1,42 % | -1,90 % | 13% | 0,19 | -9,6 % | +0,04 % | -1,46 % | 4 |

Übersprungen (Daten fehlten): 13 Einstiege.
