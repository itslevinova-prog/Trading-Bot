# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 05:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’660,66 USDT wert (-3,39 %, Kursstand 16.12.2026 05:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’143,31 USDT | 1,43 % | 4,83 Pp. | 254 | 321,68 USDT | 1,12× |
| a | normal | 8’745,25 USDT | -12,55 % | -9,15 Pp. | 170 | 324,89 USDT | -3,23× |
| a | aggressiv | 8’374,24 USDT | -16,26 % | -12,86 Pp. | 101 | 335,30 USDT | -4,47× |
| b | vorsichtig | 9’786,89 USDT | -2,13 % | 1,26 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’654,78 USDT | -3,45 % | -0,06 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’312,92 USDT | -6,87 % | -3,48 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’927,97 USDT | -0,72 % | 6,35 Pp. | 270 | 218,79 USDT | 0,58× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’487,62 USDT | -5,12 % | 1,95 Pp. | 173 | 202,34 USDT | -1,99× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’216,60 USDT | -7,83 % | -0,76 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’101,20 USDT | 1,01 % | 8,09 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’220,45 USDT | 2,20 % | 9,28 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’594,54 USDT | 5,95 % | 13,02 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’410,15000000 USDT (16.12.2026 05:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74750000 USDT (16.12.2026 05:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54700000 USDT (16.12.2026 05:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233900 USDT (16.12.2026 05:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04403000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09950000 USDT (16.12.2026 05:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06740000 USDT (16.12.2026 05:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 0,37580144. Letzter Kurs 0,92600000 USDT (16.12.2026 05:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01189429 USDT, Menge 9’514,45373910. Letzter Kurs 0,01231000 USDT (16.12.2026 05:11 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 28,42642857 USDT, Menge 16,99322378. Letzter Kurs 27,32000000 USDT (16.12.2026 05:11 UTC).
- **INIT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,18392286 USDT, Menge 7,25951584. Letzter Kurs 0,16539000 USDT (16.12.2026 05:11 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,91171429 USDT, Menge 0,00000000. Letzter Kurs 0,86600000 USDT (16.12.2026 05:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 65,71307631. Letzter Kurs 0,07030000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11790714 USDT, Menge 149,12724933. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:11 UTC, Stop 0,09340714 USDT, Menge 7’942,97853315. Letzter Kurs 0,09960000 USDT (16.12.2026 05:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:11 UTC, Stop 0,00182643 USDT, Menge 241’810,03270474. Letzter Kurs 0,00190100 USDT (16.12.2026 05:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’410,15000000 USDT (16.12.2026 05:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74750000 USDT (16.12.2026 05:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54700000 USDT (16.12.2026 05:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233900 USDT (16.12.2026 05:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04403000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09950000 USDT (16.12.2026 05:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06740000 USDT (16.12.2026 05:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 4,46062169. Letzter Kurs 0,92600000 USDT (16.12.2026 05:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01189429 USDT, Menge 18’609,43162824. Letzter Kurs 0,01231000 USDT (16.12.2026 05:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 61,16765752. Letzter Kurs 0,07030000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11790714 USDT, Menge 59,15159285. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 05:06 UTC, Stop 5,80178571 USDT, Menge 0,00000000. Letzter Kurs 5,61900000 USDT (16.12.2026 05:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:11 UTC, Stop 0,09340714 USDT, Menge 13’697,38445081. Letzter Kurs 0,09960000 USDT (16.12.2026 05:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:11 UTC, Stop 0,00182643 USDT, Menge 183’155,53973376. Letzter Kurs 0,00190100 USDT (16.12.2026 05:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’410,15000000 USDT (16.12.2026 05:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74750000 USDT (16.12.2026 05:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04403000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09950000 USDT (16.12.2026 05:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 05:11 UTC, Stop 0,09340714 USDT, Menge 532,30480965. Letzter Kurs 0,09960000 USDT (16.12.2026 05:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’109,33000000 USDT (16.12.2026 05:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’109,33000000 USDT (16.12.2026 05:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’109,33000000 USDT (16.12.2026 05:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’410,15000000 USDT (16.12.2026 05:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74750000 USDT (16.12.2026 05:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09710000 USDT (16.12.2026 05:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54700000 USDT (16.12.2026 05:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,67000000 USDT (16.12.2026 05:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233900 USDT (16.12.2026 05:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04403000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09950000 USDT (16.12.2026 05:11 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01703000 USDT (16.12.2026 05:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,87228571 USDT, Menge 824,86591191. Letzter Kurs 0,92600000 USDT (16.12.2026 05:11 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:36 UTC, Stop 0,00489286 USDT, Menge 23’272,68498273. Letzter Kurs 0,00439000 USDT (16.12.2026 05:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01141857 USDT, Menge 51’170,32215926. Letzter Kurs 0,01231000 USDT (16.12.2026 05:11 UTC).
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,03977857 USDT, Menge 1’763,16282381. Letzter Kurs 0,04369000 USDT (16.12.2026 05:11 UTC).
- **BSV (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:26 UTC, Stop 14,98057143 USDT, Menge 48,74145667. Letzter Kurs 14,08750000 USDT (16.12.2026 05:11 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 29,54285714 USDT, Menge 21,72336028. Letzter Kurs 27,32000000 USDT (16.12.2026 05:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 0,07108571 USDT, Menge 3’888,67255823. Letzter Kurs 0,06430000 USDT (16.12.2026 05:11 UTC).
- **INIT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,20208571 USDT, Menge 11,16492271. Letzter Kurs 0,16539000 USDT (16.12.2026 05:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 9,57894062. Letzter Kurs 0,07030000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11381429 USDT, Menge 3’268,97773014. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:11 UTC, Stop 0,08721429 USDT, Menge 3’948,59844627. Letzter Kurs 0,09960000 USDT (16.12.2026 05:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:11 UTC, Stop 0,00175186 USDT, Menge 216’651,23869222. Letzter Kurs 0,00190100 USDT (16.12.2026 05:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’410,15000000 USDT (16.12.2026 05:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74750000 USDT (16.12.2026 05:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09710000 USDT (16.12.2026 05:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54700000 USDT (16.12.2026 05:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,67000000 USDT (16.12.2026 05:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233900 USDT (16.12.2026 05:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04403000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09950000 USDT (16.12.2026 05:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06740000 USDT (16.12.2026 05:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01141857 USDT, Menge 8’814,81469469. Letzter Kurs 0,01231000 USDT (16.12.2026 05:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 12,93106847. Letzter Kurs 0,07030000 USDT (16.12.2026 05:11 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11381429 USDT, Menge 51,63663496. Letzter Kurs 0,12210000 USDT (16.12.2026 05:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:11 UTC, Stop 0,08721429 USDT, Menge 7’547,17090102. Letzter Kurs 0,09960000 USDT (16.12.2026 05:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:11 UTC, Stop 0,00175186 USDT, Menge 175’978,60993946. Letzter Kurs 0,00190100 USDT (16.12.2026 05:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’410,15000000 USDT (16.12.2026 05:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74750000 USDT (16.12.2026 05:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09710000 USDT (16.12.2026 05:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54700000 USDT (16.12.2026 05:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’109,33000000 USDT (16.12.2026 05:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,67000000 USDT (16.12.2026 05:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’109,33000000 USDT (16.12.2026 05:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,67000000 USDT (16.12.2026 05:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’109,33000000 USDT (16.12.2026 05:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,67000000 USDT (16.12.2026 05:11 UTC).

## Letzte 15 Trades

- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 03:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32980000, Hyperliquid-Kurs 0,32940000 USDT. Stop 0,31724286 USDT aus 3 × ATR (0,00418571), Menge 3’851,09699160, Einsatz 1’270,09 USDT, geplantes Verlustrisiko 50,85 USDT, Einstiegsgebühr 1,27 USDT.
  - Ausstieg 16.12.2026 05:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,32580000 USDT, Gebühr 1,25 USDT, Ergebnis vor Gebühren -15,40 USDT, nach Gebühren -17,93 USDT.
- **APT (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 03:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32980000, Hyperliquid-Kurs 0,32940000 USDT. Stop 0,31724286 USDT aus 3 × ATR (0,00418571), Menge 5’267,82240400, Einsatz 1’737,33 USDT, geplantes Verlustrisiko 69,56 USDT, Einstiegsgebühr 1,74 USDT.
  - Ausstieg 16.12.2026 05:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,32580000 USDT, Gebühr 1,72 USDT, Ergebnis vor Gebühren -21,07 USDT, nach Gebühren -24,52 USDT.
- **APT (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 03:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32980000, Hyperliquid-Kurs 0,32940000 USDT. Stop 0,31724286 USDT aus 3 × ATR (0,00418571), Menge 163,05617035, Einsatz 53,78 USDT, geplantes Verlustrisiko 2,15 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 05:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,32580000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,65 USDT, nach Gebühren -0,76 USDT.
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 03:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32980000, Hyperliquid-Kurs 0,32940000 USDT. Stop 0,30468571 USDT aus 3 × ATR (0,00418571), Menge 1’939,54485935, Einsatz 639,66 USDT, geplantes Verlustrisiko 49,94 USDT, Einstiegsgebühr 0,64 USDT.
  - Ausstieg 16.12.2026 05:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,32580000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren -7,76 USDT, nach Gebühren -9,03 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 04:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06390000, Hyperliquid-Kurs 0,06367000 USDT. Stop 0,05871429 USDT aus 3 × ATR (0,00086429), Menge 2’841,63140912, Einsatz 181,58 USDT, geplantes Verlustrisiko 15,08 USDT, Einstiegsgebühr 0,18 USDT.
  - Ausstieg 16.12.2026 05:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06380000 USDT, Gebühr 0,18 USDT, Ergebnis vor Gebühren -0,28 USDT, nach Gebühren -0,65 USDT.
- **APT (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 03:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32980000, Hyperliquid-Kurs 0,32940000 USDT. Stop 0,30468571 USDT aus 3 × ATR (0,00418571), Menge 3’346,86111059, Einsatz 1’103,79 USDT, geplantes Verlustrisiko 86,18 USDT, Einstiegsgebühr 1,10 USDT.
  - Ausstieg 16.12.2026 05:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,32580000 USDT, Gebühr 1,09 USDT, Ergebnis vor Gebühren -13,39 USDT, nach Gebühren -15,58 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09960000, Hyperliquid-Kurs 0,09947300 USDT. Stop 0,09340714 USDT aus 3 × ATR (0,00206429), Menge 7’942,97853315, Einsatz 791,12 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,79 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190100, Hyperliquid-Kurs 0,00190000 USDT. Stop 0,00182643 USDT aus 3 × ATR (0,00002486), Menge 241’810,03270474, Einsatz 459,68 USDT, geplantes Verlustrisiko 18,93 USDT, Einstiegsgebühr 0,46 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09960000, Hyperliquid-Kurs 0,09947300 USDT. Stop 0,09340714 USDT aus 3 × ATR (0,00206429), Menge 13’697,38445081, Einsatz 1’364,26 USDT, geplantes Verlustrisiko 87,47 USDT, Einstiegsgebühr 1,36 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190100, Hyperliquid-Kurs 0,00190000 USDT. Stop 0,00182643 USDT aus 3 × ATR (0,00002486), Menge 183’155,53973376, Einsatz 348,18 USDT, geplantes Verlustrisiko 14,34 USDT, Einstiegsgebühr 0,35 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09960000, Hyperliquid-Kurs 0,09947300 USDT. Stop 0,09340714 USDT aus 3 × ATR (0,00206429), Menge 532,30480965, Einsatz 53,02 USDT, geplantes Verlustrisiko 3,40 USDT, Einstiegsgebühr 0,05 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09960000, Hyperliquid-Kurs 0,09947300 USDT. Stop 0,08721429 USDT aus 3 × ATR (0,00206429), Menge 3’948,59844627, Einsatz 393,28 USDT, geplantes Verlustrisiko 49,64 USDT, Einstiegsgebühr 0,39 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190100, Hyperliquid-Kurs 0,00190000 USDT. Stop 0,00175186 USDT aus 3 × ATR (0,00002486), Menge 216’651,23869222, Einsatz 411,85 USDT, geplantes Verlustrisiko 33,10 USDT, Einstiegsgebühr 0,41 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09960000, Hyperliquid-Kurs 0,09947300 USDT. Stop 0,08721429 USDT aus 3 × ATR (0,00206429), Menge 7’547,17090102, Einsatz 751,70 USDT, geplantes Verlustrisiko 94,89 USDT, Einstiegsgebühr 0,75 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190100, Hyperliquid-Kurs 0,00190000 USDT. Stop 0,00175186 USDT aus 3 × ATR (0,00002486), Menge 175’978,60993946, Einsatz 334,54 USDT, geplantes Verlustrisiko 26,89 USDT, Einstiegsgebühr 0,33 USDT.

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
