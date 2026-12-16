# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 13:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’399,26 USDT wert (-6,01 %, Kursstand 16.12.2026 13:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’263,99 USDT | 2,64 % | 8,65 Pp. | 332 | 351,65 USDT | 0,99× |
| a | normal | 8’864,17 USDT | -11,36 % | -5,35 Pp. | 238 | 350,05 USDT | -3,06× |
| a | aggressiv | 8’560,19 USDT | -14,40 % | -8,39 Pp. | 106 | 335,83 USDT | -4,47× |
| b | vorsichtig | 9’824,72 USDT | -1,75 % | 4,25 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’729,66 USDT | -2,70 % | 3,30 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’458,27 USDT | -5,42 % | 0,59 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’943,30 USDT | -0,57 % | 9,02 Pp. | 421 | 304,51 USDT | 0,45× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’589,48 USDT | -4,11 % | 5,48 Pp. | 248 | 219,80 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’331,72 USDT | -6,68 % | 2,91 Pp. | 122 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’133,71 USDT | 1,34 % | 10,93 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’285,91 USDT | 2,86 % | 12,45 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’719,86 USDT | 7,20 % | 16,79 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’372,75000000 USDT (16.12.2026 13:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73410000 USDT (16.12.2026 13:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53600000 USDT (16.12.2026 13:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231700 USDT (16.12.2026 13:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04055000 USDT (16.12.2026 13:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11990000 USDT (16.12.2026 13:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09950000 USDT (16.12.2026 13:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 5,45165802. Letzter Kurs 85,64000000 USDT (16.12.2026 13:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 49,01308876. Letzter Kurs 0,01229000 USDT (16.12.2026 13:31 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’128,27839171. Letzter Kurs 0,00188000 USDT (16.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 13:31 UTC, Stop 0,68135714 USDT, Menge 1’931,96346340. Letzter Kurs 0,70600000 USDT (16.12.2026 13:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’372,75000000 USDT (16.12.2026 13:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73410000 USDT (16.12.2026 13:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53600000 USDT (16.12.2026 13:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231700 USDT (16.12.2026 13:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04055000 USDT (16.12.2026 13:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11990000 USDT (16.12.2026 13:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09950000 USDT (16.12.2026 13:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 0,14085942. Letzter Kurs 85,64000000 USDT (16.12.2026 13:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 58,95052471. Letzter Kurs 0,01229000 USDT (16.12.2026 13:31 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’337,00929602. Letzter Kurs 0,00188000 USDT (16.12.2026 13:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 5,39157143 USDT, Menge 0,00000000. Letzter Kurs 5,61400000 USDT (16.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 13:31 UTC, Stop 0,68135714 USDT, Menge 2’721,42586835. Letzter Kurs 0,70600000 USDT (16.12.2026 13:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’372,75000000 USDT (16.12.2026 13:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73410000 USDT (16.12.2026 13:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04055000 USDT (16.12.2026 13:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11990000 USDT (16.12.2026 13:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09950000 USDT (16.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 13:31 UTC, Stop 0,68135714 USDT, Menge 73,48288909. Letzter Kurs 0,70600000 USDT (16.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’888,76000000 USDT (16.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’888,76000000 USDT (16.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’888,76000000 USDT (16.12.2026 13:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’372,75000000 USDT (16.12.2026 13:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73410000 USDT (16.12.2026 13:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09960000 USDT (16.12.2026 13:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53600000 USDT (16.12.2026 13:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,28000000 USDT (16.12.2026 13:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231700 USDT (16.12.2026 13:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04055000 USDT (16.12.2026 13:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11990000 USDT (16.12.2026 13:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09950000 USDT (16.12.2026 13:31 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06180000 USDT (16.12.2026 13:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09290000 USDT (16.12.2026 13:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06710000 USDT (16.12.2026 13:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 8,05528120. Letzter Kurs 85,64000000 USDT (16.12.2026 13:31 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,00371286 USDT, Menge 64’007,67685097. Letzter Kurs 0,00444000 USDT (16.12.2026 13:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01109000 USDT (16.12.2026 13:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 45’498,11690647. Letzter Kurs 0,01229000 USDT (16.12.2026 13:31 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 3’113,71424251. Letzter Kurs 0,00188000 USDT (16.12.2026 13:31 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:06 UTC, Stop 0,96928571 USDT, Menge 408,85542401. Letzter Kurs 0,91100000 USDT (16.12.2026 13:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04520600 USDT (16.12.2026 13:31 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:21 UTC, Stop 0,34118571 USDT, Menge 680,39513041. Letzter Kurs 0,32130000 USDT (16.12.2026 13:31 UTC).
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:26 UTC, Stop 0,08206443 USDT, Menge 3’520,80817102. Letzter Kurs 0,07586100 USDT (16.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:31 UTC, Stop 0,65671429 USDT, Menge 981,69901443. Letzter Kurs 0,70600000 USDT (16.12.2026 13:31 UTC).
- **JUP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:31 UTC, Stop 0,16712857 USDT, Menge 1’713,22898684. Letzter Kurs 0,18170000 USDT (16.12.2026 13:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’372,75000000 USDT (16.12.2026 13:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73410000 USDT (16.12.2026 13:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09960000 USDT (16.12.2026 13:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53600000 USDT (16.12.2026 13:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,28000000 USDT (16.12.2026 13:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231700 USDT (16.12.2026 13:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04055000 USDT (16.12.2026 13:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11990000 USDT (16.12.2026 13:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09950000 USDT (16.12.2026 13:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06710000 USDT (16.12.2026 13:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 0,15235160. Letzter Kurs 85,64000000 USDT (16.12.2026 13:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 21,21471281. Letzter Kurs 0,01229000 USDT (16.12.2026 13:31 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 2’370,17490972. Letzter Kurs 0,00188000 USDT (16.12.2026 13:31 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 13:06 UTC, Stop 0,96928571 USDT, Menge 2,34341249. Letzter Kurs 0,91100000 USDT (16.12.2026 13:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04520600 USDT (16.12.2026 13:31 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 13:21 UTC, Stop 0,34118571 USDT, Menge 46,52896388. Letzter Kurs 0,32130000 USDT (16.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 13:31 UTC, Stop 0,65671429 USDT, Menge 1’658,57822909. Letzter Kurs 0,70600000 USDT (16.12.2026 13:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’372,75000000 USDT (16.12.2026 13:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73410000 USDT (16.12.2026 13:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09960000 USDT (16.12.2026 13:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53600000 USDT (16.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 13:31 UTC, Stop 0,65671429 USDT, Menge 2,31697245. Letzter Kurs 0,70600000 USDT (16.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’888,76000000 USDT (16.12.2026 13:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,28000000 USDT (16.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’888,76000000 USDT (16.12.2026 13:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,28000000 USDT (16.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’888,76000000 USDT (16.12.2026 13:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,28000000 USDT (16.12.2026 13:31 UTC).

## Letzte 15 Trades

- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06856700 USDT. Stop 0,07163571 USDT aus 3 × ATR (0,00097857), Menge 13’048,20799761, Einsatz 896,41 USDT, geplantes Verlustrisiko 40,14 USDT, Einstiegsgebühr 0,90 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06920000 USDT, Gebühr 0,90 USDT, Ergebnis vor Gebühren -6,52 USDT, nach Gebühren -8,32 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 44’242,18000000, Hyperliquid-Kurs 44’218,50000000 USDT. Stop 45’841,22500000 USDT aus 3 × ATR (533,01500000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 43’888,76000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04850000, Hyperliquid-Kurs 0,04836000 USDT. Stop 0,05180000 USDT aus 3 × ATR (0,00110000), Menge 9’705,71029344, Einsatz 470,73 USDT, geplantes Verlustrisiko 33,00 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04850000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,94 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06856700 USDT. Stop 0,07163571 USDT aus 3 × ATR (0,00097857), Menge 22’946,84580450, Einsatz 1’576,45 USDT, geplantes Verlustrisiko 70,59 USDT, Einstiegsgebühr 1,58 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06920000 USDT, Gebühr 1,59 USDT, Ergebnis vor Gebühren -11,47 USDT, nach Gebühren -14,64 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 44’242,18000000, Hyperliquid-Kurs 44’218,50000000 USDT. Stop 45’841,22500000 USDT aus 3 × ATR (533,01500000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 43’888,76000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04850000, Hyperliquid-Kurs 0,04836000 USDT. Stop 0,05180000 USDT aus 3 × ATR (0,00110000), Menge 7’190,64500426, Einsatz 348,75 USDT, geplantes Verlustrisiko 24,45 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04850000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,70 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06856700 USDT. Stop 0,07163571 USDT aus 3 × ATR (0,00097857), Menge 762,22205843, Einsatz 52,36 USDT, geplantes Verlustrisiko 2,34 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06920000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,38 USDT, nach Gebühren -0,49 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06856700 USDT. Stop 0,07457143 USDT aus 3 × ATR (0,00097857), Menge 8’285,76408360, Einsatz 569,23 USDT, geplantes Verlustrisiko 49,84 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06920000 USDT, Gebühr 0,57 USDT, Ergebnis vor Gebühren -4,14 USDT, nach Gebühren -5,29 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 44’242,18000000, Hyperliquid-Kurs 44’218,50000000 USDT. Stop 47’440,27000000 USDT aus 3 × ATR (533,01500000), Menge 0,00167542, Einsatz 74,12 USDT, geplantes Verlustrisiko 5,51 USDT, Einstiegsgebühr 0,07 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 43’888,76000000 USDT, Gebühr 0,07 USDT, Ergebnis vor Gebühren 0,59 USDT, nach Gebühren 0,44 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04850000, Hyperliquid-Kurs 0,04836000 USDT. Stop 0,05510000 USDT aus 3 × ATR (0,00110000), Menge 7’413,59867884, Einsatz 359,56 USDT, geplantes Verlustrisiko 49,70 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04850000 USDT, Gebühr 0,36 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,72 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06856700 USDT. Stop 0,07457143 USDT aus 3 × ATR (0,00097857), Menge 12’126,03595605, Einsatz 833,06 USDT, geplantes Verlustrisiko 72,93 USDT, Einstiegsgebühr 0,83 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06920000 USDT, Gebühr 0,84 USDT, Ergebnis vor Gebühren -6,06 USDT, nach Gebühren -7,74 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 44’242,18000000, Hyperliquid-Kurs 44’218,50000000 USDT. Stop 47’440,27000000 USDT aus 3 × ATR (533,01500000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 43’888,76000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04850000, Hyperliquid-Kurs 0,04836000 USDT. Stop 0,05510000 USDT aus 3 × ATR (0,00110000), Menge 6’851,91252343, Einsatz 332,32 USDT, geplantes Verlustrisiko 45,93 USDT, Einstiegsgebühr 0,33 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04850000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,66 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06856700 USDT. Stop 0,07457143 USDT aus 3 × ATR (0,00097857), Menge 24,03345229, Einsatz 1,65 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06920000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **GRAM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 13:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,70600000, Hyperliquid-Kurs 0,70484500 USDT. Stop 0,68135714 USDT aus 3 × ATR (0,00821429), Menge 1’931,96346340, Einsatz 1’363,97 USDT, geplantes Verlustrisiko 50,29 USDT, Einstiegsgebühr 1,36 USDT.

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
