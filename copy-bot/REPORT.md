# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 15:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’191,71 USDT wert (-8,08 %, Kursstand 16.12.2026 15:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’391,20 USDT | 3,91 % | 11,99 Pp. | 347 | 365,16 USDT | 0,87× |
| a | normal | 8’946,80 USDT | -10,53 % | -2,45 Pp. | 257 | 365,24 USDT | -3,03× |
| a | aggressiv | 8’743,16 USDT | -12,57 % | -4,49 Pp. | 110 | 336,23 USDT | -4,47× |
| b | vorsichtig | 9’854,76 USDT | -1,45 % | 6,63 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’789,11 USDT | -2,11 % | 5,97 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’573,67 USDT | -4,26 % | 3,82 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’961,39 USDT | -0,39 % | 11,20 Pp. | 470 | 336,98 USDT | 0,28× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’705,95 USDT | -2,94 % | 8,64 Pp. | 273 | 229,41 USDT | -1,91× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’533,48 USDT | -4,67 % | 6,92 Pp. | 127 | 227,29 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’151,98 USDT | 1,52 % | 13,10 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’322,53 USDT | 3,23 % | 14,81 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’788,33 USDT | 7,88 % | 19,47 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’315,65000000 USDT (16.12.2026 15:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72270000 USDT (16.12.2026 15:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52500000 USDT (16.12.2026 15:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00228600 USDT (16.12.2026 15:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04001000 USDT (16.12.2026 15:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11810000 USDT (16.12.2026 15:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09760000 USDT (16.12.2026 15:36 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 11,22945468. Letzter Kurs 84,03000000 USDT (16.12.2026 15:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,05014286 USDT, Menge 0,00000000. Letzter Kurs 0,04750000 USDT (16.12.2026 15:36 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:31 UTC, Stop 0,33018571 USDT, Menge 1’213,16476139. Letzter Kurs 0,31720000 USDT (16.12.2026 15:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 0,00190450 USDT, Menge 249’239,18643981. Letzter Kurs 0,00184300 USDT (16.12.2026 15:36 UTC).
- **BCH (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 171,84285714 USDT, Menge 0,00000000. Letzter Kurs 177,50000000 USDT (16.12.2026 15:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’315,65000000 USDT (16.12.2026 15:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72270000 USDT (16.12.2026 15:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52500000 USDT (16.12.2026 15:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00228600 USDT (16.12.2026 15:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04001000 USDT (16.12.2026 15:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11810000 USDT (16.12.2026 15:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09760000 USDT (16.12.2026 15:36 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 19,36401343. Letzter Kurs 84,03000000 USDT (16.12.2026 15:36 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:31 UTC, Stop 0,33018571 USDT, Menge 767,34276856. Letzter Kurs 0,31720000 USDT (16.12.2026 15:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:36 UTC, Stop 0,00190450 USDT, Menge 7’199,41209760. Letzter Kurs 0,00184300 USDT (16.12.2026 15:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’315,65000000 USDT (16.12.2026 15:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72270000 USDT (16.12.2026 15:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04001000 USDT (16.12.2026 15:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11810000 USDT (16.12.2026 15:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09760000 USDT (16.12.2026 15:36 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 0,60050710. Letzter Kurs 84,03000000 USDT (16.12.2026 15:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’919,62000000 USDT (16.12.2026 15:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’919,62000000 USDT (16.12.2026 15:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’919,62000000 USDT (16.12.2026 15:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’315,65000000 USDT (16.12.2026 15:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72270000 USDT (16.12.2026 15:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09940000 USDT (16.12.2026 15:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52500000 USDT (16.12.2026 15:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,00000000 USDT (16.12.2026 15:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00228600 USDT (16.12.2026 15:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04001000 USDT (16.12.2026 15:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11810000 USDT (16.12.2026 15:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09760000 USDT (16.12.2026 15:36 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06070000 USDT (16.12.2026 15:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09220000 USDT (16.12.2026 15:36 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01089000 USDT (16.12.2026 15:36 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04385800 USDT (16.12.2026 15:36 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:16 UTC, Stop 0,06543386 USDT, Menge 1’260,17497054. Letzter Kurs 0,07192200 USDT (16.12.2026 15:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,05701429 USDT, Menge 5’529,22044210. Letzter Kurs 0,06290000 USDT (16.12.2026 15:36 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 7,97805559. Letzter Kurs 84,03000000 USDT (16.12.2026 15:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,05288571 USDT, Menge 8’915,39828523. Letzter Kurs 0,04750000 USDT (16.12.2026 15:36 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31130000 USDT (16.12.2026 15:36 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:31 UTC, Stop 0,34257143 USDT, Menge 1’957,70898039. Letzter Kurs 0,31720000 USDT (16.12.2026 15:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 0,00196600 USDT, Menge 392’819,08875598. Letzter Kurs 0,00184300 USDT (16.12.2026 15:36 UTC).
- **BCH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 166,18571429 USDT, Menge 2,71764980. Letzter Kurs 177,50000000 USDT (16.12.2026 15:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’315,65000000 USDT (16.12.2026 15:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72270000 USDT (16.12.2026 15:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09940000 USDT (16.12.2026 15:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52500000 USDT (16.12.2026 15:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,00000000 USDT (16.12.2026 15:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00228600 USDT (16.12.2026 15:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04001000 USDT (16.12.2026 15:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11810000 USDT (16.12.2026 15:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09760000 USDT (16.12.2026 15:36 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04385800 USDT (16.12.2026 15:36 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 10,64617497. Letzter Kurs 84,03000000 USDT (16.12.2026 15:36 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:31 UTC, Stop 0,34257143 USDT, Menge 789,56712042. Letzter Kurs 0,31720000 USDT (16.12.2026 15:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:36 UTC, Stop 0,00196600 USDT, Menge 19’415,54148974. Letzter Kurs 0,00184300 USDT (16.12.2026 15:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’315,65000000 USDT (16.12.2026 15:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72270000 USDT (16.12.2026 15:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09940000 USDT (16.12.2026 15:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52500000 USDT (16.12.2026 15:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 15:21 UTC, Stop 0,10878571 USDT, Menge 0,00000000. Letzter Kurs 0,09760000 USDT (16.12.2026 15:36 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 15:31 UTC, Stop 0,34257143 USDT, Menge 0,00000000. Letzter Kurs 0,31720000 USDT (16.12.2026 15:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 15:36 UTC, Stop 0,00196600 USDT, Menge 871,44691180. Letzter Kurs 0,00184300 USDT (16.12.2026 15:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’919,62000000 USDT (16.12.2026 15:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,00000000 USDT (16.12.2026 15:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’919,62000000 USDT (16.12.2026 15:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,00000000 USDT (16.12.2026 15:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’919,62000000 USDT (16.12.2026 15:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,00000000 USDT (16.12.2026 15:36 UTC).

## Letzte 15 Trades

- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06859800 USDT. Stop 0,06577143 USDT aus 3 × ATR (0,00094286), Menge 6’722,38594541, Einsatz 461,16 USDT, geplantes Verlustrisiko 19,92 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06810000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren -3,36 USDT, nach Gebühren -4,28 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06859800 USDT. Stop 0,06577143 USDT aus 3 × ATR (0,00094286), Menge 132,60987945, Einsatz 9,10 USDT, geplantes Verlustrisiko 0,39 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06810000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,07 USDT, nach Gebühren -0,08 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06670000, Hyperliquid-Kurs 0,06650000 USDT. Stop 0,06288571 USDT aus 3 × ATR (0,00063571), Menge 7’949,74899175, Einsatz 530,25 USDT, geplantes Verlustrisiko 31,35 USDT, Einstiegsgebühr 0,53 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06620000 USDT, Gebühr 0,53 USDT, Ergebnis vor Gebühren -3,97 USDT, nach Gebühren -5,03 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06859800 USDT. Stop 0,06294286 USDT aus 3 × ATR (0,00094286), Menge 8’614,61461286, Einsatz 590,96 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06810000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren -4,31 USDT, nach Gebühren -5,48 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,89500000, Hyperliquid-Kurs 0,89330000 USDT. Stop 0,95971429 USDT aus 3 × ATR (0,01078571), Menge 99,74740672, Einsatz 89,27 USDT, geplantes Verlustrisiko 6,64 USDT, Einstiegsgebühr 0,09 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,89300000 USDT, Gebühr 0,09 USDT, Ergebnis vor Gebühren 0,20 USDT, nach Gebühren 0,02 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 12:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06670000, Hyperliquid-Kurs 0,06650000 USDT. Stop 0,06288571 USDT aus 3 × ATR (0,00063571), Menge 53,85898118, Einsatz 3,59 USDT, geplantes Verlustrisiko 0,21 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06620000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,03 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06859800 USDT. Stop 0,06294286 USDT aus 3 × ATR (0,00094286), Menge 427,02204498, Einsatz 29,29 USDT, geplantes Verlustrisiko 2,47 USDT, Einstiegsgebühr 0,03 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06810000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren -0,21 USDT, nach Gebühren -0,27 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 15:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11840000, Hyperliquid-Kurs 0,11827000 USDT. Stop 0,12607143 USDT aus 3 × ATR (0,00127857), Menge 13,55757274, Einsatz 1,61 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11810000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184300, Hyperliquid-Kurs 0,00184100 USDT. Stop 0,00190450 USDT aus 3 × ATR (0,00002050), Menge 249’239,18643981, Einsatz 459,35 USDT, geplantes Verlustrisiko 16,26 USDT, Einstiegsgebühr 0,46 USDT.
- **BCH (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 177,50000000, Hyperliquid-Kurs 177,32500000 USDT. Stop 171,84285714 USDT aus 3 × ATR (1,88571429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184300, Hyperliquid-Kurs 0,00184100 USDT. Stop 0,00190450 USDT aus 3 × ATR (0,00002050), Menge 7’199,41209760, Einsatz 13,27 USDT, geplantes Verlustrisiko 0,47 USDT, Einstiegsgebühr 0,01 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184300, Hyperliquid-Kurs 0,00184100 USDT. Stop 0,00196600 USDT aus 3 × ATR (0,00002050), Menge 392’819,08875598, Einsatz 723,97 USDT, geplantes Verlustrisiko 49,81 USDT, Einstiegsgebühr 0,72 USDT.
- **BCH (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 177,50000000, Hyperliquid-Kurs 177,32500000 USDT. Stop 166,18571429 USDT aus 3 × ATR (1,88571429), Menge 2,71764980, Einsatz 482,38 USDT, geplantes Verlustrisiko 31,68 USDT, Einstiegsgebühr 0,48 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184300, Hyperliquid-Kurs 0,00184100 USDT. Stop 0,00196600 USDT aus 3 × ATR (0,00002050), Menge 19’415,54148974, Einsatz 35,78 USDT, geplantes Verlustrisiko 2,46 USDT, Einstiegsgebühr 0,04 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184300, Hyperliquid-Kurs 0,00184100 USDT. Stop 0,00196600 USDT aus 3 × ATR (0,00002050), Menge 871,44691180, Einsatz 1,61 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.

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
