# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 01:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’536,36 USDT wert (-4,64 %, Kursstand 16.12.2026 01:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’306,83 USDT | 3,07 % | 7,70 Pp. | 220 | 302,68 USDT | 1,29× |
| a | normal | 8’880,82 USDT | -11,19 % | -6,56 Pp. | 143 | 305,25 USDT | -3,35× |
| a | aggressiv | 8’472,70 USDT | -15,27 % | -10,64 Pp. | 96 | 334,76 USDT | -4,48× |
| b | vorsichtig | 9’804,88 USDT | -1,95 % | 2,69 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’690,38 USDT | -3,10 % | 1,54 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’382,04 USDT | -6,18 % | -1,54 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’129,14 USDT | 1,29 % | 9,56 Pp. | 194 | 165,53 USDT | 1,14× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’649,73 USDT | -3,50 % | 4,77 Pp. | 144 | 190,65 USDT | -2,01× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’325,09 USDT | -6,75 % | 1,52 Pp. | 109 | 227,25 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’129,84 USDT | 1,30 % | 9,57 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’278,40 USDT | 2,78 % | 11,05 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’708,35 USDT | 7,08 % | 15,35 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’389,07000000 USDT (16.12.2026 01:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73960000 USDT (16.12.2026 01:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53800000 USDT (16.12.2026 01:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231900 USDT (16.12.2026 01:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04333000 USDT (16.12.2026 01:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12030000 USDT (16.12.2026 01:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09650000 USDT (16.12.2026 01:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,81300000 USDT (16.12.2026 01:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:16 UTC, Stop 0,95292857 USDT, Menge 1’087,22514077. Letzter Kurs 0,92400000 USDT (16.12.2026 01:16 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 01:16 UTC, Stop 0,05883571 USDT, Menge 0,00000000. Letzter Kurs 0,06130000 USDT (16.12.2026 01:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’389,07000000 USDT (16.12.2026 01:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73960000 USDT (16.12.2026 01:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53800000 USDT (16.12.2026 01:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231900 USDT (16.12.2026 01:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04333000 USDT (16.12.2026 01:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12030000 USDT (16.12.2026 01:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09650000 USDT (16.12.2026 01:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,81300000 USDT (16.12.2026 01:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:16 UTC, Stop 0,95292857 USDT, Menge 1’878,43954782. Letzter Kurs 0,92400000 USDT (16.12.2026 01:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’389,07000000 USDT (16.12.2026 01:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73960000 USDT (16.12.2026 01:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04333000 USDT (16.12.2026 01:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12030000 USDT (16.12.2026 01:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09650000 USDT (16.12.2026 01:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:16 UTC, Stop 0,95292857 USDT, Menge 58,42796211. Letzter Kurs 0,92400000 USDT (16.12.2026 01:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’528,93000000 USDT (16.12.2026 01:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’528,93000000 USDT (16.12.2026 01:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’528,93000000 USDT (16.12.2026 01:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’389,07000000 USDT (16.12.2026 01:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73960000 USDT (16.12.2026 01:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09630000 USDT (16.12.2026 01:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53800000 USDT (16.12.2026 01:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,57000000 USDT (16.12.2026 01:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231900 USDT (16.12.2026 01:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04333000 USDT (16.12.2026 01:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12030000 USDT (16.12.2026 01:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09650000 USDT (16.12.2026 01:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05865000 USDT (16.12.2026 01:16 UTC).
- **SYRUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,07155714 USDT, Menge 115,72136517. Letzter Kurs 0,06410000 USDT (16.12.2026 01:16 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:46 UTC, Stop 0,62714286 USDT, Menge 517,09585037. Letzter Kurs 0,70200000 USDT (16.12.2026 01:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,81300000 USDT (16.12.2026 01:16 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,00403286 USDT, Menge 131’533,28603295. Letzter Kurs 0,00435000 USDT (16.12.2026 01:16 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,56000000 USDT (16.12.2026 01:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,11320000 USDT, Menge 3’471,36291292. Letzter Kurs 0,09860000 USDT (16.12.2026 01:16 UTC).
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,07916729 USDT, Menge 7’584,50889222. Letzter Kurs 0,07274700 USDT (16.12.2026 01:16 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,08264286 USDT, Menge 498,09747013. Letzter Kurs 0,09630000 USDT (16.12.2026 01:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00200200 USDT, Menge 349’751,18993656. Letzter Kurs 0,00185900 USDT (16.12.2026 01:16 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00289000 USDT (16.12.2026 01:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 12,08307143 USDT, Menge 14,59867729. Letzter Kurs 13,80050000 USDT (16.12.2026 01:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:16 UTC, Stop 0,98185714 USDT, Menge 549,91581654. Letzter Kurs 0,92400000 USDT (16.12.2026 01:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’389,07000000 USDT (16.12.2026 01:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73960000 USDT (16.12.2026 01:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09630000 USDT (16.12.2026 01:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53800000 USDT (16.12.2026 01:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,57000000 USDT (16.12.2026 01:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231900 USDT (16.12.2026 01:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04333000 USDT (16.12.2026 01:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12030000 USDT (16.12.2026 01:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09650000 USDT (16.12.2026 01:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,81300000 USDT (16.12.2026 01:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:01 UTC, Stop 0,11320000 USDT, Menge 21,57540556. Letzter Kurs 0,09860000 USDT (16.12.2026 01:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:16 UTC, Stop 0,98185714 USDT, Menge 1’039,16532705. Letzter Kurs 0,92400000 USDT (16.12.2026 01:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’389,07000000 USDT (16.12.2026 01:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73960000 USDT (16.12.2026 01:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09630000 USDT (16.12.2026 01:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53800000 USDT (16.12.2026 01:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 01:16 UTC, Stop 0,10901429 USDT, Menge 17,97654309. Letzter Kurs 0,09650000 USDT (16.12.2026 01:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’528,93000000 USDT (16.12.2026 01:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,57000000 USDT (16.12.2026 01:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’528,93000000 USDT (16.12.2026 01:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,57000000 USDT (16.12.2026 01:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’528,93000000 USDT (16.12.2026 01:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,57000000 USDT (16.12.2026 01:16 UTC).

## Letzte 15 Trades

- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04514286 USDT aus 3 × ATR (0,00078571), Menge 21’076,32851249, Einsatz 1’001,13 USDT, geplantes Verlustrisiko 51,63 USDT, Einstiegsgebühr 1,00 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 1,01 USDT, Ergebnis vor Gebühren 10,54 USDT, nach Gebühren 8,53 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04514286 USDT aus 3 × ATR (0,00078571), Menge 36’266,24291464, Einsatz 1’722,65 USDT, geplantes Verlustrisiko 88,84 USDT, Einstiegsgebühr 1,72 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 1,74 USDT, Ergebnis vor Gebühren 18,13 USDT, nach Gebühren 14,67 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04514286 USDT aus 3 × ATR (0,00078571), Menge 1’126,98999897, Einsatz 53,53 USDT, geplantes Verlustrisiko 2,76 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,56 USDT, nach Gebühren 0,46 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04278571 USDT aus 3 × ATR (0,00078571), Menge 10’558,05486555, Einsatz 501,51 USDT, geplantes Verlustrisiko 50,73 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 5,28 USDT, nach Gebühren 4,27 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04278571 USDT aus 3 × ATR (0,00078571), Menge 20’107,64666275, Einsatz 955,11 USDT, geplantes Verlustrisiko 96,61 USDT, Einstiegsgebühr 0,96 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 0,97 USDT, Ergebnis vor Gebühren 10,05 USDT, nach Gebühren 8,13 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04278571 USDT aus 3 × ATR (0,00078571), Menge 36,21269487, Einsatz 1,72 USDT, geplantes Verlustrisiko 0,17 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04800000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,01 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,95292857 USDT aus 3 × ATR (0,00964286), Menge 1’087,22514077, Einsatz 1’004,60 USDT, geplantes Verlustrisiko 33,49 USDT, Einstiegsgebühr 1,00 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06130000, Hyperliquid-Kurs 0,06135000 USDT. Stop 0,05883571 USDT aus 3 × ATR (0,00082143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,95292857 USDT aus 3 × ATR (0,00964286), Menge 1’878,43954782, Einsatz 1’735,68 USDT, geplantes Verlustrisiko 57,87 USDT, Einstiegsgebühr 1,74 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,95292857 USDT aus 3 × ATR (0,00964286), Menge 58,42796211, Einsatz 53,99 USDT, geplantes Verlustrisiko 1,80 USDT, Einstiegsgebühr 0,05 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,98185714 USDT aus 3 × ATR (0,00964286), Menge 549,91581654, Einsatz 508,12 USDT, geplantes Verlustrisiko 32,86 USDT, Einstiegsgebühr 0,51 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92400000, Hyperliquid-Kurs 0,92190000 USDT. Stop 0,98185714 USDT aus 3 × ATR (0,00964286), Menge 1’039,16532705, Einsatz 960,19 USDT, geplantes Verlustrisiko 62,10 USDT, Einstiegsgebühr 0,96 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09650000, Hyperliquid-Kurs 0,09636000 USDT. Stop 0,10901429 USDT aus 3 × ATR (0,00208571), Menge 17,97654309, Einsatz 1,73 USDT, geplantes Verlustrisiko 0,23 USDT, Einstiegsgebühr 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92500000, Hyperliquid-Kurs 0,92440000 USDT. Stop 0,89628571 USDT aus 3 × ATR (0,00957143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92600000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,08060000, Hyperliquid-Kurs 0,08058000 USDT. Stop 0,07340000 USDT aus 3 × ATR (0,00120000), Menge 6’894,21079959, Einsatz 555,67 USDT, geplantes Verlustrisiko 50,70 USDT, Einstiegsgebühr 0,56 USDT.
  - Ausstieg 16.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,08100000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren 2,76 USDT, nach Gebühren 1,64 USDT.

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
