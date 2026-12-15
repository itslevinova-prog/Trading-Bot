# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 18:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’753,46 USDT wert (-2,47 %, Kursstand 15.12.2026 18:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’166,94 USDT | 1,67 % | 4,13 Pp. | 212 | 289,41 USDT | 1,28× |
| a | normal | 8’740,54 USDT | -12,59 % | -10,13 Pp. | 140 | 293,69 USDT | -3,62× |
| a | aggressiv | 8’297,08 USDT | -17,03 % | -14,56 Pp. | 93 | 334,48 USDT | -4,49× |
| b | vorsichtig | 9’773,46 USDT | -2,27 % | 0,20 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’628,19 USDT | -3,72 % | -1,25 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’261,32 USDT | -7,39 % | -4,92 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’043,20 USDT | 0,43 % | 6,61 Pp. | 174 | 141,07 USDT | 1,24× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’458,94 USDT | -5,41 % | 0,77 Pp. | 139 | 183,14 USDT | -2,22× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’111,85 USDT | -8,88 % | -2,70 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’094,91 USDT | 0,95 % | 7,13 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’207,90 USDT | 2,08 % | 8,26 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’571,65 USDT | 5,72 % | 11,90 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’414,22000000 USDT (15.12.2026 18:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,75780000 USDT (15.12.2026 18:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54600000 USDT (15.12.2026 18:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00232900 USDT (15.12.2026 18:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04410000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:26 UTC, Stop 47’556,76928571 USDT, Menge 0,02758707. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12230000 USDT (15.12.2026 18:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’414,22000000 USDT (15.12.2026 18:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,75780000 USDT (15.12.2026 18:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54600000 USDT (15.12.2026 18:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00232900 USDT (15.12.2026 18:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04410000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:26 UTC, Stop 47’556,76928571 USDT, Menge 0,04291830. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12230000 USDT (15.12.2026 18:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’414,22000000 USDT (15.12.2026 18:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,75780000 USDT (15.12.2026 18:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04410000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:26 UTC, Stop 47’556,76928571 USDT, Menge 0,00020699. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12230000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’414,22000000 USDT (15.12.2026 18:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,75780000 USDT (15.12.2026 18:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10040000 USDT (15.12.2026 18:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54600000 USDT (15.12.2026 18:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,59000000 USDT (15.12.2026 18:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00232900 USDT (15.12.2026 18:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04410000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:26 UTC, Stop 49’300,83857143 USDT, Menge 0,01398821. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12230000 USDT (15.12.2026 18:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’414,22000000 USDT (15.12.2026 18:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,75780000 USDT (15.12.2026 18:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10040000 USDT (15.12.2026 18:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54600000 USDT (15.12.2026 18:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,59000000 USDT (15.12.2026 18:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00232900 USDT (15.12.2026 18:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04410000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:26 UTC, Stop 49’300,83857143 USDT, Menge 0,02629608. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12230000 USDT (15.12.2026 18:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’414,22000000 USDT (15.12.2026 18:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,75780000 USDT (15.12.2026 18:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10040000 USDT (15.12.2026 18:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54600000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,59000000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,59000000 USDT (15.12.2026 18:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’542,69000000 USDT (15.12.2026 18:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,59000000 USDT (15.12.2026 18:11 UTC).

## Letzte 15 Trades

- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01268643 USDT aus 3 × ATR (0,00042214), Menge 38’709,40581924, Einsatz 442,06 USDT, geplantes Verlustrisiko 49,96 USDT, Einstiegsgebühr 0,44 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren 143,22 USDT, nach Gebühren 142,48 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01268643 USDT aus 3 × ATR (0,00042214), Menge 3’992,82982360, Einsatz 45,60 USDT, geplantes Verlustrisiko 5,15 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren 14,77 USDT, nach Gebühren 14,70 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01395286 USDT aus 3 × ATR (0,00042214), Menge 19’548,35461479, Einsatz 223,24 USDT, geplantes Verlustrisiko 50,01 USDT, Einstiegsgebühr 0,22 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren 72,33 USDT, nach Gebühren 71,95 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01395286 USDT aus 3 × ATR (0,00042214), Menge 37’042,74859219, Einsatz 423,03 USDT, geplantes Verlustrisiko 94,76 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren 137,06 USDT, nach Gebühren 136,35 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (0,00121429), Menge 13’044,62511696, Einsatz 1’595,36 USDT, geplantes Verlustrisiko 50,76 USDT, Einstiegsgebühr 1,60 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (0,00121429), Menge 40,30207650, Einsatz 4,93 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (0,00121429), Menge 11,05225528, Einsatz 1,35 USDT, geplantes Verlustrisiko 0,04 USDT, Einstiegsgebühr 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12958571 USDT aus 3 × ATR (0,00121429), Menge 6’657,19098557, Einsatz 814,17 USDT, geplantes Verlustrisiko 50,18 USDT, Einstiegsgebühr 0,81 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12958571 USDT aus 3 × ATR (0,00121429), Menge 403,77384891, Einsatz 49,38 USDT, geplantes Verlustrisiko 3,04 USDT, Einstiegsgebühr 0,05 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 47’556,76928571 USDT aus 3 × ATR (581,35642857), Menge 0,02758707, Einsatz 1’263,84 USDT, geplantes Verlustrisiko 50,69 USDT, Einstiegsgebühr 1,26 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 47’556,76928571 USDT aus 3 × ATR (581,35642857), Menge 0,04291830, Einsatz 1’966,20 USDT, geplantes Verlustrisiko 78,86 USDT, Einstiegsgebühr 1,97 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 47’556,76928571 USDT aus 3 × ATR (581,35642857), Menge 0,00020699, Einsatz 9,48 USDT, geplantes Verlustrisiko 0,38 USDT, Einstiegsgebühr 0,01 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 49’300,83857143 USDT aus 3 × ATR (581,35642857), Menge 0,01398821, Einsatz 640,84 USDT, geplantes Verlustrisiko 50,12 USDT, Einstiegsgebühr 0,64 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 49’300,83857143 USDT aus 3 × ATR (581,35642857), Menge 0,02629608, Einsatz 1’204,69 USDT, geplantes Verlustrisiko 94,23 USDT, Einstiegsgebühr 1,20 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 62,66071429 USDT aus 3 × ATR (0,90357143), Menge 18,23895869, Einsatz 1’093,43 USDT, geplantes Verlustrisiko 51,68 USDT, Einstiegsgebühr 1,09 USDT.
  - Ausstieg 15.12.2026 12:56 UTC. Stop erreicht. Kurs 62,88000000 USDT, Gebühr 1,15 USDT, Ergebnis vor Gebühren -53,44 USDT, nach Gebühren -55,68 USDT.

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
