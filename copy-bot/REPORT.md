# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 17:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’161,19 USDT wert (-8,39 %, Kursstand 16.12.2026 17:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’435,89 USDT | 4,36 % | 12,75 Pp. | 368 | 379,50 USDT | 0,82× |
| a | normal | 9’010,60 USDT | -9,89 % | -1,51 Pp. | 279 | 372,53 USDT | -2,98× |
| a | aggressiv | 8’795,75 USDT | -12,04 % | -3,65 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’859,18 USDT | -1,41 % | 6,98 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’797,85 USDT | -2,02 % | 6,37 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’590,64 USDT | -4,09 % | 4,29 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’934,60 USDT | -0,65 % | 11,22 Pp. | 518 | 372,71 USDT | 0,16× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’764,76 USDT | -2,35 % | 9,53 Pp. | 293 | 235,64 USDT | -1,86× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’611,15 USDT | -3,89 % | 7,99 Pp. | 139 | 227,31 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’150,36 USDT | 1,50 % | 13,38 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’319,13 USDT | 3,19 % | 15,07 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’780,64 USDT | 7,81 % | 19,68 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’316,56000000 USDT (16.12.2026 17:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,71650000 USDT (16.12.2026 17:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52200000 USDT (16.12.2026 17:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00227400 USDT (16.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03860000 USDT (16.12.2026 17:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11740000 USDT (16.12.2026 17:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09720000 USDT (16.12.2026 17:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,29100000 USDT (16.12.2026 17:56 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05460700 USDT (16.12.2026 17:56 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 17:31 UTC, Stop 0,06465000 USDT, Menge 12’270,03319562. Letzter Kurs 0,06800000 USDT (16.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’316,56000000 USDT (16.12.2026 17:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,71650000 USDT (16.12.2026 17:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52200000 USDT (16.12.2026 17:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00227400 USDT (16.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03860000 USDT (16.12.2026 17:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11740000 USDT (16.12.2026 17:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09720000 USDT (16.12.2026 17:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,29100000 USDT (16.12.2026 17:56 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05460700 USDT (16.12.2026 17:56 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 17:31 UTC, Stop 0,06465000 USDT, Menge 3’738,94195016. Letzter Kurs 0,06800000 USDT (16.12.2026 17:56 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 17:31 UTC, Stop 0,32987143 USDT, Menge 0,00000000. Letzter Kurs 0,31670000 USDT (16.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’316,56000000 USDT (16.12.2026 17:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,71650000 USDT (16.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03860000 USDT (16.12.2026 17:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11740000 USDT (16.12.2026 17:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09720000 USDT (16.12.2026 17:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,29100000 USDT (16.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’777,14000000 USDT (16.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’777,14000000 USDT (16.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’777,14000000 USDT (16.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’316,56000000 USDT (16.12.2026 17:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,71650000 USDT (16.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09640000 USDT (16.12.2026 17:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52200000 USDT (16.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,43000000 USDT (16.12.2026 17:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00227400 USDT (16.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03860000 USDT (16.12.2026 17:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11740000 USDT (16.12.2026 17:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09720000 USDT (16.12.2026 17:56 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04322700 USDT (16.12.2026 17:56 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31010000 USDT (16.12.2026 17:56 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00275000 USDT (16.12.2026 17:56 UTC).
- **BCH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:36 UTC, Stop 188,38571429 USDT, Menge 1,68460629. Letzter Kurs 177,30000000 USDT (16.12.2026 17:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,29100000 USDT (16.12.2026 17:56 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05460700 USDT (16.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:21 UTC, Stop 5,85500000 USDT, Menge 0,00000000. Letzter Kurs 5,48600000 USDT (16.12.2026 17:56 UTC).
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:26 UTC, Stop 0,12952857 USDT, Menge 4’971,29031414. Letzter Kurs 0,12010000 USDT (16.12.2026 17:56 UTC).
- **HBAR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:26 UTC, Stop 0,04112571 USDT, Menge 12’927,45137114. Letzter Kurs 0,04406000 USDT (16.12.2026 17:56 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:31 UTC, Stop 0,06180000 USDT, Menge 8’519,46168344. Letzter Kurs 0,06800000 USDT (16.12.2026 17:56 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:31 UTC, Stop 0,34264286 USDT, Menge 1’551,54927471. Letzter Kurs 0,31670000 USDT (16.12.2026 17:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:56 UTC, Stop 77,90857143 USDT, Menge 5,11961400. Letzter Kurs 84,14000000 USDT (16.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’316,56000000 USDT (16.12.2026 17:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,71650000 USDT (16.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09640000 USDT (16.12.2026 17:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52200000 USDT (16.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,43000000 USDT (16.12.2026 17:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00227400 USDT (16.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03860000 USDT (16.12.2026 17:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11740000 USDT (16.12.2026 17:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09720000 USDT (16.12.2026 17:56 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04322700 USDT (16.12.2026 17:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,29100000 USDT (16.12.2026 17:56 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 17:31 UTC, Stop 0,06180000 USDT, Menge 3’960,17654414. Letzter Kurs 0,06800000 USDT (16.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’316,56000000 USDT (16.12.2026 17:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,71650000 USDT (16.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09640000 USDT (16.12.2026 17:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52200000 USDT (16.12.2026 17:56 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 17:31 UTC, Stop 0,06180000 USDT, Menge 23,21405116. Letzter Kurs 0,06800000 USDT (16.12.2026 17:56 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 17:31 UTC, Stop 0,34264286 USDT, Menge 0,00000000. Letzter Kurs 0,31670000 USDT (16.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’777,14000000 USDT (16.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,43000000 USDT (16.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’777,14000000 USDT (16.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,43000000 USDT (16.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’777,14000000 USDT (16.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,43000000 USDT (16.12.2026 17:56 UTC).

## Letzte 15 Trades

- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09260000, Hyperliquid-Kurs 0,09252100 USDT. Stop 0,09765714 USDT aus 3 × ATR (0,00168571), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09320000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09260000, Hyperliquid-Kurs 0,09252100 USDT. Stop 0,10271429 USDT aus 3 × ATR (0,00168571), Menge 4’811,56062098, Einsatz 445,55 USDT, geplantes Verlustrisiko 49,61 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 16.12.2026 17:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09320000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren -2,89 USDT, nach Gebühren -3,78 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09260000, Hyperliquid-Kurs 0,09252100 USDT. Stop 0,10271429 USDT aus 3 × ATR (0,00168571), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09320000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,14000000, Hyperliquid-Kurs 84,09500000 USDT. Stop 77,90857143 USDT aus 3 × ATR (1,03857143), Menge 5,11961400, Einsatz 430,76 USDT, geplantes Verlustrisiko 32,73 USDT, Einstiegsgebühr 0,43 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01189000, Hyperliquid-Kurs 0,01190100 USDT. Stop 0,01305143 USDT aus 3 × ATR (0,00019357), Menge 4,05179612, Einsatz 0,05 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01189000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01197000, Hyperliquid-Kurs 0,01194200 USDT. Stop 0,01138929 USDT aus 3 × ATR (0,00019357), Menge 69’871,34263456, Einsatz 836,36 USDT, geplantes Verlustrisiko 42,21 USDT, Einstiegsgebühr 0,84 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,83 USDT, Ergebnis vor Gebühren -2,79 USDT, nach Gebühren -4,46 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01197000, Hyperliquid-Kurs 0,01194200 USDT. Stop 0,01138929 USDT aus 3 × ATR (0,00019357), Menge 21’728,28352120, Einsatz 260,09 USDT, geplantes Verlustrisiko 13,13 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren -0,87 USDT, nach Gebühren -1,39 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04800000, Hyperliquid-Kurs 0,04783000 USDT. Stop 0,05310000 USDT aus 3 × ATR (0,00085000), Menge 580,72978911, Einsatz 27,88 USDT, geplantes Verlustrisiko 3,02 USDT, Einstiegsgebühr 0,03 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04750000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren 0,29 USDT, nach Gebühren 0,23 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01197000, Hyperliquid-Kurs 0,01194200 USDT. Stop 0,01080857 USDT aus 3 × ATR (0,00019357), Menge 41’891,12763022, Einsatz 501,44 USDT, geplantes Verlustrisiko 49,61 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren -1,68 USDT, nach Gebühren -2,68 USDT.
- **FET (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07880000, Hyperliquid-Kurs 0,07879900 USDT. Stop 0,08587143 USDT aus 3 × ATR (0,00117857), Menge 6’854,52934904, Einsatz 540,14 USDT, geplantes Verlustrisiko 49,60 USDT, Einstiegsgebühr 0,54 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07860000 USDT, Gebühr 0,54 USDT, Ergebnis vor Gebühren 1,37 USDT, nach Gebühren 0,29 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01197000, Hyperliquid-Kurs 0,01194200 USDT. Stop 0,01080857 USDT aus 3 × ATR (0,00019357), Menge 22’644,16974866, Einsatz 271,05 USDT, geplantes Verlustrisiko 26,82 USDT, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,27 USDT, Ergebnis vor Gebühren -0,91 USDT, nach Gebühren -1,45 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01197000, Hyperliquid-Kurs 0,01194200 USDT. Stop 0,01080857 USDT aus 3 × ATR (0,00019357), Menge 131,60817162, Einsatz 1,58 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06465000 USDT aus 3 × ATR (0,00095000), Menge 12’270,03319562, Einsatz 828,23 USDT, geplantes Verlustrisiko 36,59 USDT, Einstiegsgebühr 0,83 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06465000 USDT aus 3 × ATR (0,00095000), Menge 3’738,94195016, Einsatz 252,38 USDT, geplantes Verlustrisiko 11,15 USDT, Einstiegsgebühr 0,25 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31710000, Hyperliquid-Kurs 0,31691500 USDT. Stop 0,32987143 USDT aus 3 × ATR (0,00425714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.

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
