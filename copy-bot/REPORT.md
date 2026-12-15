# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 07:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’364,35 USDT wert (-6,36 %, Kursstand 15.12.2026 07:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’370,04 USDT | 3,70 % | 10,06 Pp. | 208 | 281,54 USDT | 1,05× |
| a | normal | 8’983,51 USDT | -10,16 % | -3,81 Pp. | 136 | 286,47 USDT | -3,30× |
| a | aggressiv | 8’552,74 USDT | -14,47 % | -8,12 Pp. | 92 | 333,54 USDT | -4,41× |
| b | vorsichtig | 9’881,39 USDT | -1,19 % | 5,17 Pp. | 12 | 39,01 USDT | -3,82× |
| b | normal | 9’842,40 USDT | -1,58 % | 4,78 Pp. | 12 | 60,35 USDT | -3,89× |
| b | aggressiv | 9’673,63 USDT | -3,26 % | 3,09 Pp. | 10 | 98,37 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’133,25 USDT | 1,33 % | 11,26 Pp. | 172 | 138,01 USDT | 0,27× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’611,88 USDT | -3,88 % | 6,04 Pp. | 138 | 179,32 USDT | -3,02× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’350,83 USDT | -6,49 % | 3,43 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’165,04 USDT | 1,65 % | 11,57 Pp. | 7 | 13,98 USDT | -10,44× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’349,19 USDT | 3,49 % | 13,42 Pp. | 7 | 26,83 USDT | -9,96× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’846,36 USDT | 8,46 % | 18,39 Pp. | 7 | 34,15 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00770700 USDT (15.12.2026 07:01 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00793000 USDT (15.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’357,75000000 USDT (15.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73490000 USDT (15.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 9’418,61290465. Letzter Kurs 0,10000000 USDT (15.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54100000 USDT (15.12.2026 07:01 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00770700 USDT (15.12.2026 07:01 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00793000 USDT (15.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’357,75000000 USDT (15.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73490000 USDT (15.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 16’316,04133051. Letzter Kurs 0,10000000 USDT (15.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54100000 USDT (15.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’357,75000000 USDT (15.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73490000 USDT (15.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 4’944,17028647. Letzter Kurs 0,10000000 USDT (15.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’725,78000000 USDT (15.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’725,78000000 USDT (15.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’725,78000000 USDT (15.12.2026 07:01 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00770700 USDT (15.12.2026 07:01 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00793000 USDT (15.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’357,75000000 USDT (15.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73490000 USDT (15.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10000000 USDT (15.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54100000 USDT (15.12.2026 07:01 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00793000 USDT (15.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’357,75000000 USDT (15.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73490000 USDT (15.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10000000 USDT (15.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54100000 USDT (15.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’357,75000000 USDT (15.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73490000 USDT (15.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10000000 USDT (15.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54100000 USDT (15.12.2026 07:01 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 120,15000000 USDT (15.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’725,78000000 USDT (15.12.2026 07:01 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 120,15000000 USDT (15.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’725,78000000 USDT (15.12.2026 07:01 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 120,15000000 USDT (15.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’725,78000000 USDT (15.12.2026 07:01 UTC).

## Letzte 15 Trades

- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,56692857 USDT aus 3 × ATR (0,00864286), Menge 1’908,23226797, Einsatz 1’032,35 USDT, geplantes Verlustrisiko 51,59 USDT, Einstiegsgebühr 1,03 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,56692857 USDT aus 3 × ATR (0,00864286), Menge 3’305,33457727, Einsatz 1’788,19 USDT, geplantes Verlustrisiko 89,36 USDT, Einstiegsgebühr 1,79 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,59285714 USDT aus 3 × ATR (0,00864286), Menge 952,92000469, Einsatz 515,53 USDT, geplantes Verlustrisiko 50,50 USDT, Einstiegsgebühr 0,52 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,59285714 USDT aus 3 × ATR (0,00864286), Menge 1’805,30373293, Einsatz 976,67 USDT, geplantes Verlustrisiko 95,66 USDT, Einstiegsgebühr 0,98 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,59285714 USDT aus 3 × ATR (0,00864286), Menge 1’473,78156017, Einsatz 797,32 USDT, geplantes Verlustrisiko 78,10 USDT, Einstiegsgebühr 0,80 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,10517143 USDT aus 3 × ATR (0,00175714), Menge 9’418,61290465, Einsatz 940,92 USDT, geplantes Verlustrisiko 51,58 USDT, Einstiegsgebühr 0,94 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,10517143 USDT aus 3 × ATR (0,00175714), Menge 16’316,04133051, Einsatz 1’629,97 USDT, geplantes Verlustrisiko 89,35 USDT, Einstiegsgebühr 1,63 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,10517143 USDT aus 3 × ATR (0,00175714), Menge 4’944,17028647, Einsatz 493,92 USDT, geplantes Verlustrisiko 27,08 USDT, Einstiegsgebühr 0,49 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,11044286 USDT aus 3 × ATR (0,00175714), Menge 4’695,42283868, Einsatz 469,07 USDT, geplantes Verlustrisiko 50,49 USDT, Einstiegsgebühr 0,47 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,11044286 USDT aus 3 × ATR (0,00175714), Menge 8’894,39495889, Einsatz 888,55 USDT, geplantes Verlustrisiko 95,64 USDT, Einstiegsgebühr 0,89 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,11044286 USDT aus 3 × ATR (0,00175714), Menge 17’234,09362474, Einsatz 1’721,69 USDT, geplantes Verlustrisiko 185,32 USDT, Einstiegsgebühr 1,72 USDT.
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 12.12.2026 02:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,21100000, Hyperliquid-Kurs 0,21049000 USDT. Stop 0,19814286 USDT aus 3 × ATR (0,00428571), Menge 3’572,59152186, Einsatz 753,82 USDT, geplantes Verlustrisiko 47,40 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 15.12.2026 02:06 UTC. Drei Tage Haltedauer erreicht. Kurs 0,21000000 USDT, Gebühr 0,75 USDT, Ergebnis vor Gebühren -3,57 USDT, nach Gebühren -5,08 USDT.
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 12.12.2026 02:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,21100000, Hyperliquid-Kurs 0,21049000 USDT. Stop 0,19814286 USDT aus 3 × ATR (0,00428571), Menge 2’959,62967231, Einsatz 624,48 USDT, geplantes Verlustrisiko 39,26 USDT, Einstiegsgebühr 0,62 USDT.
  - Ausstieg 15.12.2026 02:06 UTC. Drei Tage Haltedauer erreicht. Kurs 0,21000000 USDT, Gebühr 0,62 USDT, Ergebnis vor Gebühren -2,96 USDT, nach Gebühren -4,21 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (0,00775714), Menge 2’077,28503571, Einsatz 1’555,06 USDT, geplantes Verlustrisiko 51,50 USDT, Einstiegsgebühr 1,56 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (0,00775714), Menge 3’596,29532555, Einsatz 2’692,19 USDT, geplantes Verlustrisiko 89,16 USDT, Einstiegsgebühr 2,69 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-15 (UTC).

- `0x4ff65e…88d0` · Kontowert 434’057,91 USD · Monatsrendite 2,11 % · Schwankung 0,02 % · 61 Trades in 30 Tagen
- `0x8717fc…6a97` · Kontowert 2’381’288,32 USD · Monatsrendite 71,05 % · Schwankung 1,68 % · 1060 Trades in 30 Tagen
- `0x6a9c6c…4ebb` · Kontowert 755’687,16 USD · Monatsrendite 7,96 % · Schwankung 0,53 % · 910 Trades in 30 Tagen
- `0xa84b92…ce55` · Kontowert 391’098,44 USD · Monatsrendite 3,15 % · Schwankung 0,24 % · 462 Trades in 30 Tagen
- `0x8432d9…63ec` · Kontowert 152’686,55 USD · Monatsrendite 2,18 % · Schwankung 0,18 % · 674 Trades in 30 Tagen
- `0xfcbbdb…28a6` · Kontowert 234’068,49 USD · Monatsrendite 16,98 % · Schwankung 1,55 % · 62 Trades in 30 Tagen
- `0xfff1bb…bd13` · Kontowert 120’914,64 USD · Monatsrendite 47,24 % · Schwankung 4,79 % · 33 Trades in 30 Tagen
- `0xb7935b…993e` · Kontowert 258’178,16 USD · Monatsrendite 19,53 % · Schwankung 3,62 % · 32 Trades in 30 Tagen
- `0xc5069a…f14f` · Kontowert 101’893,07 USD · Monatsrendite 1,73 % · Schwankung 0,33 % · 1070 Trades in 30 Tagen
- `0xad4e80…67f5` · Kontowert 880’203,91 USD · Monatsrendite 3,92 % · Schwankung 0,78 % · 84 Trades in 30 Tagen
