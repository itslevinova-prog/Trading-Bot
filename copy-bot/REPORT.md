# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 15:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’205,83 USDT wert (-7,94 %, Kursstand 16.12.2026 15:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’383,97 USDT | 3,84 % | 11,78 Pp. | 345 | 363,47 USDT | 0,88× |
| a | normal | 8’939,90 USDT | -10,60 % | -2,66 Pp. | 255 | 364,73 USDT | -3,03× |
| a | aggressiv | 8’727,59 USDT | -12,72 % | -4,78 Pp. | 110 | 336,23 USDT | -4,47× |
| b | vorsichtig | 9’852,72 USDT | -1,47 % | 6,47 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’785,06 USDT | -2,15 % | 5,79 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’565,82 USDT | -4,34 % | 3,60 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’959,35 USDT | -0,41 % | 11,04 Pp. | 466 | 333,13 USDT | 0,31× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’708,58 USDT | -2,91 % | 8,53 Pp. | 270 | 228,83 USDT | -1,91× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’522,59 USDT | -4,77 % | 6,67 Pp. | 125 | 227,28 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’155,49 USDT | 1,55 % | 13,00 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’329,71 USDT | 3,30 % | 14,75 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’803,23 USDT | 8,03 % | 19,48 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’318,87000000 USDT (16.12.2026 15:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72440000 USDT (16.12.2026 15:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52500000 USDT (16.12.2026 15:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00228500 USDT (16.12.2026 15:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03980000 USDT (16.12.2026 15:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11800000 USDT (16.12.2026 15:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09780000 USDT (16.12.2026 15:26 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06577143 USDT, Menge 6’722,38594541. Letzter Kurs 0,06800000 USDT (16.12.2026 15:26 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00178750 USDT, Menge 210’383,42723676. Letzter Kurs 0,00184000 USDT (16.12.2026 15:26 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 11,22945468. Letzter Kurs 84,04000000 USDT (16.12.2026 15:26 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,05014286 USDT, Menge 0,00000000. Letzter Kurs 0,04740000 USDT (16.12.2026 15:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’318,87000000 USDT (16.12.2026 15:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72440000 USDT (16.12.2026 15:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52500000 USDT (16.12.2026 15:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00228500 USDT (16.12.2026 15:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03980000 USDT (16.12.2026 15:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11800000 USDT (16.12.2026 15:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09780000 USDT (16.12.2026 15:26 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06577143 USDT, Menge 132,60987945. Letzter Kurs 0,06800000 USDT (16.12.2026 15:26 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00178750 USDT, Menge 134’531,43421304. Letzter Kurs 0,00184000 USDT (16.12.2026 15:26 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 19,36401343. Letzter Kurs 84,04000000 USDT (16.12.2026 15:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’318,87000000 USDT (16.12.2026 15:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72440000 USDT (16.12.2026 15:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03980000 USDT (16.12.2026 15:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11800000 USDT (16.12.2026 15:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09780000 USDT (16.12.2026 15:26 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 0,60050710. Letzter Kurs 84,04000000 USDT (16.12.2026 15:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’985,56000000 USDT (16.12.2026 15:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’985,56000000 USDT (16.12.2026 15:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’985,56000000 USDT (16.12.2026 15:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’318,87000000 USDT (16.12.2026 15:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72440000 USDT (16.12.2026 15:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09920000 USDT (16.12.2026 15:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52500000 USDT (16.12.2026 15:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,50000000 USDT (16.12.2026 15:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00228500 USDT (16.12.2026 15:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03980000 USDT (16.12.2026 15:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11800000 USDT (16.12.2026 15:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09780000 USDT (16.12.2026 15:26 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06030000 USDT (16.12.2026 15:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09230000 USDT (16.12.2026 15:26 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06630000 USDT (16.12.2026 15:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01086000 USDT (16.12.2026 15:26 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04346000 USDT (16.12.2026 15:26 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06294286 USDT, Menge 8’614,61461286. Letzter Kurs 0,06800000 USDT (16.12.2026 15:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:16 UTC, Stop 0,06543386 USDT, Menge 1’260,17497054. Letzter Kurs 0,07158100 USDT (16.12.2026 15:26 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00172600 USDT, Menge 393’323,88360412. Letzter Kurs 0,00184000 USDT (16.12.2026 15:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,05701429 USDT, Menge 5’529,22044210. Letzter Kurs 0,06250000 USDT (16.12.2026 15:26 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 7,97805559. Letzter Kurs 84,04000000 USDT (16.12.2026 15:26 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,05288571 USDT, Menge 8’915,39828523. Letzter Kurs 0,04740000 USDT (16.12.2026 15:26 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31030000 USDT (16.12.2026 15:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’318,87000000 USDT (16.12.2026 15:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72440000 USDT (16.12.2026 15:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09920000 USDT (16.12.2026 15:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52500000 USDT (16.12.2026 15:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,50000000 USDT (16.12.2026 15:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00228500 USDT (16.12.2026 15:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03980000 USDT (16.12.2026 15:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11800000 USDT (16.12.2026 15:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09780000 USDT (16.12.2026 15:26 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06630000 USDT (16.12.2026 15:26 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04346000 USDT (16.12.2026 15:26 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06294286 USDT, Menge 427,02204498. Letzter Kurs 0,06800000 USDT (16.12.2026 15:26 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00172600 USDT, Menge 142’466,83512160. Letzter Kurs 0,00184000 USDT (16.12.2026 15:26 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 10,64617497. Letzter Kurs 84,04000000 USDT (16.12.2026 15:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’318,87000000 USDT (16.12.2026 15:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72440000 USDT (16.12.2026 15:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09920000 USDT (16.12.2026 15:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52500000 USDT (16.12.2026 15:26 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00172600 USDT, Menge 870,36269454. Letzter Kurs 0,00184000 USDT (16.12.2026 15:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 15:21 UTC, Stop 0,10878571 USDT, Menge 0,00000000. Letzter Kurs 0,09780000 USDT (16.12.2026 15:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’985,56000000 USDT (16.12.2026 15:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,50000000 USDT (16.12.2026 15:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’985,56000000 USDT (16.12.2026 15:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,50000000 USDT (16.12.2026 15:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’985,56000000 USDT (16.12.2026 15:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,50000000 USDT (16.12.2026 15:26 UTC).

## Letzte 15 Trades

- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11910000, Hyperliquid-Kurs 0,11903500 USDT. Stop 0,11526429 USDT aus 3 × ATR (0,00127857), Menge 8’013,66701127, Einsatz 954,43 USDT, geplantes Verlustrisiko 32,62 USDT, Einstiegsgebühr 0,95 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11800000 USDT, Gebühr 0,95 USDT, Ergebnis vor Gebühren -8,82 USDT, nach Gebühren -10,72 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 12:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,58400000, Hyperliquid-Kurs 5,57930000 USDT. Stop 5,39157143 USDT aus 3 × ATR (0,06414286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,51500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01225400 USDT. Stop 0,01173786 USDT aus 3 × ATR (0,00018071), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01205000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11910000, Hyperliquid-Kurs 0,11903500 USDT. Stop 0,11526429 USDT aus 3 × ATR (0,00127857), Menge 13’818,72584687, Einsatz 1’645,81 USDT, geplantes Verlustrisiko 56,24 USDT, Einstiegsgebühr 1,65 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11800000 USDT, Gebühr 1,63 USDT, Ergebnis vor Gebühren -15,20 USDT, nach Gebühren -18,48 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11910000, Hyperliquid-Kurs 0,11903500 USDT. Stop 0,11526429 USDT aus 3 × ATR (0,00127857), Menge 428,53941373, Einsatz 51,04 USDT, geplantes Verlustrisiko 1,74 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11800000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,47 USDT, nach Gebühren -0,57 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 14:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31930000, Hyperliquid-Kurs 0,31956000 USDT. Stop 0,29568571 USDT aus 3 × ATR (0,00393571), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31590000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01228000, Hyperliquid-Kurs 0,01225400 USDT. Stop 0,01119571 USDT aus 3 × ATR (0,00018071), Menge 45’013,61073300, Einsatz 552,77 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01205000 USDT, Gebühr 0,54 USDT, Ergebnis vor Gebühren -10,35 USDT, nach Gebühren -11,45 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11910000, Hyperliquid-Kurs 0,11903500 USDT. Stop 0,11142857 USDT aus 3 × ATR (0,00127857), Menge 6’302,12382677, Einsatz 750,58 USDT, geplantes Verlustrisiko 49,80 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11800000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren -6,93 USDT, nach Gebühren -8,43 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00432000, Hyperliquid-Kurs 0,00430600 USDT. Stop 0,00500143 USDT aus 3 × ATR (0,00011357), Menge 72’068,52593252, Einsatz 311,34 USDT, geplantes Verlustrisiko 49,78 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00428000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren 2,88 USDT, nach Gebühren 2,26 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11910000, Hyperliquid-Kurs 0,11903500 USDT. Stop 0,11142857 USDT aus 3 × ATR (0,00127857), Menge 7’557,86832849, Einsatz 900,14 USDT, geplantes Verlustrisiko 59,72 USDT, Einstiegsgebühr 0,90 USDT.
  - Ausstieg 16.12.2026 15:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11800000 USDT, Gebühr 0,89 USDT, Ergebnis vor Gebühren -8,31 USDT, nach Gebühren -10,11 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 87,07428571 USDT aus 3 × ATR (1,01142857), Menge 11,22945468, Einsatz 943,72 USDT, geplantes Verlustrisiko 35,99 USDT, Einstiegsgebühr 0,94 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04740000, Hyperliquid-Kurs 0,04717000 USDT. Stop 0,05014286 USDT aus 3 × ATR (0,00091429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 87,07428571 USDT aus 3 × ATR (1,01142857), Menge 19,36401343, Einsatz 1’627,35 USDT, geplantes Verlustrisiko 62,07 USDT, Einstiegsgebühr 1,63 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 87,07428571 USDT aus 3 × ATR (1,01142857), Menge 0,60050710, Einsatz 50,47 USDT, geplantes Verlustrisiko 1,92 USDT, Einstiegsgebühr 0,05 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 90,10857143 USDT aus 3 × ATR (1,01142857), Menge 7,97805559, Einsatz 670,48 USDT, geplantes Verlustrisiko 49,80 USDT, Einstiegsgebühr 0,67 USDT.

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
