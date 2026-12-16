# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 12:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’473,39 USDT wert (-5,27 %, Kursstand 16.12.2026 12:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’258,99 USDT | 2,59 % | 7,86 Pp. | 325 | 347,02 USDT | 1,02× |
| a | normal | 8’852,05 USDT | -11,48 % | -6,21 Pp. | 232 | 344,78 USDT | -3,07× |
| a | aggressiv | 8’548,49 USDT | -14,52 % | -9,25 Pp. | 105 | 335,72 USDT | -4,47× |
| b | vorsichtig | 9’813,99 USDT | -1,86 % | 3,41 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’708,42 USDT | -2,92 % | 2,35 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’417,05 USDT | -5,83 % | -0,56 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’931,57 USDT | -0,68 % | 8,19 Pp. | 408 | 297,43 USDT | 0,46× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’555,07 USDT | -4,45 % | 4,43 Pp. | 240 | 216,07 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’309,10 USDT | -6,91 % | 1,97 Pp. | 121 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’116,20 USDT | 1,16 % | 10,04 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’250,46 USDT | 2,50 % | 11,38 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’650,19 USDT | 6,50 % | 15,38 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’374,94000000 USDT (16.12.2026 12:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73470000 USDT (16.12.2026 12:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53800000 USDT (16.12.2026 12:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231900 USDT (16.12.2026 12:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04101000 USDT (16.12.2026 12:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12000000 USDT (16.12.2026 12:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09900000 USDT (16.12.2026 12:46 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 262,34485766. Letzter Kurs 1,80100000 USDT (16.12.2026 12:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 13’048,20799761. Letzter Kurs 0,06920000 USDT (16.12.2026 12:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 5,45165802. Letzter Kurs 85,49000000 USDT (16.12.2026 12:46 UTC).
- **ICP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 1,44114286 USDT, Menge 0,00000000. Letzter Kurs 1,38400000 USDT (16.12.2026 12:46 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 49,01308876. Letzter Kurs 0,01237000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 45’841,22500000 USDT, Menge 0,00000000. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’128,27839171. Letzter Kurs 0,00186900 USDT (16.12.2026 12:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’374,94000000 USDT (16.12.2026 12:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73470000 USDT (16.12.2026 12:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53800000 USDT (16.12.2026 12:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231900 USDT (16.12.2026 12:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04101000 USDT (16.12.2026 12:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12000000 USDT (16.12.2026 12:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09900000 USDT (16.12.2026 12:46 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 194,36723783. Letzter Kurs 1,80100000 USDT (16.12.2026 12:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 22’946,84580450. Letzter Kurs 0,06920000 USDT (16.12.2026 12:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 0,14085942. Letzter Kurs 85,49000000 USDT (16.12.2026 12:46 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 58,95052471. Letzter Kurs 0,01237000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 45’841,22500000 USDT, Menge 0,00000000. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’337,00929602. Letzter Kurs 0,00186900 USDT (16.12.2026 12:46 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 5,39157143 USDT, Menge 0,00000000. Letzter Kurs 5,58400000 USDT (16.12.2026 12:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’374,94000000 USDT (16.12.2026 12:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73470000 USDT (16.12.2026 12:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04101000 USDT (16.12.2026 12:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12000000 USDT (16.12.2026 12:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09900000 USDT (16.12.2026 12:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 762,22205843. Letzter Kurs 0,06920000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’374,94000000 USDT (16.12.2026 12:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73470000 USDT (16.12.2026 12:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10030000 USDT (16.12.2026 12:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53800000 USDT (16.12.2026 12:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,58000000 USDT (16.12.2026 12:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231900 USDT (16.12.2026 12:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04101000 USDT (16.12.2026 12:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12000000 USDT (16.12.2026 12:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09900000 USDT (16.12.2026 12:46 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 392,29564538. Letzter Kurs 1,80100000 USDT (16.12.2026 12:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 8’285,76408360. Letzter Kurs 0,06920000 USDT (16.12.2026 12:46 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06160000 USDT (16.12.2026 12:46 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09290000 USDT (16.12.2026 12:46 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,05497143 USDT, Menge 7’586,37024669. Letzter Kurs 0,04840000 USDT (16.12.2026 12:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06680000 USDT (16.12.2026 12:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 8,05528120. Letzter Kurs 85,49000000 USDT (16.12.2026 12:46 UTC).
- **ICP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 1,50028571 USDT, Menge 103,20009379. Letzter Kurs 1,38400000 USDT (16.12.2026 12:46 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,00371286 USDT, Menge 64’007,67685097. Letzter Kurs 0,00445000 USDT (16.12.2026 12:46 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01107000 USDT (16.12.2026 12:46 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 45’498,11690647. Letzter Kurs 0,01237000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 47’440,27000000 USDT, Menge 0,00167542. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 3’113,71424251. Letzter Kurs 0,00186900 USDT (16.12.2026 12:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’374,94000000 USDT (16.12.2026 12:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73470000 USDT (16.12.2026 12:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10030000 USDT (16.12.2026 12:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53800000 USDT (16.12.2026 12:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,58000000 USDT (16.12.2026 12:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231900 USDT (16.12.2026 12:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04101000 USDT (16.12.2026 12:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12000000 USDT (16.12.2026 12:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09900000 USDT (16.12.2026 12:46 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 186,48629407. Letzter Kurs 1,80100000 USDT (16.12.2026 12:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 12’126,03595605. Letzter Kurs 0,06920000 USDT (16.12.2026 12:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06680000 USDT (16.12.2026 12:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 0,15235160. Letzter Kurs 85,49000000 USDT (16.12.2026 12:46 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 21,21471281. Letzter Kurs 0,01237000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 47’440,27000000 USDT, Menge 0,00000000. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 2’370,17490972. Letzter Kurs 0,00186900 USDT (16.12.2026 12:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’374,94000000 USDT (16.12.2026 12:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73470000 USDT (16.12.2026 12:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10030000 USDT (16.12.2026 12:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53800000 USDT (16.12.2026 12:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 24,03345229. Letzter Kurs 0,06920000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,58000000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,58000000 USDT (16.12.2026 12:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’234,93000000 USDT (16.12.2026 12:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,58000000 USDT (16.12.2026 12:46 UTC).

## Letzte 15 Trades

- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 12:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186900, Hyperliquid-Kurs 0,00186600 USDT. Stop 0,00180471 USDT aus 3 × ATR (0,00002143), Menge 1’128,27839171, Einsatz 2,11 USDT, geplantes Verlustrisiko 0,08 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 12:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186900, Hyperliquid-Kurs 0,00186600 USDT. Stop 0,00180471 USDT aus 3 × ATR (0,00002143), Menge 1’337,00929602, Einsatz 2,50 USDT, geplantes Verlustrisiko 0,09 USDT, Einstiegsgebühr 0,00 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 12:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,58400000, Hyperliquid-Kurs 5,57930000 USDT. Stop 5,39157143 USDT aus 3 × ATR (0,06414286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186900, Hyperliquid-Kurs 0,00186600 USDT. Stop 0,00174043 USDT aus 3 × ATR (0,00002143), Menge 3’113,71424251, Einsatz 5,82 USDT, geplantes Verlustrisiko 0,41 USDT, Einstiegsgebühr 0,01 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 12:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186900, Hyperliquid-Kurs 0,00186600 USDT. Stop 0,00174043 USDT aus 3 × ATR (0,00002143), Menge 2’370,17490972, Einsatz 4,43 USDT, geplantes Verlustrisiko 0,31 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00193057 USDT aus 3 × ATR (0,00002186), Menge 275,85381429, Einsatz 0,51 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186900 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 11:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,63700000, Hyperliquid-Kurs 5,63460000 USDT. Stop 5,82192857 USDT aus 3 × ATR (0,06164286), Menge 0,58729881, Einsatz 3,31 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,58400000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00193057 USDT aus 3 × ATR (0,00002186), Menge 1’767,63411134, Einsatz 3,30 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186900 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 11:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,63700000, Hyperliquid-Kurs 5,63460000 USDT. Stop 5,82192857 USDT aus 3 × ATR (0,06164286), Menge 0,59115281, Einsatz 3,33 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,58400000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00199614 USDT aus 3 × ATR (0,00002186), Menge 180’339,65870170, Einsatz 336,33 USDT, geplantes Verlustrisiko 24,35 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186900 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -0,72 USDT, nach Gebühren -1,39 USDT.
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,78500000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 13,04357143 USDT aus 3 × ATR (0,12357143), Menge 21,62808787, Einsatz 298,14 USDT, geplantes Verlustrisiko 16,30 USDT, Einstiegsgebühr 0,13 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,82250000 USDT, Gebühr 0,13 USDT, Ergebnis vor Gebühren 0,81 USDT, nach Gebühren 0,54 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00199614 USDT aus 3 × ATR (0,00002186), Menge 503,95910123, Einsatz 0,94 USDT, geplantes Verlustrisiko 0,07 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186900 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,63700000, Hyperliquid-Kurs 5,63460000 USDT. Stop 6,00685714 USDT aus 3 × ATR (0,06164286), Menge 0,33159053, Einsatz 1,87 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,58400000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01234000, Hyperliquid-Kurs 0,01234200 USDT. Stop 0,01180643 USDT aus 3 × ATR (0,00017786), Menge 49,01308876, Einsatz 0,60 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 44’242,18000000, Hyperliquid-Kurs 44’218,50000000 USDT. Stop 45’841,22500000 USDT aus 3 × ATR (533,01500000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-16 (UTC).

- `0x94fe35…eb38` · Kontowert 168’928,69 USD · Monatsrendite 52,80 % · Schwankung 0,01 % · 109 Trades in 30 Tagen
- `0xd7fc41…1f1d` · Kontowert 458’643,79 USD · Monatsrendite 0,64 % · Schwankung 0,00 % · 61 Trades in 30 Tagen
- `0x135442…117c` · Kontowert 110’038,70 USD · Monatsrendite 1,60 % · Schwankung 0,05 % · 97 Trades in 30 Tagen
- `0x7a1042…4481` · Kontowert 379’767,37 USD · Monatsrendite 19,90 % · Schwankung 1,23 % · 674 Trades in 30 Tagen
- `0xefd5b7…f140` · Kontowert 1’083’478,07 USD · Monatsrendite 11,09 % · Schwankung 1,19 % · 77 Trades in 30 Tagen
- `0xae4dfc…0db9` · Kontowert 1’117’521,94 USD · Monatsrendite 10,29 % · Schwankung 1,21 % · 898 Trades in 30 Tagen
- `0x3fa3ab…5b92` · Kontowert 200’271,02 USD · Monatsrendite 0,15 % · Schwankung 0,02 % · 93 Trades in 30 Tagen
- `0xc916ba…1954` · Kontowert 1’449’781,77 USD · Monatsrendite 2,44 % · Schwankung 0,34 % · 53 Trades in 30 Tagen
- `0x18f857…b1df` · Kontowert 491’179,18 USD · Monatsrendite 4,86 % · Schwankung 0,87 % · 81 Trades in 30 Tagen
- `0x701919…bd36` · Kontowert 867’123,64 USD · Monatsrendite 6,07 % · Schwankung 1,20 % · 1668 Trades in 30 Tagen
