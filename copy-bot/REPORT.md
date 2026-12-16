# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 16:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’155,28 USDT wert (-8,45 %, Kursstand 16.12.2026 16:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’399,39 USDT | 3,99 % | 12,44 Pp. | 358 | 370,80 USDT | 0,84× |
| a | normal | 8’956,48 USDT | -10,44 % | -1,99 Pp. | 267 | 367,70 USDT | -3,01× |
| a | aggressiv | 8’765,19 USDT | -12,35 % | -3,90 Pp. | 110 | 336,23 USDT | -4,47× |
| b | vorsichtig | 9’860,03 USDT | -1,40 % | 7,05 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’799,54 USDT | -2,00 % | 6,44 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’593,93 USDT | -4,06 % | 4,39 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’942,16 USDT | -0,58 % | 11,36 Pp. | 496 | 356,31 USDT | 0,19× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’745,17 USDT | -2,55 % | 9,39 Pp. | 284 | 232,07 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’608,25 USDT | -3,92 % | 8,02 Pp. | 131 | 227,30 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’156,57 USDT | 1,57 % | 13,50 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’331,77 USDT | 3,32 % | 15,25 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’806,03 USDT | 8,06 % | 20,00 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’311,53000000 USDT (16.12.2026 16:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72050000 USDT (16.12.2026 16:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52300000 USDT (16.12.2026 16:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00228900 USDT (16.12.2026 16:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04003000 USDT (16.12.2026 16:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11760000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 11,22945468. Letzter Kurs 84,26000000 USDT (16.12.2026 16:46 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 1’438,64054661. Letzter Kurs 0,31740000 USDT (16.12.2026 16:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 8,58976757. Letzter Kurs 0,06510000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:46 UTC, Stop 0,09203571 USDT, Menge 3’856,27218295. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 16:46 UTC, Stop 5,67307143 USDT, Menge 0,00000000. Letzter Kurs 5,48300000 USDT (16.12.2026 16:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’311,53000000 USDT (16.12.2026 16:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72050000 USDT (16.12.2026 16:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52300000 USDT (16.12.2026 16:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00228900 USDT (16.12.2026 16:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04003000 USDT (16.12.2026 16:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11760000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 19,36401343. Letzter Kurs 84,26000000 USDT (16.12.2026 16:46 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 41,99877886. Letzter Kurs 0,31740000 USDT (16.12.2026 16:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 14,81215066. Letzter Kurs 0,06510000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:46 UTC, Stop 0,09203571 USDT, Menge 2’425,91759411. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’311,53000000 USDT (16.12.2026 16:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72050000 USDT (16.12.2026 16:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04003000 USDT (16.12.2026 16:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11760000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 0,60050710. Letzter Kurs 84,26000000 USDT (16.12.2026 16:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’749,52000000 USDT (16.12.2026 16:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’749,52000000 USDT (16.12.2026 16:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’749,52000000 USDT (16.12.2026 16:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’311,53000000 USDT (16.12.2026 16:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72050000 USDT (16.12.2026 16:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09630000 USDT (16.12.2026 16:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52300000 USDT (16.12.2026 16:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,80000000 USDT (16.12.2026 16:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00228900 USDT (16.12.2026 16:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04003000 USDT (16.12.2026 16:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11760000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06020000 USDT (16.12.2026 16:46 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04347100 USDT (16.12.2026 16:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 7,97805559. Letzter Kurs 84,26000000 USDT (16.12.2026 16:46 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31040000 USDT (16.12.2026 16:46 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00279000 USDT (16.12.2026 16:46 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 1’685,00111994. Letzter Kurs 0,31740000 USDT (16.12.2026 16:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 11’293,59102171. Letzter Kurs 0,06510000 USDT (16.12.2026 16:46 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:26 UTC, Stop 0,10250000 USDT, Menge 61,41063103. Letzter Kurs 0,09210000 USDT (16.12.2026 16:46 UTC).
- **BCH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:36 UTC, Stop 188,38571429 USDT, Menge 1,68460629. Letzter Kurs 177,40000000 USDT (16.12.2026 16:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:41 UTC, Stop 0,07357143 USDT, Menge 8’290,64031577. Letzter Kurs 0,06780000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:46 UTC, Stop 0,08687143 USDT, Menge 4’729,07820526. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:46 UTC, Stop 5,86314286 USDT, Menge 73,38241770. Letzter Kurs 5,48300000 USDT (16.12.2026 16:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’311,53000000 USDT (16.12.2026 16:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72050000 USDT (16.12.2026 16:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09630000 USDT (16.12.2026 16:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52300000 USDT (16.12.2026 16:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,80000000 USDT (16.12.2026 16:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00228900 USDT (16.12.2026 16:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04003000 USDT (16.12.2026 16:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11760000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04347100 USDT (16.12.2026 16:46 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 10,64617497. Letzter Kurs 84,26000000 USDT (16.12.2026 16:46 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 129,88800399. Letzter Kurs 0,31740000 USDT (16.12.2026 16:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 121,99105235. Letzter Kurs 0,06510000 USDT (16.12.2026 16:46 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:46 UTC, Stop 0,08687143 USDT, Menge 2’421,55953713. Letzter Kurs 0,09720000 USDT (16.12.2026 16:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’311,53000000 USDT (16.12.2026 16:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72050000 USDT (16.12.2026 16:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09630000 USDT (16.12.2026 16:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52300000 USDT (16.12.2026 16:46 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 4,99046471. Letzter Kurs 0,31740000 USDT (16.12.2026 16:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’749,52000000 USDT (16.12.2026 16:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,80000000 USDT (16.12.2026 16:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’749,52000000 USDT (16.12.2026 16:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,80000000 USDT (16.12.2026 16:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’749,52000000 USDT (16.12.2026 16:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,80000000 USDT (16.12.2026 16:46 UTC).

## Letzte 15 Trades

- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 16:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,76200000, Hyperliquid-Kurs 1,75780000 USDT. Stop 1,82242857 USDT aus 3 × ATR (0,02014286), Menge 215,04820307, Einsatz 378,91 USDT, geplantes Verlustrisiko 13,77 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 16.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,76600000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren -0,86 USDT, nach Gebühren -1,62 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 16:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,76200000, Hyperliquid-Kurs 1,75780000 USDT. Stop 1,82242857 USDT aus 3 × ATR (0,02014286), Menge 136,82406347, Einsatz 241,08 USDT, geplantes Verlustrisiko 8,76 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,76600000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren -0,55 USDT, nach Gebühren -1,03 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,76200000, Hyperliquid-Kurs 1,75780000 USDT. Stop 1,88285714 USDT aus 3 × ATR (0,02014286), Menge 400,54325990, Einsatz 705,76 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,71 USDT.
  - Ausstieg 16.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,76600000 USDT, Gebühr 0,71 USDT, Ergebnis vor Gebühren -1,60 USDT, nach Gebühren -3,02 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00183400, Hyperliquid-Kurs 0,00183000 USDT. Stop 0,00196086 USDT aus 3 × ATR (0,00002114), Menge 91’702,71902578, Einsatz 168,18 USDT, geplantes Verlustrisiko 11,98 USDT, Einstiegsgebühr 0,17 USDT.
  - Ausstieg 16.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00183600 USDT, Gebühr 0,17 USDT, Ergebnis vor Gebühren -0,18 USDT, nach Gebühren -0,52 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 16:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,76200000, Hyperliquid-Kurs 1,75780000 USDT. Stop 1,88285714 USDT aus 3 × ATR (0,02014286), Menge 142,92308102, Einsatz 251,83 USDT, geplantes Verlustrisiko 17,79 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,76600000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -0,57 USDT, nach Gebühren -1,08 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,09203571 USDT aus 3 × ATR (0,00172143), Menge 3’856,27218295, Einsatz 374,83 USDT, geplantes Verlustrisiko 20,64 USDT, Einstiegsgebühr 0,37 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,48300000, Hyperliquid-Kurs 5,47870000 USDT. Stop 5,67307143 USDT aus 3 × ATR (0,06335714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,09203571 USDT aus 3 × ATR (0,00172143), Menge 2’425,91759411, Einsatz 235,80 USDT, geplantes Verlustrisiko 12,99 USDT, Einstiegsgebühr 0,24 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,08687143 USDT aus 3 × ATR (0,00172143), Menge 4’729,07820526, Einsatz 459,67 USDT, geplantes Verlustrisiko 49,72 USDT, Einstiegsgebühr 0,46 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,48300000, Hyperliquid-Kurs 5,47870000 USDT. Stop 5,86314286 USDT aus 3 × ATR (0,06335714), Menge 73,38241770, Einsatz 402,36 USDT, geplantes Verlustrisiko 28,73 USDT, Einstiegsgebühr 0,40 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,08687143 USDT aus 3 × ATR (0,00172143), Menge 2’421,55953713, Einsatz 235,38 USDT, geplantes Verlustrisiko 25,46 USDT, Einstiegsgebühr 0,24 USDT.
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01113000, Hyperliquid-Kurs 0,01111100 USDT. Stop 0,01018714 USDT aus 3 × ATR (0,00015714), Menge 23’059,59202900, Einsatz 256,65 USDT, geplantes Verlustrisiko 22,23 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 16.12.2026 16:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01086000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -6,23 USDT, nach Gebühren -6,73 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,32700000, Hyperliquid-Kurs 1,32490000 USDT. Stop 1,19371429 USDT aus 3 × ATR (0,02221429), Menge 366,34972962, Einsatz 486,15 USDT, geplantes Verlustrisiko 49,75 USDT, Einstiegsgebühr 0,49 USDT.
  - Ausstieg 16.12.2026 16:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,32000000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren -2,56 USDT, nach Gebühren -3,53 USDT.
- **ICP (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,32700000, Hyperliquid-Kurs 1,32490000 USDT. Stop 1,19371429 USDT aus 3 × ATR (0,02221429), Menge 0,70873212, Einsatz 0,94 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,32000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,01 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06749100 USDT. Stop 0,07357143 USDT aus 3 × ATR (0,00097857), Menge 8’290,64031577, Einsatz 561,28 USDT, geplantes Verlustrisiko 49,85 USDT, Einstiegsgebühr 0,56 USDT.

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
