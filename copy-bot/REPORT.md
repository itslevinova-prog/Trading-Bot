# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 13:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’423,17 USDT wert (-5,77 %, Kursstand 16.12.2026 13:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’269,28 USDT | 2,69 % | 8,46 Pp. | 328 | 347,97 USDT | 1,02× |
| a | normal | 8’873,73 USDT | -11,26 % | -5,49 Pp. | 234 | 345,49 USDT | -3,06× |
| a | aggressiv | 8’560,62 USDT | -14,39 % | -8,63 Pp. | 105 | 335,72 USDT | -4,47× |
| b | vorsichtig | 9’821,26 USDT | -1,79 % | 3,98 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’722,81 USDT | -2,77 % | 3,00 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’444,97 USDT | -5,55 % | 0,22 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’939,23 USDT | -0,61 % | 8,75 Pp. | 414 | 300,57 USDT | 0,47× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’566,03 USDT | -4,34 % | 5,02 Pp. | 242 | 216,75 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’306,34 USDT | -6,94 % | 2,42 Pp. | 121 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’124,39 USDT | 1,24 % | 10,60 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’267,01 USDT | 2,67 % | 12,03 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’682,29 USDT | 6,82 % | 16,18 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’374,77000000 USDT (16.12.2026 13:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73360000 USDT (16.12.2026 13:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53600000 USDT (16.12.2026 13:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00232000 USDT (16.12.2026 13:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04050000 USDT (16.12.2026 13:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11970000 USDT (16.12.2026 13:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09970000 USDT (16.12.2026 13:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 13’048,20799761. Letzter Kurs 0,06900000 USDT (16.12.2026 13:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 5,45165802. Letzter Kurs 85,59000000 USDT (16.12.2026 13:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 49,01308876. Letzter Kurs 0,01234000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 45’841,22500000 USDT, Menge 0,00000000. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’128,27839171. Letzter Kurs 0,00187500 USDT (16.12.2026 13:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 0,73400000 USDT, Menge 670,13910524. Letzter Kurs 0,70600000 USDT (16.12.2026 13:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’374,77000000 USDT (16.12.2026 13:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73360000 USDT (16.12.2026 13:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53600000 USDT (16.12.2026 13:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00232000 USDT (16.12.2026 13:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04050000 USDT (16.12.2026 13:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11970000 USDT (16.12.2026 13:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09970000 USDT (16.12.2026 13:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 22’946,84580450. Letzter Kurs 0,06900000 USDT (16.12.2026 13:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 0,14085942. Letzter Kurs 85,59000000 USDT (16.12.2026 13:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 58,95052471. Letzter Kurs 0,01234000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 45’841,22500000 USDT, Menge 0,00000000. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’337,00929602. Letzter Kurs 0,00187500 USDT (16.12.2026 13:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 5,39157143 USDT, Menge 0,00000000. Letzter Kurs 5,58800000 USDT (16.12.2026 13:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:56 UTC, Stop 0,73400000 USDT, Menge 503,00441233. Letzter Kurs 0,70600000 USDT (16.12.2026 13:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’374,77000000 USDT (16.12.2026 13:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73360000 USDT (16.12.2026 13:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04050000 USDT (16.12.2026 13:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11970000 USDT (16.12.2026 13:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09970000 USDT (16.12.2026 13:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 762,22205843. Letzter Kurs 0,06900000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’374,77000000 USDT (16.12.2026 13:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73360000 USDT (16.12.2026 13:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10090000 USDT (16.12.2026 13:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53600000 USDT (16.12.2026 13:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,10000000 USDT (16.12.2026 13:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00232000 USDT (16.12.2026 13:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04050000 USDT (16.12.2026 13:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11970000 USDT (16.12.2026 13:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09970000 USDT (16.12.2026 13:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 8’285,76408360. Letzter Kurs 0,06900000 USDT (16.12.2026 13:11 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06170000 USDT (16.12.2026 13:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09280000 USDT (16.12.2026 13:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06690000 USDT (16.12.2026 13:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 8,05528120. Letzter Kurs 85,59000000 USDT (16.12.2026 13:11 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,00371286 USDT, Menge 64’007,67685097. Letzter Kurs 0,00445000 USDT (16.12.2026 13:11 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01109000 USDT (16.12.2026 13:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 45’498,11690647. Letzter Kurs 0,01234000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 47’440,27000000 USDT, Menge 0,00167542. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 3’113,71424251. Letzter Kurs 0,00187500 USDT (16.12.2026 13:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 0,76100000 USDT, Menge 895,02050495. Letzter Kurs 0,70600000 USDT (16.12.2026 13:11 UTC).
- **GRASS (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 0,26174429 USDT, Menge 248,91700569. Letzter Kurs 0,28426000 USDT (16.12.2026 13:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:01 UTC, Stop 0,05480000 USDT, Menge 2’876,80793299. Letzter Kurs 0,04830000 USDT (16.12.2026 13:11 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:06 UTC, Stop 0,96928571 USDT, Menge 408,85542401. Letzter Kurs 0,90700000 USDT (16.12.2026 13:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04586000 USDT (16.12.2026 13:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’374,77000000 USDT (16.12.2026 13:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73360000 USDT (16.12.2026 13:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10090000 USDT (16.12.2026 13:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53600000 USDT (16.12.2026 13:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,10000000 USDT (16.12.2026 13:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00232000 USDT (16.12.2026 13:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04050000 USDT (16.12.2026 13:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11970000 USDT (16.12.2026 13:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09970000 USDT (16.12.2026 13:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 12’126,03595605. Letzter Kurs 0,06900000 USDT (16.12.2026 13:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06690000 USDT (16.12.2026 13:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 0,15235160. Letzter Kurs 85,59000000 USDT (16.12.2026 13:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 21,21471281. Letzter Kurs 0,01234000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 47’440,27000000 USDT, Menge 0,00000000. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 2’370,17490972. Letzter Kurs 0,00187500 USDT (16.12.2026 13:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:56 UTC, Stop 0,76100000 USDT, Menge 473,60892388. Letzter Kurs 0,70600000 USDT (16.12.2026 13:11 UTC).
- **GRASS (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 12:56 UTC, Stop 0,26174429 USDT, Menge 0,00000000. Letzter Kurs 0,28426000 USDT (16.12.2026 13:11 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 13:06 UTC, Stop 0,96928571 USDT, Menge 2,34341249. Letzter Kurs 0,90700000 USDT (16.12.2026 13:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04586000 USDT (16.12.2026 13:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’374,77000000 USDT (16.12.2026 13:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73360000 USDT (16.12.2026 13:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10090000 USDT (16.12.2026 13:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53600000 USDT (16.12.2026 13:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 24,03345229. Letzter Kurs 0,06900000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,10000000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,10000000 USDT (16.12.2026 13:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’000,41000000 USDT (16.12.2026 13:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,10000000 USDT (16.12.2026 13:11 UTC).

## Letzte 15 Trades

- **JUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,18130000, Hyperliquid-Kurs 0,18104500 USDT. Stop 0,19578571 USDT aus 3 × ATR (0,00241429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,18180000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,74900000, Hyperliquid-Kurs 4,74865000 USDT. Stop 4,40057143 USDT aus 3 × ATR (0,05807143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,73800000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 13:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04586000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04109386 USDT aus 3 × ATR (0,00079436), Menge 140,91249783, Einsatz 6,46 USDT, geplantes Verlustrisiko 0,68 USDT, Einstiegsgebühr 0,00 USDT.
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 16.12.2026 13:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04586000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04109386 USDT aus 3 × ATR (0,00079436), Menge 69,85211788, Einsatz 3,20 USDT, geplantes Verlustrisiko 0,34 USDT, Einstiegsgebühr 0,00 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 12:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12118000 USDT. Stop 0,11641429 USDT aus 3 × ATR (0,00162857), Menge 2,12992208, Einsatz 0,26 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12170000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 12:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12118000 USDT. Stop 0,11641429 USDT aus 3 × ATR (0,00162857), Menge 1,56417946, Einsatz 0,19 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12170000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12118000 USDT. Stop 0,11152857 USDT aus 3 × ATR (0,00162857), Menge 3’044,47998163, Einsatz 369,30 USDT, geplantes Verlustrisiko 30,46 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 16.12.2026 13:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12170000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren 1,22 USDT, nach Gebühren 0,48 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 12:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12118000 USDT. Stop 0,11152857 USDT aus 3 × ATR (0,00162857), Menge 24,63109185, Einsatz 2,99 USDT, geplantes Verlustrisiko 0,25 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12170000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 13:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90800000, Hyperliquid-Kurs 0,90580000 USDT. Stop 0,96928571 USDT aus 3 × ATR (0,01021429), Menge 408,85542401, Einsatz 371,24 USDT, geplantes Verlustrisiko 25,82 USDT, Einstiegsgebühr 0,37 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 13:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90800000, Hyperliquid-Kurs 0,90580000 USDT. Stop 0,96928571 USDT aus 3 × ATR (0,01021429), Menge 2,34341249, Einsatz 2,13 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
- **ICP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 12:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,38200000, Hyperliquid-Kurs 1,38150000 USDT. Stop 1,44114286 USDT aus 3 × ATR (0,01971429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,38400000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ICP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,38200000, Hyperliquid-Kurs 1,38150000 USDT. Stop 1,50028571 USDT aus 3 × ATR (0,01971429), Menge 103,20009379, Einsatz 142,62 USDT, geplantes Verlustrisiko 12,50 USDT, Einstiegsgebühr 0,14 USDT.
  - Ausstieg 16.12.2026 13:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,38400000 USDT, Gebühr 0,14 USDT, Ergebnis vor Gebühren -0,21 USDT, nach Gebühren -0,49 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 13:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04808000 USDT. Stop 0,05480000 USDT aus 3 × ATR (0,00110000), Menge 2’876,80793299, Einsatz 138,66 USDT, geplantes Verlustrisiko 19,28 USDT, Einstiegsgebühr 0,14 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,85950000 USDT aus 3 × ATR (0,02050000), Menge 262,34485766, Einsatz 471,70 USDT, geplantes Verlustrisiko 17,09 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 16.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80000000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren -0,52 USDT, nach Gebühren -1,47 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,85950000 USDT aus 3 × ATR (0,02050000), Menge 194,36723783, Einsatz 349,47 USDT, geplantes Verlustrisiko 12,66 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80000000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren -0,39 USDT, nach Gebühren -1,09 USDT.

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
