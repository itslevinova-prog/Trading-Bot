# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 16:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’138,75 USDT wert (-8,61 %, Kursstand 16.12.2026 16:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’420,72 USDT | 4,21 % | 12,82 Pp. | 356 | 369,29 USDT | 0,85× |
| a | normal | 8’976,84 USDT | -10,23 % | -1,62 Pp. | 265 | 366,74 USDT | -3,01× |
| a | aggressiv | 8’770,91 USDT | -12,29 % | -3,68 Pp. | 110 | 336,23 USDT | -4,47× |
| b | vorsichtig | 9’862,43 USDT | -1,38 % | 7,24 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’804,28 USDT | -1,96 % | 6,66 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’603,12 USDT | -3,97 % | 4,64 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’974,95 USDT | -0,25 % | 11,84 Pp. | 489 | 351,10 USDT | 0,24× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’773,16 USDT | -2,27 % | 9,83 Pp. | 281 | 231,08 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’611,18 USDT | -3,89 % | 8,21 Pp. | 131 | 227,30 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’164,23 USDT | 1,64 % | 13,74 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’347,31 USDT | 3,47 % | 15,57 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’837,02 USDT | 8,37 % | 20,46 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’309,64000000 USDT (16.12.2026 16:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72080000 USDT (16.12.2026 16:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52100000 USDT (16.12.2026 16:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00227800 USDT (16.12.2026 16:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03952000 USDT (16.12.2026 16:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11730000 USDT (16.12.2026 16:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09710000 USDT (16.12.2026 16:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 11,22945468. Letzter Kurs 84,13000000 USDT (16.12.2026 16:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 1’438,64054661. Letzter Kurs 0,31560000 USDT (16.12.2026 16:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01143714 USDT, Menge 31’718,75708132. Letzter Kurs 0,01201000 USDT (16.12.2026 16:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 8,58976757. Letzter Kurs 0,06530000 USDT (16.12.2026 16:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’309,64000000 USDT (16.12.2026 16:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72080000 USDT (16.12.2026 16:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52100000 USDT (16.12.2026 16:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00227800 USDT (16.12.2026 16:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03952000 USDT (16.12.2026 16:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11730000 USDT (16.12.2026 16:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09710000 USDT (16.12.2026 16:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 19,36401343. Letzter Kurs 84,13000000 USDT (16.12.2026 16:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 41,99877886. Letzter Kurs 0,31560000 USDT (16.12.2026 16:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01143714 USDT, Menge 20’181,00672455. Letzter Kurs 0,01201000 USDT (16.12.2026 16:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 14,81215066. Letzter Kurs 0,06530000 USDT (16.12.2026 16:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’309,64000000 USDT (16.12.2026 16:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72080000 USDT (16.12.2026 16:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03952000 USDT (16.12.2026 16:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11730000 USDT (16.12.2026 16:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09710000 USDT (16.12.2026 16:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 0,60050710. Letzter Kurs 84,13000000 USDT (16.12.2026 16:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’672,34000000 USDT (16.12.2026 16:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’672,34000000 USDT (16.12.2026 16:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’672,34000000 USDT (16.12.2026 16:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’309,64000000 USDT (16.12.2026 16:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72080000 USDT (16.12.2026 16:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09650000 USDT (16.12.2026 16:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52100000 USDT (16.12.2026 16:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,10000000 USDT (16.12.2026 16:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00227800 USDT (16.12.2026 16:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03952000 USDT (16.12.2026 16:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11730000 USDT (16.12.2026 16:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09710000 USDT (16.12.2026 16:31 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06010000 USDT (16.12.2026 16:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01088000 USDT (16.12.2026 16:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04312300 USDT (16.12.2026 16:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 7,97805559. Letzter Kurs 84,13000000 USDT (16.12.2026 16:31 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31030000 USDT (16.12.2026 16:31 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00281000 USDT (16.12.2026 16:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 1’685,00111994. Letzter Kurs 0,31560000 USDT (16.12.2026 16:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01085429 USDT, Menge 41’907,27060239. Letzter Kurs 0,01201000 USDT (16.12.2026 16:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 11’293,59102171. Letzter Kurs 0,06530000 USDT (16.12.2026 16:31 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:16 UTC, Stop 0,06192857 USDT, Menge 822,08918907. Letzter Kurs 0,06790000 USDT (16.12.2026 16:31 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:21 UTC, Stop 0,00171814 USDT, Menge 243’413,38697241. Letzter Kurs 0,00183900 USDT (16.12.2026 16:31 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:26 UTC, Stop 0,10250000 USDT, Menge 61,41063103. Letzter Kurs 0,09140000 USDT (16.12.2026 16:31 UTC).
- **ICP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:31 UTC, Stop 1,19371429 USDT, Menge 366,34972962. Letzter Kurs 1,32700000 USDT (16.12.2026 16:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’309,64000000 USDT (16.12.2026 16:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72080000 USDT (16.12.2026 16:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09650000 USDT (16.12.2026 16:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52100000 USDT (16.12.2026 16:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,10000000 USDT (16.12.2026 16:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00227800 USDT (16.12.2026 16:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03952000 USDT (16.12.2026 16:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11730000 USDT (16.12.2026 16:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09710000 USDT (16.12.2026 16:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04312300 USDT (16.12.2026 16:31 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 10,64617497. Letzter Kurs 84,13000000 USDT (16.12.2026 16:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 129,88800399. Letzter Kurs 0,31560000 USDT (16.12.2026 16:31 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01085429 USDT, Menge 20’841,60682935. Letzter Kurs 0,01201000 USDT (16.12.2026 16:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 121,99105235. Letzter Kurs 0,06530000 USDT (16.12.2026 16:31 UTC).
- **ICP (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:31 UTC, Stop 1,19371429 USDT, Menge 0,70873212. Letzter Kurs 1,32700000 USDT (16.12.2026 16:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’309,64000000 USDT (16.12.2026 16:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72080000 USDT (16.12.2026 16:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09650000 USDT (16.12.2026 16:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52100000 USDT (16.12.2026 16:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 4,99046471. Letzter Kurs 0,31560000 USDT (16.12.2026 16:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’672,34000000 USDT (16.12.2026 16:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,10000000 USDT (16.12.2026 16:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’672,34000000 USDT (16.12.2026 16:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,10000000 USDT (16.12.2026 16:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’672,34000000 USDT (16.12.2026 16:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,10000000 USDT (16.12.2026 16:31 UTC).

## Letzte 15 Trades

- **BCH (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 177,50000000, Hyperliquid-Kurs 177,32500000 USDT. Stop 171,84285714 USDT aus 3 × ATR (1,88571429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 176,70000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **BCH (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 177,50000000, Hyperliquid-Kurs 177,32500000 USDT. Stop 166,18571429 USDT aus 3 × ATR (1,88571429), Menge 2,71764980, Einsatz 482,38 USDT, geplantes Verlustrisiko 31,68 USDT, Einstiegsgebühr 0,48 USDT.
  - Ausstieg 16.12.2026 16:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 176,70000000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren -2,17 USDT, nach Gebühren -3,14 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,32700000, Hyperliquid-Kurs 1,32490000 USDT. Stop 1,19371429 USDT aus 3 × ATR (0,02221429), Menge 366,34972962, Einsatz 486,15 USDT, geplantes Verlustrisiko 49,75 USDT, Einstiegsgebühr 0,49 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,32700000, Hyperliquid-Kurs 1,32490000 USDT. Stop 1,19371429 USDT aus 3 × ATR (0,02221429), Menge 0,70873212, Einsatz 0,94 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09230000, Hyperliquid-Kurs 0,09214700 USDT. Stop 0,10250000 USDT aus 3 × ATR (0,00170000), Menge 61,41063103, Einsatz 5,67 USDT, geplantes Verlustrisiko 0,64 USDT, Einstiegsgebühr 0,01 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04760000, Hyperliquid-Kurs 0,04743000 USDT. Stop 0,04505000 USDT aus 3 × ATR (0,00085000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04780000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04760000, Hyperliquid-Kurs 0,04743000 USDT. Stop 0,04250000 USDT aus 3 × ATR (0,00085000), Menge 9’599,80711438, Einsatz 456,95 USDT, geplantes Verlustrisiko 49,82 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 16:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04780000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren 1,92 USDT, nach Gebühren 1,00 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184500, Hyperliquid-Kurs 0,00184400 USDT. Stop 0,00171814 USDT aus 3 × ATR (0,00002114), Menge 243’413,38697241, Einsatz 449,10 USDT, geplantes Verlustrisiko 31,75 USDT, Einstiegsgebühr 0,45 USDT.
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07113000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07926343 USDT aus 3 × ATR (0,00135557), Menge 832,52292160, Einsatz 59,22 USDT, geplantes Verlustrisiko 6,83 USDT, Einstiegsgebühr 0,03 USDT.
  - Ausstieg 16.12.2026 16:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07119100 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren -0,05 USDT, nach Gebühren -0,10 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06780000, Hyperliquid-Kurs 0,06780200 USDT. Stop 0,06192857 USDT aus 3 × ATR (0,00097857), Menge 822,08918907, Einsatz 55,74 USDT, geplantes Verlustrisiko 4,93 USDT, Einstiegsgebühr 0,06 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00183700, Hyperliquid-Kurs 0,00183700 USDT. Stop 0,00177357 USDT aus 3 × ATR (0,00002114), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00183800 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06820000, Hyperliquid-Kurs 0,06793600 USDT. Stop 0,07113571 USDT aus 3 × ATR (0,00097857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06780000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06820000, Hyperliquid-Kurs 0,06793600 USDT. Stop 0,07407143 USDT aus 3 × ATR (0,00097857), Menge 8’284,62916203, Einsatz 565,01 USDT, geplantes Verlustrisiko 49,82 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 16.12.2026 16:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06780000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren 3,31 USDT, nach Gebühren 2,19 USDT.
- **BSV (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,50400000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 14,24628571 USDT aus 3 × ATR (0,12371429), Menge 6,80150601, Einsatz 91,85 USDT, geplantes Verlustrisiko 5,13 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 16.12.2026 16:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,44550000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren 0,40 USDT, nach Gebühren 0,32 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00183700, Hyperliquid-Kurs 0,00183700 USDT. Stop 0,00171014 USDT aus 3 × ATR (0,00002114), Menge 322’203,98610882, Einsatz 591,89 USDT, geplantes Verlustrisiko 42,02 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 16.12.2026 16:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00183800 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 0,32 USDT, nach Gebühren -0,86 USDT.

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
