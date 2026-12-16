# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 18:41 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’202,18 USDT wert (-7,98 %, Kursstand 16.12.2026 18:41 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’398,39 USDT | 3,98 % | 11,96 Pp. | 369 | 381,15 USDT | 0,83× |
| a | normal | 8’990,38 USDT | -10,10 % | -2,12 Pp. | 281 | 373,02 USDT | -2,98× |
| a | aggressiv | 8’738,60 USDT | -12,61 % | -4,64 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’853,25 USDT | -1,47 % | 6,51 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’786,11 USDT | -2,14 % | 5,84 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’567,85 USDT | -4,32 % | 3,66 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’903,87 USDT | -0,96 % | 10,52 Pp. | 531 | 382,23 USDT | 0,18× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’714,77 USDT | -2,85 % | 8,63 Pp. | 296 | 236,19 USDT | -1,85× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’530,52 USDT | -4,69 % | 6,79 Pp. | 141 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’145,33 USDT | 1,45 % | 12,94 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’309,01 USDT | 3,09 % | 14,57 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’761,29 USDT | 7,61 % | 19,10 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’327,56000000 USDT (16.12.2026 18:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72210000 USDT (16.12.2026 18:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52300000 USDT (16.12.2026 18:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00229700 USDT (16.12.2026 18:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03858000 USDT (16.12.2026 18:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11800000 USDT (16.12.2026 18:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09780000 USDT (16.12.2026 18:41 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,30200000 USDT (16.12.2026 18:41 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05384400 USDT (16.12.2026 18:41 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08830000 USDT, Menge 8’792,16160647. Letzter Kurs 0,09410000 USDT (16.12.2026 18:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’327,56000000 USDT (16.12.2026 18:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72210000 USDT (16.12.2026 18:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52300000 USDT (16.12.2026 18:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00229700 USDT (16.12.2026 18:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03858000 USDT (16.12.2026 18:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11800000 USDT (16.12.2026 18:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09780000 USDT (16.12.2026 18:41 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,30200000 USDT (16.12.2026 18:41 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05384400 USDT (16.12.2026 18:41 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08830000 USDT, Menge 2’523,18561212. Letzter Kurs 0,09410000 USDT (16.12.2026 18:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’327,56000000 USDT (16.12.2026 18:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72210000 USDT (16.12.2026 18:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03858000 USDT (16.12.2026 18:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11800000 USDT (16.12.2026 18:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09780000 USDT (16.12.2026 18:41 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,30200000 USDT (16.12.2026 18:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’968,53000000 USDT (16.12.2026 18:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’968,53000000 USDT (16.12.2026 18:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’968,53000000 USDT (16.12.2026 18:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’327,56000000 USDT (16.12.2026 18:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72210000 USDT (16.12.2026 18:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09820000 USDT (16.12.2026 18:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52300000 USDT (16.12.2026 18:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,64000000 USDT (16.12.2026 18:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00229700 USDT (16.12.2026 18:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03858000 USDT (16.12.2026 18:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11800000 USDT (16.12.2026 18:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09780000 USDT (16.12.2026 18:41 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04302400 USDT (16.12.2026 18:41 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00277000 USDT (16.12.2026 18:41 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,30200000 USDT (16.12.2026 18:41 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05384400 USDT (16.12.2026 18:41 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:56 UTC, Stop 77,90857143 USDT, Menge 5,11961400. Letzter Kurs 83,66000000 USDT (16.12.2026 18:41 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08320000 USDT, Menge 4’784,27946625. Letzter Kurs 0,09410000 USDT (16.12.2026 18:41 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08701429 USDT, Menge 4’609,17415117. Letzter Kurs 0,09780000 USDT (16.12.2026 18:41 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:36 UTC, Stop 5,10000000 USDT, Menge 121,99342167. Letzter Kurs 5,51100000 USDT (16.12.2026 18:41 UTC).
- **EIGEN (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:36 UTC, Stop 0,06790000 USDT, Menge 1’948,30315376. Letzter Kurs 0,06230000 USDT (16.12.2026 18:41 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,05325714 USDT, Menge 9’600,67947872. Letzter Kurs 0,04820000 USDT (16.12.2026 18:41 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,06485714 USDT, Menge 9’557,24871573. Letzter Kurs 0,05980000 USDT (16.12.2026 18:41 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,04091571 USDT, Menge 5’497,06267424. Letzter Kurs 0,03198000 USDT (16.12.2026 18:41 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,38487143 USDT, Menge 386,51592627. Letzter Kurs 0,35140000 USDT (16.12.2026 18:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’327,56000000 USDT (16.12.2026 18:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72210000 USDT (16.12.2026 18:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09820000 USDT (16.12.2026 18:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52300000 USDT (16.12.2026 18:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,64000000 USDT (16.12.2026 18:41 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00229700 USDT (16.12.2026 18:41 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03858000 USDT (16.12.2026 18:41 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11800000 USDT (16.12.2026 18:41 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09780000 USDT (16.12.2026 18:41 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04302400 USDT (16.12.2026 18:41 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,30200000 USDT (16.12.2026 18:41 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08320000 USDT, Menge 2’775,65620654. Letzter Kurs 0,09410000 USDT (16.12.2026 18:41 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’327,56000000 USDT (16.12.2026 18:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72210000 USDT (16.12.2026 18:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09820000 USDT (16.12.2026 18:41 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52300000 USDT (16.12.2026 18:41 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08320000 USDT, Menge 16,84244920. Letzter Kurs 0,09410000 USDT (16.12.2026 18:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’968,53000000 USDT (16.12.2026 18:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,64000000 USDT (16.12.2026 18:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’968,53000000 USDT (16.12.2026 18:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,64000000 USDT (16.12.2026 18:41 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’968,53000000 USDT (16.12.2026 18:41 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,64000000 USDT (16.12.2026 18:41 UTC).

## Letzte 15 Trades

- **HBAR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04413000, Hyperliquid-Kurs 0,04409000 USDT. Stop 0,04112571 USDT aus 3 × ATR (0,00050071), Menge 12’927,45137114, Einsatz 570,49 USDT, geplantes Verlustrisiko 39,94 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 16.12.2026 18:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04417000 USDT, Gebühr 0,57 USDT, Ergebnis vor Gebühren 0,52 USDT, nach Gebühren -0,62 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06550000, Hyperliquid-Kurs 0,06540000 USDT. Stop 0,05997143 USDT aus 3 × ATR (0,00092143), Menge 4’374,06078174, Einsatz 286,50 USDT, geplantes Verlustrisiko 24,73 USDT, Einstiegsgebühr 0,29 USDT.
  - Ausstieg 16.12.2026 18:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06570000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren 0,87 USDT, nach Gebühren 0,30 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06760000, Hyperliquid-Kurs 0,06738900 USDT. Stop 0,07317143 USDT aus 3 × ATR (0,00092857), Menge 143,26438081, Einsatz 9,68 USDT, geplantes Verlustrisiko 0,82 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 18:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06770000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01191000, Hyperliquid-Kurs 0,01190300 USDT. Stop 0,01071857 USDT aus 3 × ATR (0,00019857), Menge 40’858,43132617, Einsatz 486,62 USDT, geplantes Verlustrisiko 49,60 USDT, Einstiegsgebühr 0,49 USDT.
  - Ausstieg 16.12.2026 18:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren 0,82 USDT, nach Gebühren -0,16 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 18:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06760000, Hyperliquid-Kurs 0,06738900 USDT. Stop 0,07317143 USDT aus 3 × ATR (0,00092857), Menge 53,13794511, Einsatz 3,59 USDT, geplantes Verlustrisiko 0,30 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 18:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06770000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04793000 USDT. Stop 0,05325714 USDT aus 3 × ATR (0,00084286), Menge 9’600,67947872, Einsatz 462,75 USDT, geplantes Verlustrisiko 49,53 USDT, Einstiegsgebühr 0,46 USDT.
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,05980000, Hyperliquid-Kurs 0,05967000 USDT. Stop 0,06485714 USDT aus 3 × ATR (0,00084286), Menge 9’557,24871573, Einsatz 571,52 USDT, geplantes Verlustrisiko 49,52 USDT, Einstiegsgebühr 0,57 USDT.
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03198000, Hyperliquid-Kurs 0,03196800 USDT. Stop 0,04091571 USDT aus 3 × ATR (0,00148929), Menge 5’497,06267424, Einsatz 175,80 USDT, geplantes Verlustrisiko 49,52 USDT, Einstiegsgebühr 0,18 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,35140000, Hyperliquid-Kurs 0,35132000 USDT. Stop 0,38487143 USDT aus 3 × ATR (0,00557857), Menge 386,51592627, Einsatz 135,82 USDT, geplantes Verlustrisiko 13,22 USDT, Einstiegsgebühr 0,14 USDT.
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31030000, Hyperliquid-Kurs 0,31010000 USDT. Stop 0,28522857 USDT aus 3 × ATR (0,00417857), Menge 1’632,24461504, Einsatz 506,49 USDT, geplantes Verlustrisiko 41,89 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 18:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31120000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 1,47 USDT, nach Gebühren 0,45 USDT.
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,43100000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 12,70885714 USDT aus 3 × ATR (0,12035714), Menge 57,40740966, Einsatz 771,04 USDT, geplantes Verlustrisiko 42,13 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 18:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,46450000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren 1,92 USDT, nach Gebühren 1,23 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,49600000, Hyperliquid-Kurs 5,49160000 USDT. Stop 5,10000000 USDT aus 3 × ATR (0,06600000), Menge 121,99342167, Einsatz 670,48 USDT, geplantes Verlustrisiko 49,60 USDT, Einstiegsgebühr 0,67 USDT.
- **EIGEN (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06190000, Hyperliquid-Kurs 0,06180000 USDT. Stop 0,06790000 USDT aus 3 × ATR (0,00100000), Menge 1’948,30315376, Einsatz 120,60 USDT, geplantes Verlustrisiko 11,94 USDT, Einstiegsgebühr 0,12 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,47700000, Hyperliquid-Kurs 5,47340000 USDT. Stop 5,85500000 USDT aus 3 × ATR (0,06300000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 18:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,49000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06780000, Hyperliquid-Kurs 0,06768700 USDT. Stop 0,06222857 USDT aus 3 × ATR (0,00092857), Menge 4’460,43444502, Einsatz 302,42 USDT, geplantes Verlustrisiko 25,43 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 16.12.2026 18:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06770000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -0,45 USDT, nach Gebühren -1,05 USDT.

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
