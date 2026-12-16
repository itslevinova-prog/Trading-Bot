# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 01:21 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’572,95 USDT wert (-4,27 %, Kursstand 16.12.2026 01:21 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’279,23 USDT | 2,79 % | 7,06 Pp. | 221 | 304,68 USDT | 1,27× |
| a | normal | 8’853,65 USDT | -11,46 % | -7,19 Pp. | 144 | 308,72 USDT | -3,33× |
| a | aggressiv | 8’447,94 USDT | -15,52 % | -11,25 Pp. | 97 | 334,87 USDT | -4,48× |
| b | vorsichtig | 9’799,58 USDT | -2,00 % | 2,27 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’679,90 USDT | -3,20 % | 1,07 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’361,69 USDT | -6,38 % | -2,11 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’112,83 USDT | 1,13 % | 9,05 Pp. | 195 | 166,53 USDT | 1,13× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’620,51 USDT | -3,79 % | 4,12 Pp. | 145 | 192,57 USDT | -2,01× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’300,92 USDT | -6,99 % | 0,93 Pp. | 109 | 227,25 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’124,23 USDT | 1,24 % | 9,16 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’267,08 USDT | 2,67 % | 10,59 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’686,46 USDT | 6,86 % | 14,78 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’393,21000000 USDT (16.12.2026 01:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74200000 USDT (16.12.2026 01:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53900000 USDT (16.12.2026 01:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00232400 USDT (16.12.2026 01:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04342000 USDT (16.12.2026 01:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12050000 USDT (16.12.2026 01:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09680000 USDT (16.12.2026 01:21 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,81800000 USDT (16.12.2026 01:21 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 01:16 UTC, Stop 0,05883571 USDT, Menge 0,00000000. Letzter Kurs 0,06160000 USDT (16.12.2026 01:21 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05088571 USDT, Menge 17’818,54574497. Letzter Kurs 0,04810000 USDT (16.12.2026 01:21 UTC).
- **INJ (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 01:21 UTC, Stop 4,50992857 USDT, Menge 29,65447863. Letzter Kurs 4,71200000 USDT (16.12.2026 01:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’393,21000000 USDT (16.12.2026 01:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74200000 USDT (16.12.2026 01:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53900000 USDT (16.12.2026 01:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00232400 USDT (16.12.2026 01:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04342000 USDT (16.12.2026 01:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12050000 USDT (16.12.2026 01:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09680000 USDT (16.12.2026 01:21 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,81800000 USDT (16.12.2026 01:21 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05088571 USDT, Menge 30’697,73500807. Letzter Kurs 0,04810000 USDT (16.12.2026 01:21 UTC).
- **INJ (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 01:21 UTC, Stop 4,50992857 USDT, Menge 52,88670692. Letzter Kurs 4,71200000 USDT (16.12.2026 01:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’393,21000000 USDT (16.12.2026 01:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74200000 USDT (16.12.2026 01:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04342000 USDT (16.12.2026 01:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12050000 USDT (16.12.2026 01:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09680000 USDT (16.12.2026 01:21 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05088571 USDT, Menge 1’116,51322454. Letzter Kurs 0,04810000 USDT (16.12.2026 01:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’699,82000000 USDT (16.12.2026 01:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’699,82000000 USDT (16.12.2026 01:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’699,82000000 USDT (16.12.2026 01:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’393,21000000 USDT (16.12.2026 01:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74200000 USDT (16.12.2026 01:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09650000 USDT (16.12.2026 01:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53900000 USDT (16.12.2026 01:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,88000000 USDT (16.12.2026 01:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00232400 USDT (16.12.2026 01:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04342000 USDT (16.12.2026 01:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12050000 USDT (16.12.2026 01:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09680000 USDT (16.12.2026 01:21 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05883000 USDT (16.12.2026 01:21 UTC).
- **SYRUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,07155714 USDT, Menge 115,72136517. Letzter Kurs 0,06440000 USDT (16.12.2026 01:21 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:46 UTC, Stop 0,62714286 USDT, Menge 517,09585037. Letzter Kurs 0,70400000 USDT (16.12.2026 01:21 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,81800000 USDT (16.12.2026 01:21 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,00403286 USDT, Menge 131’533,28603295. Letzter Kurs 0,00435000 USDT (16.12.2026 01:21 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,56000000 USDT (16.12.2026 01:21 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,11320000 USDT, Menge 3’471,36291292. Letzter Kurs 0,09810000 USDT (16.12.2026 01:21 UTC).
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,07916729 USDT, Menge 7’584,50889222. Letzter Kurs 0,07284700 USDT (16.12.2026 01:21 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,08264286 USDT, Menge 498,09747013. Letzter Kurs 0,09650000 USDT (16.12.2026 01:21 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00200200 USDT, Menge 349’751,18993656. Letzter Kurs 0,00186200 USDT (16.12.2026 01:21 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00290000 USDT (16.12.2026 01:21 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 12,08307143 USDT, Menge 14,59867729. Letzter Kurs 13,82000000 USDT (16.12.2026 01:21 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05367143 USDT, Menge 8’913,24607879. Letzter Kurs 0,04810000 USDT (16.12.2026 01:21 UTC).
- **INJ (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:21 UTC, Stop 4,30785714 USDT, Menge 14,28726359. Letzter Kurs 4,71200000 USDT (16.12.2026 01:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’393,21000000 USDT (16.12.2026 01:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74200000 USDT (16.12.2026 01:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09650000 USDT (16.12.2026 01:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53900000 USDT (16.12.2026 01:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,88000000 USDT (16.12.2026 01:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00232400 USDT (16.12.2026 01:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04342000 USDT (16.12.2026 01:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12050000 USDT (16.12.2026 01:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09680000 USDT (16.12.2026 01:21 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,81800000 USDT (16.12.2026 01:21 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:01 UTC, Stop 0,11320000 USDT, Menge 21,57540556. Letzter Kurs 0,09810000 USDT (16.12.2026 01:21 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05367143 USDT, Menge 16’959,48683046. Letzter Kurs 0,04810000 USDT (16.12.2026 01:21 UTC).
- **INJ (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 01:21 UTC, Stop 4,30785714 USDT, Menge 28,26069366. Letzter Kurs 4,71200000 USDT (16.12.2026 01:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’393,21000000 USDT (16.12.2026 01:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74200000 USDT (16.12.2026 01:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09650000 USDT (16.12.2026 01:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53900000 USDT (16.12.2026 01:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 01:16 UTC, Stop 0,10901429 USDT, Menge 17,97654309. Letzter Kurs 0,09680000 USDT (16.12.2026 01:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’699,82000000 USDT (16.12.2026 01:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,88000000 USDT (16.12.2026 01:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’699,82000000 USDT (16.12.2026 01:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,88000000 USDT (16.12.2026 01:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’699,82000000 USDT (16.12.2026 01:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,88000000 USDT (16.12.2026 01:21 UTC).

## Letzte 15 Trades

- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,95292857 USDT aus 3 × ATR (0,00964286), Menge 1’087,22514077, Einsatz 1’004,60 USDT, geplantes Verlustrisiko 33,49 USDT, Einstiegsgebühr 1,00 USDT.
  - Ausstieg 16.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92700000 USDT, Gebühr 1,01 USDT, Ergebnis vor Gebühren -3,26 USDT, nach Gebühren -5,27 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,95292857 USDT aus 3 × ATR (0,00964286), Menge 1’878,43954782, Einsatz 1’735,68 USDT, geplantes Verlustrisiko 57,87 USDT, Einstiegsgebühr 1,74 USDT.
  - Ausstieg 16.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92700000 USDT, Gebühr 1,74 USDT, Ergebnis vor Gebühren -5,64 USDT, nach Gebühren -9,11 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,95292857 USDT aus 3 × ATR (0,00964286), Menge 58,42796211, Einsatz 53,99 USDT, geplantes Verlustrisiko 1,80 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92700000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,18 USDT, nach Gebühren -0,28 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,98185714 USDT aus 3 × ATR (0,00964286), Menge 549,91581654, Einsatz 508,12 USDT, geplantes Verlustrisiko 32,86 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92700000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren -1,65 USDT, nach Gebühren -2,67 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,98185714 USDT aus 3 × ATR (0,00964286), Menge 1’039,16532705, Einsatz 960,19 USDT, geplantes Verlustrisiko 62,10 USDT, Einstiegsgebühr 0,96 USDT.
  - Ausstieg 16.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92700000 USDT, Gebühr 0,96 USDT, Ergebnis vor Gebühren -3,12 USDT, nach Gebühren -5,04 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05088571 USDT aus 3 × ATR (0,00092857), Menge 17’818,54574497, Einsatz 857,07 USDT, geplantes Verlustrisiko 51,40 USDT, Einstiegsgebühr 0,86 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,50992857 USDT aus 3 × ATR (0,06735714), Menge 29,65447863, Einsatz 139,73 USDT, geplantes Verlustrisiko 6,27 USDT, Einstiegsgebühr 0,14 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05088571 USDT aus 3 × ATR (0,00092857), Menge 30’697,73500807, Einsatz 1’476,56 USDT, geplantes Verlustrisiko 88,55 USDT, Einstiegsgebühr 1,48 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,50992857 USDT aus 3 × ATR (0,06735714), Menge 52,88670692, Einsatz 249,20 USDT, geplantes Verlustrisiko 11,17 USDT, Einstiegsgebühr 0,25 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05088571 USDT aus 3 × ATR (0,00092857), Menge 1’116,51322454, Einsatz 53,70 USDT, geplantes Verlustrisiko 3,22 USDT, Einstiegsgebühr 0,05 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05367143 USDT aus 3 × ATR (0,00092857), Menge 8’913,24607879, Einsatz 428,73 USDT, geplantes Verlustrisiko 50,57 USDT, Einstiegsgebühr 0,43 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,30785714 USDT aus 3 × ATR (0,06735714), Menge 14,28726359, Einsatz 67,32 USDT, geplantes Verlustrisiko 5,90 USDT, Einstiegsgebühr 0,07 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05367143 USDT aus 3 × ATR (0,00092857), Menge 16’959,48683046, Einsatz 815,75 USDT, geplantes Verlustrisiko 96,21 USDT, Einstiegsgebühr 0,82 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,30785714 USDT aus 3 × ATR (0,06735714), Menge 28,26069366, Einsatz 133,16 USDT, geplantes Verlustrisiko 11,68 USDT, Einstiegsgebühr 0,13 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04514286 USDT aus 3 × ATR (0,00078571), Menge 21’076,32851249, Einsatz 1’001,13 USDT, geplantes Verlustrisiko 51,63 USDT, Einstiegsgebühr 1,00 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 1,01 USDT, Ergebnis vor Gebühren 10,54 USDT, nach Gebühren 8,53 USDT.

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
