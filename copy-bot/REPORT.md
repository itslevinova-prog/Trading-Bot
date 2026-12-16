# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 02:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’609,27 USDT wert (-3,91 %, Kursstand 16.12.2026 02:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’183,73 USDT | 1,84 % | 5,74 Pp. | 234 | 310,93 USDT | 1,19× |
| a | normal | 8’779,65 USDT | -12,20 % | -8,30 Pp. | 155 | 316,97 USDT | -3,26× |
| a | aggressiv | 8’419,65 USDT | -15,80 % | -11,90 Pp. | 99 | 335,09 USDT | -4,48× |
| b | vorsichtig | 9’794,33 USDT | -2,06 % | 1,85 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’669,50 USDT | -3,31 % | 0,60 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’341,49 USDT | -6,59 % | -2,68 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’007,14 USDT | 0,07 % | 7,64 Pp. | 226 | 188,04 USDT | 0,78× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’540,36 USDT | -4,60 % | 2,97 Pp. | 160 | 197,42 USDT | -1,98× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’257,71 USDT | -7,42 % | 0,15 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’116,54 USDT | 1,17 % | 8,73 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’251,52 USDT | 2,52 % | 10,08 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’655,98 USDT | 6,56 % | 14,13 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’397,82000000 USDT (16.12.2026 02:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74490000 USDT (16.12.2026 02:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,55200000 USDT (16.12.2026 02:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00235200 USDT (16.12.2026 02:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04343000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09960000 USDT (16.12.2026 02:51 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 286,44358255. Letzter Kurs 0,01233000 USDT (16.12.2026 02:51 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:21 UTC, Stop 0,01571214 USDT, Menge 0,00000000. Letzter Kurs 0,01721000 USDT (16.12.2026 02:51 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06710000 USDT (16.12.2026 02:51 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 1’720,31027756. Letzter Kurs 0,07070000 USDT (16.12.2026 02:51 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,34277143 USDT, Menge 400,33500574. Letzter Kurs 0,32950000 USDT (16.12.2026 02:51 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,07074757 USDT, Menge 0,00000000. Letzter Kurs 0,07421100 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:51 UTC, Stop 0,11647857 USDT, Menge 10’066,14250431. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:51 UTC, Stop 0,96042857 USDT, Menge 413,10756806. Letzter Kurs 0,93000000 USDT (16.12.2026 02:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’397,82000000 USDT (16.12.2026 02:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74490000 USDT (16.12.2026 02:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,55200000 USDT (16.12.2026 02:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00235200 USDT (16.12.2026 02:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04343000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09960000 USDT (16.12.2026 02:51 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 427,37602266. Letzter Kurs 0,01233000 USDT (16.12.2026 02:51 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06710000 USDT (16.12.2026 02:51 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 3’238,52644980. Letzter Kurs 0,07070000 USDT (16.12.2026 02:51 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,34277143 USDT, Menge 765,13646486. Letzter Kurs 0,32950000 USDT (16.12.2026 02:51 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,07074757 USDT, Menge 0,00000000. Letzter Kurs 0,07421100 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:51 UTC, Stop 0,11647857 USDT, Menge 12’194,61970023. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’397,82000000 USDT (16.12.2026 02:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74490000 USDT (16.12.2026 02:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04343000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09960000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 02:51 UTC, Stop 0,11647857 USDT, Menge 442,39396134. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’869,39000000 USDT (16.12.2026 02:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’869,39000000 USDT (16.12.2026 02:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’869,39000000 USDT (16.12.2026 02:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’397,82000000 USDT (16.12.2026 02:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74490000 USDT (16.12.2026 02:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09660000 USDT (16.12.2026 02:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,55200000 USDT (16.12.2026 02:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,42000000 USDT (16.12.2026 02:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00235200 USDT (16.12.2026 02:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04343000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09960000 USDT (16.12.2026 02:51 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,06112000 USDT (16.12.2026 02:51 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00291000 USDT (16.12.2026 02:51 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 27’067,37669891. Letzter Kurs 0,01233000 USDT (16.12.2026 02:51 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:21 UTC, Stop 0,01442429 USDT, Menge 8’659,92626423. Letzter Kurs 0,01721000 USDT (16.12.2026 02:51 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 6’682,99037937. Letzter Kurs 0,07070000 USDT (16.12.2026 02:51 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,35614286 USDT, Menge 1’825,67071652. Letzter Kurs 0,32950000 USDT (16.12.2026 02:51 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,06745014 USDT, Menge 7’520,01119219. Letzter Kurs 0,07421100 USDT (16.12.2026 02:51 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,05780000 USDT, Menge 7’428,00736576. Letzter Kurs 0,06440000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:51 UTC, Stop 0,11165714 USDT, Menge 5’067,14476138. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:51 UTC, Stop 0,99085714 USDT, Menge 735,75053003. Letzter Kurs 0,93000000 USDT (16.12.2026 02:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’397,82000000 USDT (16.12.2026 02:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74490000 USDT (16.12.2026 02:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09660000 USDT (16.12.2026 02:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,55200000 USDT (16.12.2026 02:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,42000000 USDT (16.12.2026 02:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00235200 USDT (16.12.2026 02:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04343000 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09960000 USDT (16.12.2026 02:51 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 363,43648045. Letzter Kurs 0,01233000 USDT (16.12.2026 02:51 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06710000 USDT (16.12.2026 02:51 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 1’634,69054224. Letzter Kurs 0,07070000 USDT (16.12.2026 02:51 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,35614286 USDT, Menge 391,31021660. Letzter Kurs 0,32950000 USDT (16.12.2026 02:51 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 02:41 UTC, Stop 0,06745014 USDT, Menge 0,00000000. Letzter Kurs 0,07421100 USDT (16.12.2026 02:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:51 UTC, Stop 0,11165714 USDT, Menge 8’052,35852939. Letzter Kurs 0,12130000 USDT (16.12.2026 02:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’397,82000000 USDT (16.12.2026 02:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74490000 USDT (16.12.2026 02:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09660000 USDT (16.12.2026 02:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,55200000 USDT (16.12.2026 02:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’869,39000000 USDT (16.12.2026 02:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,42000000 USDT (16.12.2026 02:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’869,39000000 USDT (16.12.2026 02:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,42000000 USDT (16.12.2026 02:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’869,39000000 USDT (16.12.2026 02:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,42000000 USDT (16.12.2026 02:51 UTC).

## Letzte 15 Trades

- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80300000, Hyperliquid-Kurs 1,79960000 USDT. Stop 1,87478571 USDT aus 3 × ATR (0,02392857), Menge 505,14787330, Einsatz 910,78 USDT, geplantes Verlustrisiko 38,12 USDT, Einstiegsgebühr 0,91 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,83400000 USDT, Gebühr 0,93 USDT, Ergebnis vor Gebühren -15,66 USDT, nach Gebühren -17,50 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,10610000 USDT aus 3 × ATR (0,00240000), Menge 6’948,45359479, Einsatz 687,20 USDT, geplantes Verlustrisiko 51,45 USDT, Einstiegsgebühr 0,69 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09940000 USDT, Gebühr 0,69 USDT, Ergebnis vor Gebühren -3,47 USDT, nach Gebühren -4,85 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34940000, Hyperliquid-Kurs 0,34940000 USDT. Stop 0,36626429 USDT aus 3 × ATR (0,00562143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,35270000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00189600, Hyperliquid-Kurs 0,00189200 USDT. Stop 0,00196629 USDT aus 3 × ATR (0,00002343), Menge 5’564,88808998, Einsatz 10,55 USDT, geplantes Verlustrisiko 0,41 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00191300 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,09 USDT, nach Gebühren -0,12 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80300000, Hyperliquid-Kurs 1,79960000 USDT. Stop 1,87478571 USDT aus 3 × ATR (0,02392857), Menge 162,50599107, Einsatz 293,00 USDT, geplantes Verlustrisiko 12,26 USDT, Einstiegsgebühr 0,29 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,83400000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -5,04 USDT, nach Gebühren -5,63 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,10610000 USDT aus 3 × ATR (0,00240000), Menge 11’975,91296924, Einsatz 1’184,42 USDT, geplantes Verlustrisiko 88,68 USDT, Einstiegsgebühr 1,18 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09940000 USDT, Gebühr 1,19 USDT, Ergebnis vor Gebühren -5,99 USDT, nach Gebühren -8,36 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00189600, Hyperliquid-Kurs 0,00189200 USDT. Stop 0,00196629 USDT aus 3 × ATR (0,00002343), Menge 5’137,18615563, Einsatz 9,74 USDT, geplantes Verlustrisiko 0,38 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00191300 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,09 USDT, nach Gebühren -0,11 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,10610000 USDT aus 3 × ATR (0,00240000), Menge 546,44681617, Einsatz 54,04 USDT, geplantes Verlustrisiko 4,05 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09940000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,27 USDT, nach Gebühren -0,38 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80300000, Hyperliquid-Kurs 1,79960000 USDT. Stop 1,94657143 USDT aus 3 × ATR (0,02392857), Menge 344,31222440, Einsatz 620,79 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,62 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,83400000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren -10,67 USDT, nach Gebühren -11,93 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,11330000 USDT aus 3 × ATR (0,00240000), Menge 3’459,78972848, Einsatz 342,17 USDT, geplantes Verlustrisiko 50,56 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09940000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -1,73 USDT, nach Gebühren -2,42 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00189600, Hyperliquid-Kurs 0,00189200 USDT. Stop 0,00203657 USDT aus 3 × ATR (0,00002343), Menge 183’221,72927687, Einsatz 347,39 USDT, geplantes Verlustrisiko 26,48 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00191300 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren -3,11 USDT, nach Gebühren -3,81 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80300000, Hyperliquid-Kurs 1,79960000 USDT. Stop 1,94657143 USDT aus 3 × ATR (0,02392857), Menge 177,99335155, Einsatz 320,92 USDT, geplantes Verlustrisiko 26,22 USDT, Einstiegsgebühr 0,32 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,83400000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren -5,52 USDT, nach Gebühren -6,17 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,11330000 USDT aus 3 × ATR (0,00240000), Menge 6’595,24580893, Einsatz 652,27 USDT, geplantes Verlustrisiko 96,37 USDT, Einstiegsgebühr 0,65 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09940000 USDT, Gebühr 0,66 USDT, Ergebnis vor Gebühren -3,30 USDT, nach Gebühren -4,61 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00189600, Hyperliquid-Kurs 0,00189200 USDT. Stop 0,00203657 USDT aus 3 × ATR (0,00002343), Menge 3’821,87329439, Einsatz 7,25 USDT, geplantes Verlustrisiko 0,55 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00191300 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,06 USDT, nach Gebühren -0,08 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00189600, Hyperliquid-Kurs 0,00189200 USDT. Stop 0,00203657 USDT aus 3 × ATR (0,00002343), Menge 119,19362124, Einsatz 0,23 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00191300 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.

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
