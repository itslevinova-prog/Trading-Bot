# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 10:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’640,37 USDT wert (-3,60 %, Kursstand 15.12.2026 10:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’289,75 USDT | 2,90 % | 6,49 Pp. | 208 | 282,64 USDT | 1,05× |
| a | normal | 8’887,10 USDT | -11,13 % | -7,53 Pp. | 136 | 287,64 USDT | -3,30× |
| a | aggressiv | 8’451,77 USDT | -15,48 % | -11,89 Pp. | 92 | 333,54 USDT | -4,41× |
| b | vorsichtig | 9’835,00 USDT | -1,65 % | 1,95 Pp. | 12 | 40,06 USDT | -3,82× |
| b | normal | 9’750,50 USDT | -2,49 % | 1,10 Pp. | 12 | 62,43 USDT | -3,89× |
| b | aggressiv | 9’495,69 USDT | -5,04 % | -1,45 Pp. | 10 | 102,35 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’085,41 USDT | 0,85 % | 8,12 Pp. | 172 | 138,56 USDT | 0,27× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’539,51 USDT | -4,60 % | 2,66 Pp. | 138 | 180,36 USDT | -3,02× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’235,58 USDT | -7,64 % | -0,38 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’133,14 USDT | 1,33 % | 8,60 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’285,40 USDT | 2,85 % | 10,12 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’725,29 USDT | 7,25 % | 14,52 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00784300 USDT (15.12.2026 10:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00800000 USDT (15.12.2026 10:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’377,44000000 USDT (15.12.2026 10:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74320000 USDT (15.12.2026 10:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 9’418,61290465. Letzter Kurs 0,10190000 USDT (15.12.2026 10:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54300000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 62,66071429 USDT, Menge 18,23895869. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00784300 USDT (15.12.2026 10:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00800000 USDT (15.12.2026 10:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’377,44000000 USDT (15.12.2026 10:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74320000 USDT (15.12.2026 10:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 16’316,04133051. Letzter Kurs 0,10190000 USDT (15.12.2026 10:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54300000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 62,66071429 USDT, Menge 19,60727294. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’377,44000000 USDT (15.12.2026 10:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74320000 USDT (15.12.2026 10:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 4’944,17028647. Letzter Kurs 0,10190000 USDT (15.12.2026 10:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’014,59000000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 62,75071429 USDT, Menge 17,42180851. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’014,59000000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 62,75071429 USDT, Menge 34,67683891. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’014,59000000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 07:06 UTC, Stop 62,75071429 USDT, Menge 66,13574265. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00784300 USDT (15.12.2026 10:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00800000 USDT (15.12.2026 10:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’377,44000000 USDT (15.12.2026 10:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74320000 USDT (15.12.2026 10:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10190000 USDT (15.12.2026 10:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54300000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00800000 USDT (15.12.2026 10:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’377,44000000 USDT (15.12.2026 10:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74320000 USDT (15.12.2026 10:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10190000 USDT (15.12.2026 10:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54300000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’377,44000000 USDT (15.12.2026 10:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74320000 USDT (15.12.2026 10:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10190000 USDT (15.12.2026 10:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54300000 USDT (15.12.2026 10:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’014,59000000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’014,59000000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’014,59000000 USDT (15.12.2026 10:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 60,35000000 USDT (15.12.2026 10:06 UTC).

## Letzte 15 Trades

- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 13,29576057, Einsatz 1’866,72 USDT, geplantes Verlustrisiko 49,61 USDT, Einstiegsgebühr 1,68 USDT.
  - Ausstieg 15.12.2026 08:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 120,61500000 USDT, Gebühr 1,44 USDT, Ergebnis vor Gebühren 263,06 USDT, nach Gebühren 259,93 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 26,38281531, Einsatz 3’704,15 USDT, geplantes Verlustrisiko 98,45 USDT, Einstiegsgebühr 3,33 USDT.
  - Ausstieg 15.12.2026 08:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 120,61500000 USDT, Gebühr 2,86 USDT, Ergebnis vor Gebühren 521,98 USDT, nach Gebühren 515,79 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 49,84755459, Einsatz 6’998,60 USDT, geplantes Verlustrisiko 186,01 USDT, Einstiegsgebühr 6,30 USDT.
  - Ausstieg 15.12.2026 08:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 120,61500000 USDT, Gebühr 5,41 USDT, Ergebnis vor Gebühren 986,23 USDT, nach Gebühren 974,52 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 15.12.2026 08:51 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,00000000, Hyperliquid-Kurs 59,90550000 USDT. Stop 65,58857143 USDT aus 3 × ATR (0,93142857), Menge 37,67904191, Einsatz 2’260,74 USDT, geplantes Verlustrisiko 215,30 USDT, Einstiegsgebühr 2,26 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 62,66071429 USDT aus 3 × ATR (0,90357143), Menge 18,23895869, Einsatz 1’093,43 USDT, geplantes Verlustrisiko 51,68 USDT, Einstiegsgebühr 1,09 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 62,66071429 USDT aus 3 × ATR (0,90357143), Menge 19,60727294, Einsatz 1’175,46 USDT, geplantes Verlustrisiko 55,55 USDT, Einstiegsgebühr 1,18 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 65,37142857 USDT aus 3 × ATR (0,90357143), Menge 9,11796215, Einsatz 546,62 USDT, geplantes Verlustrisiko 50,58 USDT, Einstiegsgebühr 0,55 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 65,37142857 USDT aus 3 × ATR (0,90357143), Menge 17,26894327, Einsatz 1’035,27 USDT, geplantes Verlustrisiko 95,79 USDT, Einstiegsgebühr 1,04 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 62,75071429 USDT aus 3 × ATR (0,90357143), Menge 17,42180851, Einsatz 1’046,01 USDT, geplantes Verlustrisiko 49,36 USDT, Einstiegsgebühr 1,05 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 62,75071429 USDT aus 3 × ATR (0,90357143), Menge 34,67683891, Einsatz 2’082,00 USDT, geplantes Verlustrisiko 98,26 USDT, Einstiegsgebühr 2,08 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 62,75071429 USDT aus 3 × ATR (0,90357143), Menge 66,13574265, Einsatz 3’970,79 USDT, geplantes Verlustrisiko 187,40 USDT, Einstiegsgebühr 3,97 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 65,46142857 USDT aus 3 × ATR (0,90357143), Menge 9,15794896, Einsatz 549,84 USDT, geplantes Verlustrisiko 50,80 USDT, Einstiegsgebühr 0,55 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 65,46142857 USDT aus 3 × ATR (0,90357143), Menge 18,63827703, Einsatz 1’119,04 USDT, geplantes Verlustrisiko 103,39 USDT, Einstiegsgebühr 1,12 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,56692857 USDT aus 3 × ATR (0,00864286), Menge 1’908,23226797, Einsatz 1’032,35 USDT, geplantes Verlustrisiko 51,59 USDT, Einstiegsgebühr 1,03 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,56692857 USDT aus 3 × ATR (0,00864286), Menge 3’305,33457727, Einsatz 1’788,19 USDT, geplantes Verlustrisiko 89,36 USDT, Einstiegsgebühr 1,79 USDT.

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
