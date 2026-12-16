# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 03:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’598,73 USDT wert (-4,01 %, Kursstand 16.12.2026 03:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’168,38 USDT | 1,68 % | 5,70 Pp. | 244 | 316,96 USDT | 1,19× |
| a | normal | 8’764,14 USDT | -12,36 % | -8,35 Pp. | 161 | 320,94 USDT | -3,20× |
| a | aggressiv | 8’398,61 USDT | -16,01 % | -12,00 Pp. | 100 | 335,19 USDT | -4,47× |
| b | vorsichtig | 9’795,85 USDT | -2,04 % | 1,97 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’672,52 USDT | -3,27 % | 0,74 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’347,35 USDT | -6,53 % | -2,51 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’985,26 USDT | -0,15 % | 7,52 Pp. | 238 | 199,46 USDT | 0,69× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’524,34 USDT | -4,76 % | 2,91 Pp. | 166 | 199,89 USDT | -1,94× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’245,06 USDT | -7,55 % | 0,12 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’113,67 USDT | 1,14 % | 8,81 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’245,66 USDT | 2,46 % | 10,13 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’643,84 USDT | 6,44 % | 14,11 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’400,35000000 USDT (16.12.2026 03:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74660000 USDT (16.12.2026 03:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,55200000 USDT (16.12.2026 03:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00235300 USDT (16.12.2026 03:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04404000 USDT (16.12.2026 03:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12180000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06720000 USDT (16.12.2026 03:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 1’720,31027756. Letzter Kurs 0,07110000 USDT (16.12.2026 03:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 3’851,09699160. Letzter Kurs 0,32980000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,09342857 USDT, Menge 4’741,72971555. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’400,35000000 USDT (16.12.2026 03:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74660000 USDT (16.12.2026 03:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,55200000 USDT (16.12.2026 03:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00235300 USDT (16.12.2026 03:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04404000 USDT (16.12.2026 03:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12180000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06720000 USDT (16.12.2026 03:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 3’238,52644980. Letzter Kurs 0,07110000 USDT (16.12.2026 03:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 5’267,82240400. Letzter Kurs 0,32980000 USDT (16.12.2026 03:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’400,35000000 USDT (16.12.2026 03:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74660000 USDT (16.12.2026 03:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04404000 USDT (16.12.2026 03:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12180000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 163,05617035. Letzter Kurs 0,32980000 USDT (16.12.2026 03:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’820,19000000 USDT (16.12.2026 03:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’820,19000000 USDT (16.12.2026 03:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’820,19000000 USDT (16.12.2026 03:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’400,35000000 USDT (16.12.2026 03:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74660000 USDT (16.12.2026 03:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09660000 USDT (16.12.2026 03:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,55200000 USDT (16.12.2026 03:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,82000000 USDT (16.12.2026 03:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00235300 USDT (16.12.2026 03:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04404000 USDT (16.12.2026 03:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12180000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00291000 USDT (16.12.2026 03:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 6’682,99037937. Letzter Kurs 0,07110000 USDT (16.12.2026 03:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:41 UTC, Stop 0,05780000 USDT, Menge 7’428,00736576. Letzter Kurs 0,06460000 USDT (16.12.2026 03:11 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:01 UTC, Stop 0,01209143 USDT, Menge 0,00000000. Letzter Kurs 0,01127000 USDT (16.12.2026 03:11 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:06 UTC, Stop 0,98971429 USDT, Menge 364,68367936. Letzter Kurs 0,93100000 USDT (16.12.2026 03:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,30468571 USDT, Menge 1’939,54485935. Letzter Kurs 0,32980000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,08755714 USDT, Menge 4’185,99287070. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 5,96985714 USDT, Menge 125,02377414. Letzter Kurs 5,58200000 USDT (16.12.2026 03:11 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01727000 USDT (16.12.2026 03:11 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,11280000 USDT, Menge 4’182,71919797. Letzter Kurs 0,12450000 USDT (16.12.2026 03:11 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,00097086 USDT, Menge 273’067,25525829. Letzter Kurs 0,00106600 USDT (16.12.2026 03:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’400,35000000 USDT (16.12.2026 03:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74660000 USDT (16.12.2026 03:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09660000 USDT (16.12.2026 03:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,55200000 USDT (16.12.2026 03:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,82000000 USDT (16.12.2026 03:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00235300 USDT (16.12.2026 03:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04404000 USDT (16.12.2026 03:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12180000 USDT (16.12.2026 03:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09930000 USDT (16.12.2026 03:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06720000 USDT (16.12.2026 03:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 1’634,69054224. Letzter Kurs 0,07110000 USDT (16.12.2026 03:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:11 UTC, Stop 0,30468571 USDT, Menge 3’346,86111059. Letzter Kurs 0,32980000 USDT (16.12.2026 03:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’400,35000000 USDT (16.12.2026 03:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74660000 USDT (16.12.2026 03:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09660000 USDT (16.12.2026 03:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,55200000 USDT (16.12.2026 03:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’820,19000000 USDT (16.12.2026 03:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,82000000 USDT (16.12.2026 03:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’820,19000000 USDT (16.12.2026 03:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,82000000 USDT (16.12.2026 03:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’820,19000000 USDT (16.12.2026 03:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,82000000 USDT (16.12.2026 03:11 UTC).

## Letzte 15 Trades

- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01181857 USDT aus 3 × ATR (0,00016714), Menge 286,44358255, Einsatz 3,53 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12120500 USDT. Stop 0,11647857 USDT aus 3 × ATR (0,00160714), Menge 10’066,14250431, Einsatz 1’221,02 USDT, geplantes Verlustrisiko 50,93 USDT, Einstiegsgebühr 1,22 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12180000 USDT, Gebühr 1,23 USDT, Ergebnis vor Gebühren 5,03 USDT, nach Gebühren 2,59 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 03:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00444000, Hyperliquid-Kurs 0,00442500 USDT. Stop 0,00467143 USDT aus 3 × ATR (0,00007714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00445000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 03:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190700, Hyperliquid-Kurs 0,00190300 USDT. Stop 0,00198050 USDT aus 3 × ATR (0,00002450), Menge 266’169,24280201, Einsatz 507,58 USDT, geplantes Verlustrisiko 20,60 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00190300 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 1,06 USDT, nach Gebühren 0,05 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01181857 USDT aus 3 × ATR (0,00016714), Menge 427,37602266, Einsatz 5,27 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 02:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12120500 USDT. Stop 0,11647857 USDT aus 3 × ATR (0,00160714), Menge 12’194,61970023, Einsatz 1’479,21 USDT, geplantes Verlustrisiko 61,70 USDT, Einstiegsgebühr 1,48 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12180000 USDT, Gebühr 1,49 USDT, Ergebnis vor Gebühren 6,10 USDT, nach Gebühren 3,13 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 03:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190700, Hyperliquid-Kurs 0,00190300 USDT. Stop 0,00198050 USDT aus 3 × ATR (0,00002450), Menge 126’435,44914265, Einsatz 241,11 USDT, geplantes Verlustrisiko 9,78 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00190300 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren 0,51 USDT, nach Gebühren 0,02 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 02:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12120500 USDT. Stop 0,11647857 USDT aus 3 × ATR (0,00160714), Menge 442,39396134, Einsatz 53,66 USDT, geplantes Verlustrisiko 2,24 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12180000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,22 USDT, nach Gebühren 0,11 USDT.
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,05859000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,06758143 USDT aus 3 × ATR (0,00149857), Menge 5’604,81003770, Einsatz 328,39 USDT, geplantes Verlustrisiko 50,71 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06096000 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren -13,28 USDT, nach Gebühren -13,58 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01131714 USDT aus 3 × ATR (0,00016714), Menge 27’067,37669891, Einsatz 333,47 USDT, geplantes Verlustrisiko 27,78 USDT, Einstiegsgebühr 0,33 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren -0,81 USDT, nach Gebühren -1,48 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12130000, Hyperliquid-Kurs 0,12120500 USDT. Stop 0,11165714 USDT aus 3 × ATR (0,00160714), Menge 5’067,14476138, Einsatz 614,64 USDT, geplantes Verlustrisiko 50,04 USDT, Einstiegsgebühr 0,61 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12180000 USDT, Gebühr 0,62 USDT, Ergebnis vor Gebühren 2,53 USDT, nach Gebühren 1,30 USDT.
- **AR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,83500000, Hyperliquid-Kurs 1,83280000 USDT. Stop 1,69142857 USDT aus 3 × ATR (0,02392857), Menge 318,32141193, Einsatz 584,12 USDT, geplantes Verlustrisiko 46,82 USDT, Einstiegsgebühr 0,58 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,83300000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren -0,64 USDT, nach Gebühren -1,80 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 03:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00444000, Hyperliquid-Kurs 0,00442500 USDT. Stop 0,00490286 USDT aus 3 × ATR (0,00007714), Menge 96’385,94336664, Einsatz 427,95 USDT, geplantes Verlustrisiko 45,51 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00445000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren -0,96 USDT, nach Gebühren -1,82 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 03:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00190700, Hyperliquid-Kurs 0,00190300 USDT. Stop 0,00205400 USDT aus 3 × ATR (0,00002450), Menge 331’189,79994888, Einsatz 631,58 USDT, geplantes Verlustrisiko 50,00 USDT, Einstiegsgebühr 0,63 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00190300 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren 1,32 USDT, nach Gebühren 0,06 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01131714 USDT aus 3 × ATR (0,00016714), Menge 363,43648045, Einsatz 4,48 USDT, geplantes Verlustrisiko 0,37 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 03:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01229000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.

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
