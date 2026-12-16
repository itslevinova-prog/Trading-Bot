# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 13:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’458,83 USDT wert (-5,41 %, Kursstand 16.12.2026 13:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’247,85 USDT | 2,48 % | 7,89 Pp. | 327 | 347,97 USDT | 1,02× |
| a | normal | 8’852,93 USDT | -11,47 % | -6,06 Pp. | 233 | 345,49 USDT | -3,06× |
| a | aggressiv | 8’545,23 USDT | -14,55 % | -9,14 Pp. | 105 | 335,72 USDT | -4,47× |
| b | vorsichtig | 9’816,10 USDT | -1,84 % | 3,57 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’712,59 USDT | -2,87 % | 2,54 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’425,14 USDT | -5,75 % | -0,34 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’924,67 USDT | -0,75 % | 8,26 Pp. | 411 | 299,82 USDT | 0,47× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’548,50 USDT | -4,52 % | 4,50 Pp. | 241 | 216,74 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’296,51 USDT | -7,03 % | 1,98 Pp. | 121 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’118,40 USDT | 1,18 % | 10,20 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’254,90 USDT | 2,55 % | 11,56 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’658,77 USDT | 6,59 % | 15,60 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’378,32000000 USDT (16.12.2026 13:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73450000 USDT (16.12.2026 13:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53800000 USDT (16.12.2026 13:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231800 USDT (16.12.2026 13:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04084000 USDT (16.12.2026 13:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12020000 USDT (16.12.2026 13:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09960000 USDT (16.12.2026 13:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 13’048,20799761. Letzter Kurs 0,06910000 USDT (16.12.2026 13:01 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 5,45165802. Letzter Kurs 85,66000000 USDT (16.12.2026 13:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 49,01308876. Letzter Kurs 0,01240000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 45’841,22500000 USDT, Menge 0,00000000. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’128,27839171. Letzter Kurs 0,00187600 USDT (16.12.2026 13:01 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:51 UTC, Stop 0,11641429 USDT, Menge 2,12992208. Letzter Kurs 0,12170000 USDT (16.12.2026 13:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 0,73400000 USDT, Menge 670,13910524. Letzter Kurs 0,70900000 USDT (16.12.2026 13:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’378,32000000 USDT (16.12.2026 13:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73450000 USDT (16.12.2026 13:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53800000 USDT (16.12.2026 13:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231800 USDT (16.12.2026 13:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04084000 USDT (16.12.2026 13:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12020000 USDT (16.12.2026 13:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09960000 USDT (16.12.2026 13:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 22’946,84580450. Letzter Kurs 0,06910000 USDT (16.12.2026 13:01 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 0,14085942. Letzter Kurs 85,66000000 USDT (16.12.2026 13:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01180643 USDT, Menge 58,95052471. Letzter Kurs 0,01240000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 45’841,22500000 USDT, Menge 0,00000000. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00180471 USDT, Menge 1’337,00929602. Letzter Kurs 0,00187600 USDT (16.12.2026 13:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 5,39157143 USDT, Menge 0,00000000. Letzter Kurs 5,60200000 USDT (16.12.2026 13:01 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:51 UTC, Stop 0,11641429 USDT, Menge 1,56417946. Letzter Kurs 0,12170000 USDT (16.12.2026 13:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:56 UTC, Stop 0,73400000 USDT, Menge 503,00441233. Letzter Kurs 0,70900000 USDT (16.12.2026 13:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’378,32000000 USDT (16.12.2026 13:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73450000 USDT (16.12.2026 13:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04084000 USDT (16.12.2026 13:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12020000 USDT (16.12.2026 13:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09960000 USDT (16.12.2026 13:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 762,22205843. Letzter Kurs 0,06910000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’378,32000000 USDT (16.12.2026 13:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73450000 USDT (16.12.2026 13:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10060000 USDT (16.12.2026 13:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53800000 USDT (16.12.2026 13:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,46000000 USDT (16.12.2026 13:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231800 USDT (16.12.2026 13:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04084000 USDT (16.12.2026 13:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12020000 USDT (16.12.2026 13:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09960000 USDT (16.12.2026 13:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 8’285,76408360. Letzter Kurs 0,06910000 USDT (16.12.2026 13:01 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06170000 USDT (16.12.2026 13:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09250000 USDT (16.12.2026 13:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06680000 USDT (16.12.2026 13:01 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 8,05528120. Letzter Kurs 85,66000000 USDT (16.12.2026 13:01 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,00371286 USDT, Menge 64’007,67685097. Letzter Kurs 0,00445000 USDT (16.12.2026 13:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01107000 USDT (16.12.2026 13:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 45’498,11690647. Letzter Kurs 0,01240000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:41 UTC, Stop 47’440,27000000 USDT, Menge 0,00167542. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 3’113,71424251. Letzter Kurs 0,00187600 USDT (16.12.2026 13:01 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:51 UTC, Stop 0,11152857 USDT, Menge 3’044,47998163. Letzter Kurs 0,12170000 USDT (16.12.2026 13:01 UTC).
- **JUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:51 UTC, Stop 0,19578571 USDT, Menge 0,00000000. Letzter Kurs 0,18190000 USDT (16.12.2026 13:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 0,76100000 USDT, Menge 895,02050495. Letzter Kurs 0,70900000 USDT (16.12.2026 13:01 UTC).
- **GRASS (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 0,26174429 USDT, Menge 248,91700569. Letzter Kurs 0,28430000 USDT (16.12.2026 13:01 UTC).
- **INJ (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:56 UTC, Stop 4,40057143 USDT, Menge 0,00000000. Letzter Kurs 4,74100000 USDT (16.12.2026 13:01 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:01 UTC, Stop 0,05480000 USDT, Menge 2’876,80793299. Letzter Kurs 0,04820000 USDT (16.12.2026 13:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’378,32000000 USDT (16.12.2026 13:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73450000 USDT (16.12.2026 13:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10060000 USDT (16.12.2026 13:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53800000 USDT (16.12.2026 13:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,46000000 USDT (16.12.2026 13:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231800 USDT (16.12.2026 13:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04084000 USDT (16.12.2026 13:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12020000 USDT (16.12.2026 13:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09960000 USDT (16.12.2026 13:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 12’126,03595605. Letzter Kurs 0,06910000 USDT (16.12.2026 13:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06680000 USDT (16.12.2026 13:01 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 0,15235160. Letzter Kurs 85,66000000 USDT (16.12.2026 13:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 0,01127286 USDT, Menge 21,21471281. Letzter Kurs 0,01240000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:41 UTC, Stop 47’440,27000000 USDT, Menge 0,00000000. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 0,00174043 USDT, Menge 2’370,17490972. Letzter Kurs 0,00187600 USDT (16.12.2026 13:01 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:51 UTC, Stop 0,11152857 USDT, Menge 24,63109185. Letzter Kurs 0,12170000 USDT (16.12.2026 13:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:56 UTC, Stop 0,76100000 USDT, Menge 473,60892388. Letzter Kurs 0,70900000 USDT (16.12.2026 13:01 UTC).
- **GRASS (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 12:56 UTC, Stop 0,26174429 USDT, Menge 0,00000000. Letzter Kurs 0,28430000 USDT (16.12.2026 13:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’378,32000000 USDT (16.12.2026 13:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73450000 USDT (16.12.2026 13:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10060000 USDT (16.12.2026 13:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53800000 USDT (16.12.2026 13:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 24,03345229. Letzter Kurs 0,06910000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,46000000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,46000000 USDT (16.12.2026 13:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’166,95000000 USDT (16.12.2026 13:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,46000000 USDT (16.12.2026 13:01 UTC).

## Letzte 15 Trades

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
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,92100000 USDT aus 3 × ATR (0,02050000), Menge 392,29564538, Einsatz 705,35 USDT, geplantes Verlustrisiko 49,71 USDT, Einstiegsgebühr 0,71 USDT.
  - Ausstieg 16.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80000000 USDT, Gebühr 0,71 USDT, Ergebnis vor Gebühren -0,78 USDT, nach Gebühren -2,20 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,92100000 USDT aus 3 × ATR (0,02050000), Menge 186,48629407, Einsatz 335,30 USDT, geplantes Verlustrisiko 23,63 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80000000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -0,37 USDT, nach Gebühren -1,04 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,70700000, Hyperliquid-Kurs 0,70615500 USDT. Stop 0,73400000 USDT aus 3 × ATR (0,00900000), Menge 670,13910524, Einsatz 473,79 USDT, geplantes Verlustrisiko 19,06 USDT, Einstiegsgebühr 0,47 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,70700000, Hyperliquid-Kurs 0,70615500 USDT. Stop 0,73400000 USDT aus 3 × ATR (0,00900000), Menge 503,00441233, Einsatz 355,62 USDT, geplantes Verlustrisiko 14,31 USDT, Einstiegsgebühr 0,36 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,70700000, Hyperliquid-Kurs 0,70615500 USDT. Stop 0,76100000 USDT aus 3 × ATR (0,00900000), Menge 895,02050495, Einsatz 632,78 USDT, geplantes Verlustrisiko 49,64 USDT, Einstiegsgebühr 0,63 USDT.
- **GRASS (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,28337000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,26174429 USDT aus 3 × ATR (0,00360429), Menge 248,91700569, Einsatz 70,54 USDT, geplantes Verlustrisiko 5,44 USDT, Einstiegsgebühr 0,03 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,74900000, Hyperliquid-Kurs 4,74865000 USDT. Stop 4,40057143 USDT aus 3 × ATR (0,05807143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,70700000, Hyperliquid-Kurs 0,70615500 USDT. Stop 0,76100000 USDT aus 3 × ATR (0,00900000), Menge 473,60892388, Einsatz 334,84 USDT, geplantes Verlustrisiko 26,27 USDT, Einstiegsgebühr 0,33 USDT.
- **GRASS (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 16.12.2026 12:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,28337000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,26174429 USDT aus 3 × ATR (0,00360429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04850000, Hyperliquid-Kurs 0,04828000 USDT. Stop 0,05497143 USDT aus 3 × ATR (0,00107857), Menge 7’586,37024669, Einsatz 367,94 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 16.12.2026 12:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04820000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren 2,28 USDT, nach Gebühren 1,54 USDT.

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
