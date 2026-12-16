# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 05:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’667,82 USDT wert (-3,32 %, Kursstand 16.12.2026 05:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’146,66 USDT | 1,47 % | 4,79 Pp. | 253 | 319,18 USDT | 1,18× |
| a | normal | 8’741,46 USDT | -12,59 % | -9,26 Pp. | 169 | 321,46 USDT | -3,20× |
| a | aggressiv | 8’366,27 USDT | -16,34 % | -13,02 Pp. | 100 | 335,19 USDT | -4,47× |
| b | vorsichtig | 9’785,85 USDT | -2,14 % | 1,18 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’652,73 USDT | -3,47 % | -0,15 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’308,94 USDT | -6,91 % | -3,59 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’936,40 USDT | -0,64 % | 6,37 Pp. | 268 | 217,18 USDT | 0,62× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’493,41 USDT | -5,07 % | 1,94 Pp. | 172 | 200,17 USDT | -1,94× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’221,04 USDT | -7,79 % | -0,78 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’101,12 USDT | 1,01 % | 8,02 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’220,30 USDT | 2,20 % | 9,21 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’594,42 USDT | 5,94 % | 12,95 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’410,29000000 USDT (16.12.2026 05:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74850000 USDT (16.12.2026 05:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54700000 USDT (16.12.2026 05:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233600 USDT (16.12.2026 05:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04415000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09920000 USDT (16.12.2026 05:06 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06740000 USDT (16.12.2026 05:06 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 3’851,09699160. Letzter Kurs 0,32540000 USDT (16.12.2026 05:06 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 0,37580144. Letzter Kurs 0,92600000 USDT (16.12.2026 05:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01189429 USDT, Menge 9’514,45373910. Letzter Kurs 0,01229000 USDT (16.12.2026 05:06 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 28,42642857 USDT, Menge 16,99322378. Letzter Kurs 27,27000000 USDT (16.12.2026 05:06 UTC).
- **INIT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,18392286 USDT, Menge 7,25951584. Letzter Kurs 0,16483000 USDT (16.12.2026 05:06 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,91171429 USDT, Menge 0,00000000. Letzter Kurs 0,86400000 USDT (16.12.2026 05:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 65,71307631. Letzter Kurs 0,07030000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11790714 USDT, Menge 149,12724933. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’410,29000000 USDT (16.12.2026 05:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74850000 USDT (16.12.2026 05:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54700000 USDT (16.12.2026 05:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233600 USDT (16.12.2026 05:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04415000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09920000 USDT (16.12.2026 05:06 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06740000 USDT (16.12.2026 05:06 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 5’267,82240400. Letzter Kurs 0,32540000 USDT (16.12.2026 05:06 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 4,46062169. Letzter Kurs 0,92600000 USDT (16.12.2026 05:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01189429 USDT, Menge 18’609,43162824. Letzter Kurs 0,01229000 USDT (16.12.2026 05:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 61,16765752. Letzter Kurs 0,07030000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11790714 USDT, Menge 59,15159285. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 05:06 UTC, Stop 5,80178571 USDT, Menge 0,00000000. Letzter Kurs 5,61900000 USDT (16.12.2026 05:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’410,29000000 USDT (16.12.2026 05:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74850000 USDT (16.12.2026 05:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04415000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09920000 USDT (16.12.2026 05:06 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 163,05617035. Letzter Kurs 0,32540000 USDT (16.12.2026 05:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’142,78000000 USDT (16.12.2026 05:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’142,78000000 USDT (16.12.2026 05:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’142,78000000 USDT (16.12.2026 05:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’410,29000000 USDT (16.12.2026 05:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74850000 USDT (16.12.2026 05:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09660000 USDT (16.12.2026 05:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54700000 USDT (16.12.2026 05:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,62000000 USDT (16.12.2026 05:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233600 USDT (16.12.2026 05:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04415000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09920000 USDT (16.12.2026 05:06 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,30468571 USDT, Menge 1’939,54485935. Letzter Kurs 0,32540000 USDT (16.12.2026 05:06 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01699000 USDT (16.12.2026 05:06 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,87228571 USDT, Menge 824,86591191. Letzter Kurs 0,92600000 USDT (16.12.2026 05:06 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:36 UTC, Stop 0,00489286 USDT, Menge 23’272,68498273. Letzter Kurs 0,00439000 USDT (16.12.2026 05:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01141857 USDT, Menge 51’170,32215926. Letzter Kurs 0,01229000 USDT (16.12.2026 05:06 UTC).
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,03977857 USDT, Menge 1’763,16282381. Letzter Kurs 0,04377000 USDT (16.12.2026 05:06 UTC).
- **BSV (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:26 UTC, Stop 14,98057143 USDT, Menge 48,74145667. Letzter Kurs 13,98800000 USDT (16.12.2026 05:06 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 29,54285714 USDT, Menge 21,72336028. Letzter Kurs 27,27000000 USDT (16.12.2026 05:06 UTC).
- **EIGEN (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 0,07108571 USDT, Menge 3’888,67255823. Letzter Kurs 0,06430000 USDT (16.12.2026 05:06 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:41 UTC, Stop 0,05871429 USDT, Menge 2’841,63140912. Letzter Kurs 0,06380000 USDT (16.12.2026 05:06 UTC).
- **INIT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,20208571 USDT, Menge 11,16492271. Letzter Kurs 0,16483000 USDT (16.12.2026 05:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 9,57894062. Letzter Kurs 0,07030000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11381429 USDT, Menge 3’268,97773014. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’410,29000000 USDT (16.12.2026 05:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74850000 USDT (16.12.2026 05:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09660000 USDT (16.12.2026 05:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54700000 USDT (16.12.2026 05:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,62000000 USDT (16.12.2026 05:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233600 USDT (16.12.2026 05:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04415000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09920000 USDT (16.12.2026 05:06 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06740000 USDT (16.12.2026 05:06 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:11 UTC, Stop 0,30468571 USDT, Menge 3’346,86111059. Letzter Kurs 0,32540000 USDT (16.12.2026 05:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01141857 USDT, Menge 8’814,81469469. Letzter Kurs 0,01229000 USDT (16.12.2026 05:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 12,93106847. Letzter Kurs 0,07030000 USDT (16.12.2026 05:06 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:06 UTC, Stop 0,11381429 USDT, Menge 51,63663496. Letzter Kurs 0,12200000 USDT (16.12.2026 05:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’410,29000000 USDT (16.12.2026 05:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74850000 USDT (16.12.2026 05:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09660000 USDT (16.12.2026 05:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54700000 USDT (16.12.2026 05:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’142,78000000 USDT (16.12.2026 05:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,62000000 USDT (16.12.2026 05:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’142,78000000 USDT (16.12.2026 05:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,62000000 USDT (16.12.2026 05:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’142,78000000 USDT (16.12.2026 05:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,62000000 USDT (16.12.2026 05:06 UTC).

## Letzte 15 Trades

- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 04:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09910000, Hyperliquid-Kurs 0,09896000 USDT. Stop 0,09346429 USDT aus 3 × ATR (0,00187857), Menge 33,40518520, Einsatz 3,31 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09920000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 04:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,44300000, Hyperliquid-Kurs 1,44275000 USDT. Stop 1,37464286 USDT aus 3 × ATR (0,02278571), Menge 3,75144547, Einsatz 5,41 USDT, geplantes Verlustrisiko 0,27 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,44100000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 05:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00109000, Hyperliquid-Kurs 0,00109500 USDT. Stop 0,00116500 USDT aus 3 × ATR (0,00002500), Menge 10’855,53057248, Einsatz 11,83 USDT, geplantes Verlustrisiko 0,84 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00109000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,02 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 05:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00109000, Hyperliquid-Kurs 0,00109500 USDT. Stop 0,00116500 USDT aus 3 × ATR (0,00002500), Menge 9’798,05304083, Einsatz 10,68 USDT, geplantes Verlustrisiko 0,76 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00109000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,02 USDT.
- **GALA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 05:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00105600, Hyperliquid-Kurs 0,00105400 USDT. Stop 0,00110464 USDT aus 3 × ATR (0,00001621), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00105700 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 03:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10010000, Hyperliquid-Kurs 0,09994900 USDT. Stop 0,11304286 USDT aus 3 × ATR (0,00215714), Menge 3’791,76664477, Einsatz 379,56 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,10020000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren -0,38 USDT, nach Gebühren -1,14 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 04:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,44300000, Hyperliquid-Kurs 1,44275000 USDT. Stop 1,30628571 USDT aus 3 × ATR (0,02278571), Menge 2,88214316, Einsatz 4,16 USDT, geplantes Verlustrisiko 0,40 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,44100000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 05:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00109000, Hyperliquid-Kurs 0,00109500 USDT. Stop 0,00124000 USDT aus 3 × ATR (0,00002500), Menge 16’056,84907769, Einsatz 17,50 USDT, geplantes Verlustrisiko 2,45 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00109000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,04 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 04:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,44300000, Hyperliquid-Kurs 1,44275000 USDT. Stop 1,30628571 USDT aus 3 × ATR (0,02278571), Menge 1,11366483, Einsatz 1,61 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,44100000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,01 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 05:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00109000, Hyperliquid-Kurs 0,00109500 USDT. Stop 0,00124000 USDT aus 3 × ATR (0,00002500), Menge 5’373,00224907, Einsatz 5,86 USDT, geplantes Verlustrisiko 0,82 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00109000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,01 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12200000, Hyperliquid-Kurs 0,12201500 USDT. Stop 0,11790714 USDT aus 3 × ATR (0,00136429), Menge 149,12724933, Einsatz 18,19 USDT, geplantes Verlustrisiko 0,65 USDT, Einstiegsgebühr 0,02 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12200000, Hyperliquid-Kurs 0,12201500 USDT. Stop 0,11790714 USDT aus 3 × ATR (0,00136429), Menge 59,15159285, Einsatz 7,22 USDT, geplantes Verlustrisiko 0,26 USDT, Einstiegsgebühr 0,01 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 05:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,61900000, Hyperliquid-Kurs 5,61260000 USDT. Stop 5,80178571 USDT aus 3 × ATR (0,06092857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12200000, Hyperliquid-Kurs 0,12201500 USDT. Stop 0,11381429 USDT aus 3 × ATR (0,00136429), Menge 3’268,97773014, Einsatz 398,82 USDT, geplantes Verlustrisiko 27,53 USDT, Einstiegsgebühr 0,40 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12200000, Hyperliquid-Kurs 0,12201500 USDT. Stop 0,11381429 USDT aus 3 × ATR (0,00136429), Menge 51,63663496, Einsatz 6,30 USDT, geplantes Verlustrisiko 0,43 USDT, Einstiegsgebühr 0,01 USDT.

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
