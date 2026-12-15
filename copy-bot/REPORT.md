# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 13:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’814,41 USDT wert (-1,86 %, Kursstand 15.12.2026 13:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’149,99 USDT | 1,50 % | 3,36 Pp. | 211 | 289,11 USDT | 0,77× |
| a | normal | 8’715,37 USDT | -12,85 % | -10,99 Pp. | 139 | 293,66 USDT | -3,68× |
| a | aggressiv | 8’326,73 USDT | -16,73 % | -14,88 Pp. | 93 | 334,48 USDT | -4,49× |
| b | vorsichtig | 9’764,64 USDT | -2,35 % | -0,50 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’610,73 USDT | -3,89 % | -2,04 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’227,43 USDT | -7,73 % | -5,87 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’035,03 USDT | 0,35 % | 5,95 Pp. | 173 | 140,92 USDT | 0,71× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’443,68 USDT | -5,56 % | 0,03 Pp. | 138 | 182,85 USDT | -3,02× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’099,38 USDT | -9,01 % | -3,41 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’103,12 USDT | 1,03 % | 6,63 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’224,78 USDT | 2,25 % | 7,84 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’607,39 USDT | 6,07 % | 11,67 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00778000 USDT (15.12.2026 13:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’399,40000000 USDT (15.12.2026 13:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,75630000 USDT (15.12.2026 13:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,55000000 USDT (15.12.2026 13:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00236400 USDT (15.12.2026 13:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04494000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:26 UTC, Stop 47’556,76928571 USDT, Menge 0,02758707. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12230000 USDT (15.12.2026 13:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00778000 USDT (15.12.2026 13:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’399,40000000 USDT (15.12.2026 13:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,75630000 USDT (15.12.2026 13:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,55000000 USDT (15.12.2026 13:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00236400 USDT (15.12.2026 13:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04494000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:26 UTC, Stop 47’556,76928571 USDT, Menge 0,04291830. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12230000 USDT (15.12.2026 13:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’399,40000000 USDT (15.12.2026 13:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,75630000 USDT (15.12.2026 13:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04494000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:26 UTC, Stop 47’556,76928571 USDT, Menge 0,00020699. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12230000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00778000 USDT (15.12.2026 13:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’399,40000000 USDT (15.12.2026 13:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,75630000 USDT (15.12.2026 13:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10320000 USDT (15.12.2026 13:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,55000000 USDT (15.12.2026 13:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,19000000 USDT (15.12.2026 13:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00236400 USDT (15.12.2026 13:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04494000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:26 UTC, Stop 49’300,83857143 USDT, Menge 0,01398821. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12230000 USDT (15.12.2026 13:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00778000 USDT (15.12.2026 13:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’399,40000000 USDT (15.12.2026 13:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,75630000 USDT (15.12.2026 13:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10320000 USDT (15.12.2026 13:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,55000000 USDT (15.12.2026 13:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,19000000 USDT (15.12.2026 13:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00236400 USDT (15.12.2026 13:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04494000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:26 UTC, Stop 49’300,83857143 USDT, Menge 0,02629608. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12230000 USDT (15.12.2026 13:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’399,40000000 USDT (15.12.2026 13:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,75630000 USDT (15.12.2026 13:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10320000 USDT (15.12.2026 13:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,55000000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,19000000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,19000000 USDT (15.12.2026 13:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’827,28000000 USDT (15.12.2026 13:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,19000000 USDT (15.12.2026 13:36 UTC).

## Letzte 15 Trades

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
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 62,66071429 USDT aus 3 × ATR (0,90357143), Menge 19,60727294, Einsatz 1’175,46 USDT, geplantes Verlustrisiko 55,55 USDT, Einstiegsgebühr 1,18 USDT.
  - Ausstieg 15.12.2026 12:56 UTC. Stop erreicht. Kurs 62,88000000 USDT, Gebühr 1,23 USDT, Ergebnis vor Gebühren -57,45 USDT, nach Gebühren -59,86 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 62,75071429 USDT aus 3 × ATR (0,90357143), Menge 17,42180851, Einsatz 1’046,01 USDT, geplantes Verlustrisiko 49,36 USDT, Einstiegsgebühr 1,05 USDT.
  - Ausstieg 15.12.2026 12:56 UTC. Stop erreicht. Kurs 62,88000000 USDT, Gebühr 1,10 USDT, Ergebnis vor Gebühren -49,48 USDT, nach Gebühren -51,62 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 62,75071429 USDT aus 3 × ATR (0,90357143), Menge 34,67683891, Einsatz 2’082,00 USDT, geplantes Verlustrisiko 98,26 USDT, Einstiegsgebühr 2,08 USDT.
  - Ausstieg 15.12.2026 12:56 UTC. Stop erreicht. Kurs 62,88000000 USDT, Gebühr 2,18 USDT, Ergebnis vor Gebühren -98,48 USDT, nach Gebühren -102,74 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 62,75071429 USDT aus 3 × ATR (0,90357143), Menge 66,13574265, Einsatz 3’970,79 USDT, geplantes Verlustrisiko 187,40 USDT, Einstiegsgebühr 3,97 USDT.
  - Ausstieg 15.12.2026 12:56 UTC. Stop erreicht. Kurs 62,88000000 USDT, Gebühr 4,16 USDT, Ergebnis vor Gebühren -187,83 USDT, nach Gebühren -195,95 USDT.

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
