# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 15:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’212,79 USDT wert (-7,87 %, Kursstand 16.12.2026 15:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’355,10 USDT | 3,55 % | 11,42 Pp. | 351 | 367,77 USDT | 0,85× |
| a | normal | 8’921,27 USDT | -10,79 % | -2,92 Pp. | 260 | 365,78 USDT | -3,02× |
| a | aggressiv | 8’721,19 USDT | -12,79 % | -4,92 Pp. | 110 | 336,23 USDT | -4,47× |
| b | vorsichtig | 9’851,71 USDT | -1,48 % | 6,39 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’783,07 USDT | -2,17 % | 5,70 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’561,95 USDT | -4,38 % | 3,49 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’947,71 USDT | -0,52 % | 10,86 Pp. | 475 | 341,96 USDT | 0,26× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’685,66 USDT | -3,14 % | 8,24 Pp. | 276 | 230,07 USDT | -1,90× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’515,33 USDT | -4,85 % | 6,54 Pp. | 131 | 227,30 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’152,13 USDT | 1,52 % | 12,90 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’322,88 USDT | 3,23 % | 14,61 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’789,60 USDT | 7,90 % | 19,28 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’321,30000000 USDT (16.12.2026 15:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72450000 USDT (16.12.2026 15:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52800000 USDT (16.12.2026 15:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00230300 USDT (16.12.2026 15:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03995000 USDT (16.12.2026 15:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11820000 USDT (16.12.2026 15:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09810000 USDT (16.12.2026 15:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 11,22945468. Letzter Kurs 84,18000000 USDT (16.12.2026 15:51 UTC).
- **BCH (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 171,84285714 USDT, Menge 0,00000000. Letzter Kurs 178,00000000 USDT (16.12.2026 15:51 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,06557143 USDT, Menge 5’523,79768683. Letzter Kurs 0,06870000 USDT (16.12.2026 15:51 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 1’438,64054661. Letzter Kurs 0,31740000 USDT (16.12.2026 15:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’321,30000000 USDT (16.12.2026 15:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72450000 USDT (16.12.2026 15:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52800000 USDT (16.12.2026 15:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00230300 USDT (16.12.2026 15:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03995000 USDT (16.12.2026 15:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11820000 USDT (16.12.2026 15:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09810000 USDT (16.12.2026 15:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 19,36401343. Letzter Kurs 84,18000000 USDT (16.12.2026 15:51 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:46 UTC, Stop 0,06557143 USDT, Menge 3’498,48408481. Letzter Kurs 0,06870000 USDT (16.12.2026 15:51 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00466071 USDT, Menge 0,00000000. Letzter Kurs 0,00433000 USDT (16.12.2026 15:51 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 41,99877886. Letzter Kurs 0,31740000 USDT (16.12.2026 15:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’321,30000000 USDT (16.12.2026 15:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72450000 USDT (16.12.2026 15:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03995000 USDT (16.12.2026 15:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11820000 USDT (16.12.2026 15:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09810000 USDT (16.12.2026 15:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 0,60050710. Letzter Kurs 84,18000000 USDT (16.12.2026 15:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’018,05000000 USDT (16.12.2026 15:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’018,05000000 USDT (16.12.2026 15:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’018,05000000 USDT (16.12.2026 15:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’321,30000000 USDT (16.12.2026 15:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72450000 USDT (16.12.2026 15:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09900000 USDT (16.12.2026 15:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52800000 USDT (16.12.2026 15:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,81000000 USDT (16.12.2026 15:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00230300 USDT (16.12.2026 15:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03995000 USDT (16.12.2026 15:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11820000 USDT (16.12.2026 15:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09810000 USDT (16.12.2026 15:51 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06100000 USDT (16.12.2026 15:51 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09220000 USDT (16.12.2026 15:51 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01101000 USDT (16.12.2026 15:51 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04408800 USDT (16.12.2026 15:51 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:16 UTC, Stop 0,06543386 USDT, Menge 1’260,17497054. Letzter Kurs 0,07240300 USDT (16.12.2026 15:51 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,05701429 USDT, Menge 5’529,22044210. Letzter Kurs 0,06300000 USDT (16.12.2026 15:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 7,97805559. Letzter Kurs 84,18000000 USDT (16.12.2026 15:51 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31270000 USDT (16.12.2026 15:51 UTC).
- **BCH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 166,18571429 USDT, Menge 2,71764980. Letzter Kurs 178,00000000 USDT (16.12.2026 15:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:41 UTC, Stop 0,10992857 USDT, Menge 0,00000000. Letzter Kurs 0,11820000 USDT (16.12.2026 15:51 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,06274286 USDT, Menge 8’590,69024804. Letzter Kurs 0,06870000 USDT (16.12.2026 15:51 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00500143 USDT, Menge 71’983,25243941. Letzter Kurs 0,00433000 USDT (16.12.2026 15:51 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00284000 USDT (16.12.2026 15:51 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 1’685,00111994. Letzter Kurs 0,31740000 USDT (16.12.2026 15:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’321,30000000 USDT (16.12.2026 15:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72450000 USDT (16.12.2026 15:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09900000 USDT (16.12.2026 15:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52800000 USDT (16.12.2026 15:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,81000000 USDT (16.12.2026 15:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00230300 USDT (16.12.2026 15:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03995000 USDT (16.12.2026 15:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11820000 USDT (16.12.2026 15:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09810000 USDT (16.12.2026 15:51 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04408800 USDT (16.12.2026 15:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 10,64617497. Letzter Kurs 84,18000000 USDT (16.12.2026 15:51 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:46 UTC, Stop 0,06274286 USDT, Menge 3’582,57805871. Letzter Kurs 0,06870000 USDT (16.12.2026 15:51 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 129,88800399. Letzter Kurs 0,31740000 USDT (16.12.2026 15:51 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,00197300 USDT, Menge 0,00000000. Letzter Kurs 0,00185000 USDT (16.12.2026 15:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’321,30000000 USDT (16.12.2026 15:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72450000 USDT (16.12.2026 15:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09900000 USDT (16.12.2026 15:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52800000 USDT (16.12.2026 15:51 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 4,99046471. Letzter Kurs 0,31740000 USDT (16.12.2026 15:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’018,05000000 USDT (16.12.2026 15:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,81000000 USDT (16.12.2026 15:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’018,05000000 USDT (16.12.2026 15:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,81000000 USDT (16.12.2026 15:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’018,05000000 USDT (16.12.2026 15:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,81000000 USDT (16.12.2026 15:51 UTC).

## Letzte 15 Trades

- **2Z (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01203000, Hyperliquid-Kurs 0,01201800 USDT. Stop 0,01257214 USDT aus 3 × ATR (0,00018071), Menge 38’210,82615772, Einsatz 459,68 USDT, geplantes Verlustrisiko 21,66 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01218000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren -5,73 USDT, nach Gebühren -6,66 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01203000, Hyperliquid-Kurs 0,01201800 USDT. Stop 0,01257214 USDT aus 3 × ATR (0,00018071), Menge 1’103,74090057, Einsatz 13,28 USDT, geplantes Verlustrisiko 0,63 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01218000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,17 USDT, nach Gebühren -0,19 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01203000, Hyperliquid-Kurs 0,01201800 USDT. Stop 0,01311429 USDT aus 3 × ATR (0,00018071), Menge 44’971,83650334, Einsatz 541,01 USDT, geplantes Verlustrisiko 49,89 USDT, Einstiegsgebühr 0,54 USDT.
  - Ausstieg 16.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01218000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren -6,75 USDT, nach Gebühren -7,83 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 15:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01203000, Hyperliquid-Kurs 0,01201800 USDT. Stop 0,01311429 USDT aus 3 × ATR (0,00018071), Menge 3’406,81080265, Einsatz 40,98 USDT, geplantes Verlustrisiko 3,78 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 16.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01218000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren -0,51 USDT, nach Gebühren -0,59 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 15:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01203000, Hyperliquid-Kurs 0,01201800 USDT. Stop 0,01311429 USDT aus 3 × ATR (0,00018071), Menge 133,60140886, Einsatz 1,61 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01218000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,02 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,30501429 USDT aus 3 × ATR (0,00412857), Menge 1’438,64054661, Einsatz 456,62 USDT, geplantes Verlustrisiko 18,71 USDT, Einstiegsgebühr 0,46 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,30501429 USDT aus 3 × ATR (0,00412857), Menge 41,99877886, Einsatz 13,33 USDT, geplantes Verlustrisiko 0,55 USDT, Einstiegsgebühr 0,01 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,29262857 USDT aus 3 × ATR (0,00412857), Menge 1’685,00111994, Einsatz 534,82 USDT, geplantes Verlustrisiko 42,77 USDT, Einstiegsgebühr 0,53 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,29262857 USDT aus 3 × ATR (0,00412857), Menge 129,88800399, Einsatz 41,23 USDT, geplantes Verlustrisiko 3,30 USDT, Einstiegsgebühr 0,04 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185000, Hyperliquid-Kurs 0,00184900 USDT. Stop 0,00197300 USDT aus 3 × ATR (0,00002050), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,29262857 USDT aus 3 × ATR (0,00412857), Menge 4,99046471, Einsatz 1,58 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04740000, Hyperliquid-Kurs 0,04717000 USDT. Stop 0,05014286 USDT aus 3 × ATR (0,00091429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04760000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31780000, Hyperliquid-Kurs 0,31769500 USDT. Stop 0,33018571 USDT aus 3 × ATR (0,00412857), Menge 1’213,16476139, Einsatz 385,54 USDT, geplantes Verlustrisiko 15,81 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 16.12.2026 15:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31790000 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren -0,12 USDT, nach Gebühren -0,89 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31780000, Hyperliquid-Kurs 0,31769500 USDT. Stop 0,33018571 USDT aus 3 × ATR (0,00412857), Menge 767,34276856, Einsatz 243,86 USDT, geplantes Verlustrisiko 10,00 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 15:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31790000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren -0,08 USDT, nach Gebühren -0,56 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04740000, Hyperliquid-Kurs 0,04717000 USDT. Stop 0,05288571 USDT aus 3 × ATR (0,00091429), Menge 8’915,39828523, Einsatz 422,59 USDT, geplantes Verlustrisiko 49,80 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 16.12.2026 15:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04760000 USDT, Gebühr 0,42 USDT, Ergebnis vor Gebühren -1,78 USDT, nach Gebühren -2,63 USDT.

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
