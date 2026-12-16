# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 09:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’394,08 USDT wert (-6,06 %, Kursstand 16.12.2026 09:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’283,64 USDT | 2,84 % | 8,90 Pp. | 303 | 336,74 USDT | 1,12× |
| a | normal | 8’853,06 USDT | -11,47 % | -5,41 Pp. | 213 | 336,14 USDT | -3,05× |
| a | aggressiv | 8’542,03 USDT | -14,58 % | -8,52 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’825,47 USDT | -1,75 % | 4,31 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’731,14 USDT | -2,69 % | 3,37 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’461,15 USDT | -5,39 % | 0,67 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’964,60 USDT | -0,35 % | 9,28 Pp. | 355 | 266,99 USDT | 0,56× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’609,50 USDT | -3,91 % | 5,73 Pp. | 215 | 210,46 USDT | -1,85× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’371,65 USDT | -6,28 % | 3,35 Pp. | 118 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’124,21 USDT | 1,24 % | 10,88 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’266,56 USDT | 2,67 % | 12,30 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’680,61 USDT | 6,81 % | 16,44 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’369,80000000 USDT (16.12.2026 09:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73680000 USDT (16.12.2026 09:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54300000 USDT (16.12.2026 09:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00230200 USDT (16.12.2026 09:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04126000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09800000 USDT (16.12.2026 09:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01106000 USDT (16.12.2026 09:56 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,31660000 USDT (16.12.2026 09:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 85,41000000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 09:31 UTC, Stop 0,11640714 USDT, Menge 3’898,68250021. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 09:46 UTC, Stop 0,05074286 USDT, Menge 23,62615241. Letzter Kurs 0,04780000 USDT (16.12.2026 09:56 UTC).
- **FOGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 09:56 UTC, Stop 0,00113500 USDT, Menge 458’978,86720789. Letzter Kurs 0,00106000 USDT (16.12.2026 09:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’369,80000000 USDT (16.12.2026 09:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73680000 USDT (16.12.2026 09:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54300000 USDT (16.12.2026 09:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00230200 USDT (16.12.2026 09:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04126000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09800000 USDT (16.12.2026 09:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01106000 USDT (16.12.2026 09:56 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,31660000 USDT (16.12.2026 09:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 85,41000000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 09:31 UTC, Stop 0,11640714 USDT, Menge 59,44863234. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 09:46 UTC, Stop 0,05074286 USDT, Menge 68,96143036. Letzter Kurs 0,04780000 USDT (16.12.2026 09:56 UTC).
- **FOGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 09:56 UTC, Stop 0,00113500 USDT, Menge 345’489,58237630. Letzter Kurs 0,00106000 USDT (16.12.2026 09:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’369,80000000 USDT (16.12.2026 09:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73680000 USDT (16.12.2026 09:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04126000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09800000 USDT (16.12.2026 09:56 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,31660000 USDT (16.12.2026 09:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’864,58000000 USDT (16.12.2026 09:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’864,58000000 USDT (16.12.2026 09:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’864,58000000 USDT (16.12.2026 09:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’369,80000000 USDT (16.12.2026 09:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73680000 USDT (16.12.2026 09:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09650000 USDT (16.12.2026 09:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54300000 USDT (16.12.2026 09:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,36000000 USDT (16.12.2026 09:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00230200 USDT (16.12.2026 09:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04126000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09800000 USDT (16.12.2026 09:56 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01639000 USDT (16.12.2026 09:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01106000 USDT (16.12.2026 09:56 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,31660000 USDT (16.12.2026 09:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 85,41000000 USDT (16.12.2026 09:56 UTC).
- **SOPH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:21 UTC, Stop 0,00069857 USDT, Menge 499’092,83294174. Letzter Kurs 0,00060000 USDT (16.12.2026 09:56 UTC).
- **VIRTUAL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:21 UTC, Stop 0,22471429 USDT, Menge 2’312,22747440. Letzter Kurs 0,24660000 USDT (16.12.2026 09:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:21 UTC, Stop 0,02140286 USDT, Menge 9’607,59575710. Letzter Kurs 0,02339000 USDT (16.12.2026 09:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:26 UTC, Stop 0,08495714 USDT, Menge 3’525,79721345. Letzter Kurs 0,09630000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:31 UTC, Stop 0,11261429 USDT, Menge 2’646,77762023. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:46 UTC, Stop 0,05378571 USDT, Menge 848,82558871. Letzter Kurs 0,04780000 USDT (16.12.2026 09:56 UTC).
- **FOGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:56 UTC, Stop 0,00121000 USDT, Menge 327’221,05619797. Letzter Kurs 0,00106000 USDT (16.12.2026 09:56 UTC).
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:56 UTC, Stop 0,00662229 USDT, Menge 32’621,71980233. Letzter Kurs 0,00734700 USDT (16.12.2026 09:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’369,80000000 USDT (16.12.2026 09:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73680000 USDT (16.12.2026 09:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09650000 USDT (16.12.2026 09:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54300000 USDT (16.12.2026 09:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,36000000 USDT (16.12.2026 09:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00230200 USDT (16.12.2026 09:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04126000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09800000 USDT (16.12.2026 09:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01106000 USDT (16.12.2026 09:56 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,31660000 USDT (16.12.2026 09:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 85,41000000 USDT (16.12.2026 09:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 09:26 UTC, Stop 0,08495714 USDT, Menge 0,00000000. Letzter Kurs 0,09630000 USDT (16.12.2026 09:56 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 09:31 UTC, Stop 0,11261429 USDT, Menge 58,95961288. Letzter Kurs 0,11990000 USDT (16.12.2026 09:56 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 09:46 UTC, Stop 0,05378571 USDT, Menge 70,10467566. Letzter Kurs 0,04780000 USDT (16.12.2026 09:56 UTC).
- **FOGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 09:56 UTC, Stop 0,00121000 USDT, Menge 340’634,97764012. Letzter Kurs 0,00106000 USDT (16.12.2026 09:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’369,80000000 USDT (16.12.2026 09:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73680000 USDT (16.12.2026 09:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09650000 USDT (16.12.2026 09:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54300000 USDT (16.12.2026 09:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’864,58000000 USDT (16.12.2026 09:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,36000000 USDT (16.12.2026 09:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’864,58000000 USDT (16.12.2026 09:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,36000000 USDT (16.12.2026 09:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’864,58000000 USDT (16.12.2026 09:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,36000000 USDT (16.12.2026 09:56 UTC).

## Letzte 15 Trades

- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 09:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01229300 USDT. Stop 0,01177000 USDT aus 3 × ATR (0,00017000), Menge 39’757,81926945, Einsatz 488,23 USDT, geplantes Verlustrisiko 21,23 USDT, Einstiegsgebühr 0,49 USDT.
  - Ausstieg 16.12.2026 09:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren 0,40 USDT, nach Gebühren -0,58 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 09:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01229300 USDT. Stop 0,01177000 USDT aus 3 × ATR (0,00017000), Menge 30’126,58853076, Einsatz 369,95 USDT, geplantes Verlustrisiko 16,09 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 16.12.2026 09:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren 0,30 USDT, nach Gebühren -0,44 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 09:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01229300 USDT. Stop 0,01126000 USDT aus 3 × ATR (0,00017000), Menge 47’745,42730405, Einsatz 586,31 USDT, geplantes Verlustrisiko 49,82 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 16.12.2026 09:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 0,48 USDT, nach Gebühren -0,70 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 09:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01229300 USDT. Stop 0,01126000 USDT aus 3 × ATR (0,00017000), Menge 29’402,03906324, Einsatz 361,06 USDT, geplantes Verlustrisiko 30,68 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 16.12.2026 09:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,36 USDT, Ergebnis vor Gebühren 0,29 USDT, nach Gebühren -0,43 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 09:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01229300 USDT. Stop 0,01126000 USDT aus 3 × ATR (0,00017000), Menge 15,83266829, Einsatz 0,19 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 09:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00106000, Hyperliquid-Kurs 0,00105700 USDT. Stop 0,00113500 USDT aus 3 × ATR (0,00002500), Menge 458’978,86720789, Einsatz 486,52 USDT, geplantes Verlustrisiko 35,43 USDT, Einstiegsgebühr 0,49 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 09:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00106000, Hyperliquid-Kurs 0,00105700 USDT. Stop 0,00113500 USDT aus 3 × ATR (0,00002500), Menge 345’489,58237630, Einsatz 366,22 USDT, geplantes Verlustrisiko 26,67 USDT, Einstiegsgebühr 0,37 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 09:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00106000, Hyperliquid-Kurs 0,00105700 USDT. Stop 0,00121000 USDT aus 3 × ATR (0,00002500), Menge 327’221,05619797, Einsatz 346,85 USDT, geplantes Verlustrisiko 49,83 USDT, Einstiegsgebühr 0,35 USDT.
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 09:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00734700, Hyperliquid-Kurs 0,00733900 USDT. Stop 0,00662229 USDT aus 3 × ATR (0,00012079), Menge 32’621,71980233, Einsatz 239,67 USDT, geplantes Verlustrisiko 24,10 USDT, Einstiegsgebühr 0,24 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 09:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00106000, Hyperliquid-Kurs 0,00105700 USDT. Stop 0,00121000 USDT aus 3 × ATR (0,00002500), Menge 340’634,97764012, Einsatz 361,07 USDT, geplantes Verlustrisiko 51,87 USDT, Einstiegsgebühr 0,36 USDT.
- **BSV (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 09:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,78250000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 14,17014286 USDT aus 3 × ATR (0,12921429), Menge 0,13839100, Einsatz 1,91 USDT, geplantes Verlustrisiko 0,06 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,77300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **BSV (Krypto, Hyperliquid), fallend · a/normal**
  - Einstieg 16.12.2026 09:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,78250000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 14,17014286 USDT aus 3 × ATR (0,12921429), Menge 0,23971325, Einsatz 3,30 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,77300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,63600000, Hyperliquid-Kurs 5,63280000 USDT. Stop 5,25928571 USDT aus 3 × ATR (0,06278571), Menge 6,97785302, Einsatz 39,33 USDT, geplantes Verlustrisiko 2,70 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 16.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,60000000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren -0,25 USDT, nach Gebühren -0,33 USDT.
- **BSV (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 09:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,78250000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 14,55778571 USDT aus 3 × ATR (0,12921429), Menge 0,26533635, Einsatz 3,66 USDT, geplantes Verlustrisiko 0,21 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,77300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **BSV (Krypto, Hyperliquid), fallend · c/normal**
  - Einstieg 16.12.2026 09:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,78250000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 14,55778571 USDT aus 3 × ATR (0,12921429), Menge 0,13092630, Einsatz 1,80 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,77300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.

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
