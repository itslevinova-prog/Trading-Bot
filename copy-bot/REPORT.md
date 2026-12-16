# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 02:41 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’601,41 USDT wert (-3,99 %, Kursstand 16.12.2026 02:41 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’190,67 USDT | 1,91 % | 5,89 Pp. | 230 | 307,70 USDT | 1,27× |
| a | normal | 8’788,74 USDT | -12,11 % | -8,13 Pp. | 152 | 314,00 USDT | -3,25× |
| a | aggressiv | 8’422,14 USDT | -15,78 % | -11,79 Pp. | 98 | 334,98 USDT | -4,48× |
| b | vorsichtig | 9’795,47 USDT | -2,05 % | 1,94 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’671,75 USDT | -3,28 % | 0,70 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’345,87 USDT | -6,54 % | -2,56 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’013,72 USDT | 0,14 % | 7,78 Pp. | 223 | 185,42 USDT | 0,88× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’545,59 USDT | -4,54 % | 3,10 Pp. | 157 | 195,46 USDT | -1,96× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’264,68 USDT | -7,35 % | 0,29 Pp. | 111 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’117,68 USDT | 1,18 % | 8,82 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’253,83 USDT | 2,54 % | 10,18 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’660,43 USDT | 6,60 % | 14,25 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’395,74000000 USDT (16.12.2026 02:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74510000 USDT (16.12.2026 02:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54900000 USDT (16.12.2026 02:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00235800 USDT (16.12.2026 02:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04341000 USDT (16.12.2026 02:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12120000 USDT (16.12.2026 02:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09960000 USDT (16.12.2026 02:41 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,83600000 USDT (16.12.2026 02:41 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 6’948,45359479. Letzter Kurs 0,09970000 USDT (16.12.2026 02:41 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 286,44358255. Letzter Kurs 0,01235000 USDT (16.12.2026 02:41 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,36626429 USDT, Menge 0,00000000. Letzter Kurs 0,35280000 USDT (16.12.2026 02:41 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:21 UTC, Stop 0,01571214 USDT, Menge 0,00000000. Letzter Kurs 0,01712000 USDT (16.12.2026 02:41 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06690000 USDT (16.12.2026 02:41 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00196629 USDT, Menge 5’564,88808998. Letzter Kurs 0,00191600 USDT (16.12.2026 02:41 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 1’720,31027756. Letzter Kurs 0,07080000 USDT (16.12.2026 02:41 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,34277143 USDT, Menge 400,33500574. Letzter Kurs 0,32940000 USDT (16.12.2026 02:41 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,07074757 USDT, Menge 0,00000000. Letzter Kurs 0,07404500 USDT (16.12.2026 02:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’395,74000000 USDT (16.12.2026 02:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74510000 USDT (16.12.2026 02:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54900000 USDT (16.12.2026 02:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00235800 USDT (16.12.2026 02:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04341000 USDT (16.12.2026 02:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12120000 USDT (16.12.2026 02:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09960000 USDT (16.12.2026 02:41 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,83600000 USDT (16.12.2026 02:41 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 11’975,91296924. Letzter Kurs 0,09970000 USDT (16.12.2026 02:41 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 427,37602266. Letzter Kurs 0,01235000 USDT (16.12.2026 02:41 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06690000 USDT (16.12.2026 02:41 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00196629 USDT, Menge 5’137,18615563. Letzter Kurs 0,00191600 USDT (16.12.2026 02:41 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 3’238,52644980. Letzter Kurs 0,07080000 USDT (16.12.2026 02:41 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,34277143 USDT, Menge 765,13646486. Letzter Kurs 0,32940000 USDT (16.12.2026 02:41 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,07074757 USDT, Menge 0,00000000. Letzter Kurs 0,07404500 USDT (16.12.2026 02:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’395,74000000 USDT (16.12.2026 02:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74510000 USDT (16.12.2026 02:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04341000 USDT (16.12.2026 02:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12120000 USDT (16.12.2026 02:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09960000 USDT (16.12.2026 02:41 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 546,44681617. Letzter Kurs 0,09970000 USDT (16.12.2026 02:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’832,67000000 USDT (16.12.2026 02:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’832,67000000 USDT (16.12.2026 02:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’832,67000000 USDT (16.12.2026 02:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’395,74000000 USDT (16.12.2026 02:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74510000 USDT (16.12.2026 02:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09670000 USDT (16.12.2026 02:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54900000 USDT (16.12.2026 02:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,36000000 USDT (16.12.2026 02:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00235800 USDT (16.12.2026 02:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04341000 USDT (16.12.2026 02:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12120000 USDT (16.12.2026 02:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09960000 USDT (16.12.2026 02:41 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,06001000 USDT (16.12.2026 02:41 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,83600000 USDT (16.12.2026 02:41 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00290000 USDT (16.12.2026 02:41 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 3’459,78972848. Letzter Kurs 0,09970000 USDT (16.12.2026 02:41 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 27’067,37669891. Letzter Kurs 0,01235000 USDT (16.12.2026 02:41 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:21 UTC, Stop 0,01442429 USDT, Menge 8’659,92626423. Letzter Kurs 0,01712000 USDT (16.12.2026 02:41 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00203657 USDT, Menge 183’221,72927687. Letzter Kurs 0,00191600 USDT (16.12.2026 02:41 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 6’682,99037937. Letzter Kurs 0,07080000 USDT (16.12.2026 02:41 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,35614286 USDT, Menge 1’825,67071652. Letzter Kurs 0,32940000 USDT (16.12.2026 02:41 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,06745014 USDT, Menge 7’520,01119219. Letzter Kurs 0,07404500 USDT (16.12.2026 02:41 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,05780000 USDT, Menge 7’428,00736576. Letzter Kurs 0,06440000 USDT (16.12.2026 02:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’395,74000000 USDT (16.12.2026 02:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74510000 USDT (16.12.2026 02:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09670000 USDT (16.12.2026 02:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54900000 USDT (16.12.2026 02:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,36000000 USDT (16.12.2026 02:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00235800 USDT (16.12.2026 02:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04341000 USDT (16.12.2026 02:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12120000 USDT (16.12.2026 02:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09960000 USDT (16.12.2026 02:41 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,83600000 USDT (16.12.2026 02:41 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 6’595,24580893. Letzter Kurs 0,09970000 USDT (16.12.2026 02:41 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 363,43648045. Letzter Kurs 0,01235000 USDT (16.12.2026 02:41 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06690000 USDT (16.12.2026 02:41 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00203657 USDT, Menge 3’821,87329439. Letzter Kurs 0,00191600 USDT (16.12.2026 02:41 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 1’634,69054224. Letzter Kurs 0,07080000 USDT (16.12.2026 02:41 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,35614286 USDT, Menge 391,31021660. Letzter Kurs 0,32940000 USDT (16.12.2026 02:41 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,06745014 USDT, Menge 0,00000000. Letzter Kurs 0,07404500 USDT (16.12.2026 02:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’395,74000000 USDT (16.12.2026 02:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74510000 USDT (16.12.2026 02:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09670000 USDT (16.12.2026 02:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54900000 USDT (16.12.2026 02:41 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00203657 USDT, Menge 119,19362124. Letzter Kurs 0,00191600 USDT (16.12.2026 02:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’832,67000000 USDT (16.12.2026 02:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,36000000 USDT (16.12.2026 02:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’832,67000000 USDT (16.12.2026 02:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,36000000 USDT (16.12.2026 02:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’832,67000000 USDT (16.12.2026 02:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,36000000 USDT (16.12.2026 02:41 UTC).

## Letzte 15 Trades

- **BIO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01114000, Hyperliquid-Kurs 0,01112700 USDT. Stop 0,01158571 USDT aus 3 × ATR (0,00014857), Menge 13’709,48879777, Einsatz 152,72 USDT, geplantes Verlustrisiko 6,42 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01124000 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren -1,37 USDT, nach Gebühren -1,68 USDT.
- **BIO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01114000, Hyperliquid-Kurs 0,01112700 USDT. Stop 0,01158571 USDT aus 3 × ATR (0,00014857), Menge 24’684,62388051, Einsatz 274,99 USDT, geplantes Verlustrisiko 11,56 USDT, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01124000 USDT, Gebühr 0,28 USDT, Ergebnis vor Gebühren -2,47 USDT, nach Gebühren -3,02 USDT.
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,54000000, Hyperliquid-Kurs 4,53290000 USDT. Stop 4,86142857 USDT aus 3 × ATR (0,05357143), Menge 25,42873815, Einsatz 115,45 USDT, geplantes Verlustrisiko 8,41 USDT, Einstiegsgebühr 0,12 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,64000000 USDT, Gebühr 0,12 USDT, Ergebnis vor Gebühren -2,54 USDT, nach Gebühren -2,78 USDT.
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01114000, Hyperliquid-Kurs 0,01112700 USDT. Stop 0,01203143 USDT aus 3 × ATR (0,00014857), Menge 55’050,68734302, Einsatz 613,26 USDT, geplantes Verlustrisiko 50,35 USDT, Einstiegsgebühr 0,61 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01124000 USDT, Gebühr 0,62 USDT, Ergebnis vor Gebühren -5,51 USDT, nach Gebühren -6,74 USDT.
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12360000, Hyperliquid-Kurs 0,12349000 USDT. Stop 0,13572857 USDT aus 3 × ATR (0,00202143), Menge 4’064,01775672, Einsatz 502,31 USDT, geplantes Verlustrisiko 50,34 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12430000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren -2,84 USDT, nach Gebühren -3,85 USDT.
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 27,04000000, Hyperliquid-Kurs 27,01650000 USDT. Stop 24,75571429 USDT aus 3 × ATR (0,38071429), Menge 16,05132456, Einsatz 434,03 USDT, geplantes Verlustrisiko 37,50 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 27,18000000 USDT, Gebühr 0,44 USDT, Ergebnis vor Gebühren 2,25 USDT, nach Gebühren 1,38 USDT.
- **BIO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01114000, Hyperliquid-Kurs 0,01112700 USDT. Stop 0,01203143 USDT aus 3 × ATR (0,00014857), Menge 13’478,04101813, Einsatz 150,15 USDT, geplantes Verlustrisiko 12,33 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 16.12.2026 02:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01124000 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren -1,35 USDT, nach Gebühren -1,65 USDT.
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32940000, Hyperliquid-Kurs 0,32920000 USDT. Stop 0,34277143 USDT aus 3 × ATR (0,00445714), Menge 400,33500574, Einsatz 131,87 USDT, geplantes Verlustrisiko 5,62 USDT, Einstiegsgebühr 0,13 USDT.
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07404500 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07074757 USDT aus 3 × ATR (0,00109914), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **APT (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32940000, Hyperliquid-Kurs 0,32920000 USDT. Stop 0,34277143 USDT aus 3 × ATR (0,00445714), Menge 765,13646486, Einsatz 252,04 USDT, geplantes Verlustrisiko 10,75 USDT, Einstiegsgebühr 0,25 USDT.
- **CC (Krypto, Hyperliquid), steigend · a/normal**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07404500 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07074757 USDT aus 3 × ATR (0,00109914), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32940000, Hyperliquid-Kurs 0,32920000 USDT. Stop 0,35614286 USDT aus 3 × ATR (0,00445714), Menge 1’825,67071652, Einsatz 601,38 USDT, geplantes Verlustrisiko 50,08 USDT, Einstiegsgebühr 0,60 USDT.
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07404500 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,06745014 USDT aus 3 × ATR (0,00109914), Menge 7’520,01119219, Einsatz 556,82 USDT, geplantes Verlustrisiko 50,07 USDT, Einstiegsgebühr 0,25 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06440000, Hyperliquid-Kurs 0,06440000 USDT. Stop 0,05780000 USDT aus 3 × ATR (0,00110000), Menge 7’428,00736576, Einsatz 478,36 USDT, geplantes Verlustrisiko 49,93 USDT, Einstiegsgebühr 0,48 USDT.
- **APT (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 02:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32940000, Hyperliquid-Kurs 0,32920000 USDT. Stop 0,35614286 USDT aus 3 × ATR (0,00445714), Menge 391,31021660, Einsatz 128,90 USDT, geplantes Verlustrisiko 10,73 USDT, Einstiegsgebühr 0,13 USDT.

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
