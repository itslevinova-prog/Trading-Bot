# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 17:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’220,48 USDT wert (-7,80 %, Kursstand 16.12.2026 17:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’360,36 USDT | 3,60 % | 11,40 Pp. | 360 | 373,44 USDT | 0,82× |
| a | normal | 8’926,04 USDT | -10,74 % | -2,94 Pp. | 269 | 371,43 USDT | -3,00× |
| a | aggressiv | 8’730,56 USDT | -12,69 % | -4,90 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’850,60 USDT | -1,49 % | 6,30 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’780,87 USDT | -2,19 % | 5,60 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’557,68 USDT | -4,42 % | 3,37 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’914,40 USDT | -0,86 % | 10,45 Pp. | 499 | 358,46 USDT | 0,18× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’693,55 USDT | -3,06 % | 8,24 Pp. | 286 | 234,33 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’551,13 USDT | -4,49 % | 6,82 Pp. | 131 | 227,30 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’147,79 USDT | 1,48 % | 12,79 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’314,07 USDT | 3,14 % | 14,45 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’772,01 USDT | 7,72 % | 19,03 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’316,70000000 USDT (16.12.2026 17:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72430000 USDT (16.12.2026 17:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52700000 USDT (16.12.2026 17:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00230600 USDT (16.12.2026 17:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03998000 USDT (16.12.2026 17:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11810000 USDT (16.12.2026 17:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09830000 USDT (16.12.2026 17:01 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 1’438,64054661. Letzter Kurs 0,31950000 USDT (16.12.2026 17:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 8,58976757. Letzter Kurs 0,06540000 USDT (16.12.2026 17:01 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 16:46 UTC, Stop 5,67307143 USDT, Menge 0,00000000. Letzter Kurs 5,51600000 USDT (16.12.2026 17:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,28100000 USDT (16.12.2026 17:01 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,85871429 USDT, Menge 463,80559162. Letzter Kurs 0,81700000 USDT (16.12.2026 17:01 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05414100 USDT (16.12.2026 17:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’316,70000000 USDT (16.12.2026 17:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72430000 USDT (16.12.2026 17:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52700000 USDT (16.12.2026 17:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00230600 USDT (16.12.2026 17:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03998000 USDT (16.12.2026 17:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11810000 USDT (16.12.2026 17:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09830000 USDT (16.12.2026 17:01 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 41,99877886. Letzter Kurs 0,31950000 USDT (16.12.2026 17:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 14,81215066. Letzter Kurs 0,06540000 USDT (16.12.2026 17:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,28100000 USDT (16.12.2026 17:01 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,85871429 USDT, Menge 300,81187238. Letzter Kurs 0,81700000 USDT (16.12.2026 17:01 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05414100 USDT (16.12.2026 17:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’316,70000000 USDT (16.12.2026 17:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72430000 USDT (16.12.2026 17:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03998000 USDT (16.12.2026 17:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11810000 USDT (16.12.2026 17:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09830000 USDT (16.12.2026 17:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,28100000 USDT (16.12.2026 17:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’053,96000000 USDT (16.12.2026 17:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’053,96000000 USDT (16.12.2026 17:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’053,96000000 USDT (16.12.2026 17:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’316,70000000 USDT (16.12.2026 17:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72430000 USDT (16.12.2026 17:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09770000 USDT (16.12.2026 17:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52700000 USDT (16.12.2026 17:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,22000000 USDT (16.12.2026 17:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00230600 USDT (16.12.2026 17:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03998000 USDT (16.12.2026 17:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11810000 USDT (16.12.2026 17:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09830000 USDT (16.12.2026 17:01 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06050000 USDT (16.12.2026 17:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04358600 USDT (16.12.2026 17:01 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31300000 USDT (16.12.2026 17:01 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00278000 USDT (16.12.2026 17:01 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 1’685,00111994. Letzter Kurs 0,31950000 USDT (16.12.2026 17:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 11’293,59102171. Letzter Kurs 0,06540000 USDT (16.12.2026 17:01 UTC).
- **BCH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:36 UTC, Stop 188,38571429 USDT, Menge 1,68460629. Letzter Kurs 178,20000000 USDT (16.12.2026 17:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:41 UTC, Stop 0,07357143 USDT, Menge 8’290,64031577. Letzter Kurs 0,06810000 USDT (16.12.2026 17:01 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:46 UTC, Stop 5,86314286 USDT, Menge 73,38241770. Letzter Kurs 5,51600000 USDT (16.12.2026 17:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,28100000 USDT (16.12.2026 17:01 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,90242857 USDT, Menge 557,05646099. Letzter Kurs 0,81700000 USDT (16.12.2026 17:01 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05414100 USDT (16.12.2026 17:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’316,70000000 USDT (16.12.2026 17:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72430000 USDT (16.12.2026 17:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09770000 USDT (16.12.2026 17:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52700000 USDT (16.12.2026 17:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,22000000 USDT (16.12.2026 17:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00230600 USDT (16.12.2026 17:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03998000 USDT (16.12.2026 17:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11810000 USDT (16.12.2026 17:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09830000 USDT (16.12.2026 17:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04358600 USDT (16.12.2026 17:01 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 129,88800399. Letzter Kurs 0,31950000 USDT (16.12.2026 17:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 121,99105235. Letzter Kurs 0,06540000 USDT (16.12.2026 17:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,28100000 USDT (16.12.2026 17:01 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,90242857 USDT, Menge 283,29617344. Letzter Kurs 0,81700000 USDT (16.12.2026 17:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’316,70000000 USDT (16.12.2026 17:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72430000 USDT (16.12.2026 17:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09770000 USDT (16.12.2026 17:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52700000 USDT (16.12.2026 17:01 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 4,99046471. Letzter Kurs 0,31950000 USDT (16.12.2026 17:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’053,96000000 USDT (16.12.2026 17:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,22000000 USDT (16.12.2026 17:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’053,96000000 USDT (16.12.2026 17:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,22000000 USDT (16.12.2026 17:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’053,96000000 USDT (16.12.2026 17:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,22000000 USDT (16.12.2026 17:01 UTC).

## Letzte 15 Trades

- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09230000, Hyperliquid-Kurs 0,09214700 USDT. Stop 0,10250000 USDT aus 3 × ATR (0,00170000), Menge 61,41063103, Einsatz 5,67 USDT, geplantes Verlustrisiko 0,64 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 17:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09210000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 87,07428571 USDT aus 3 × ATR (1,01142857), Menge 11,22945468, Einsatz 943,72 USDT, geplantes Verlustrisiko 35,99 USDT, Einstiegsgebühr 0,94 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,48000000 USDT, Gebühr 0,95 USDT, Ergebnis vor Gebühren -4,94 USDT, nach Gebühren -6,83 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,09203571 USDT aus 3 × ATR (0,00172143), Menge 3’856,27218295, Einsatz 374,83 USDT, geplantes Verlustrisiko 20,64 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09770000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren 1,93 USDT, nach Gebühren 1,18 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 87,07428571 USDT aus 3 × ATR (1,01142857), Menge 19,36401343, Einsatz 1’627,35 USDT, geplantes Verlustrisiko 62,07 USDT, Einstiegsgebühr 1,63 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,48000000 USDT, Gebühr 1,64 USDT, Ergebnis vor Gebühren -8,52 USDT, nach Gebühren -11,78 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,09203571 USDT aus 3 × ATR (0,00172143), Menge 2’425,91759411, Einsatz 235,80 USDT, geplantes Verlustrisiko 12,99 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09770000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren 1,21 USDT, nach Gebühren 0,74 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 87,07428571 USDT aus 3 × ATR (1,01142857), Menge 0,60050710, Einsatz 50,47 USDT, geplantes Verlustrisiko 1,92 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,48000000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,26 USDT, nach Gebühren -0,37 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 90,10857143 USDT aus 3 × ATR (1,01142857), Menge 7,97805559, Einsatz 670,48 USDT, geplantes Verlustrisiko 49,80 USDT, Einstiegsgebühr 0,67 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,48000000 USDT, Gebühr 0,67 USDT, Ergebnis vor Gebühren -3,51 USDT, nach Gebühren -4,85 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,08687143 USDT aus 3 × ATR (0,00172143), Menge 4’729,07820526, Einsatz 459,67 USDT, geplantes Verlustrisiko 49,72 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09770000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren 2,36 USDT, nach Gebühren 1,44 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,04000000, Hyperliquid-Kurs 83,99650000 USDT. Stop 90,10857143 USDT aus 3 × ATR (1,01142857), Menge 10,64617497, Einsatz 894,70 USDT, geplantes Verlustrisiko 66,46 USDT, Einstiegsgebühr 0,89 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,48000000 USDT, Gebühr 0,90 USDT, Ergebnis vor Gebühren -4,68 USDT, nach Gebühren -6,48 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09720000, Hyperliquid-Kurs 0,09697000 USDT. Stop 0,08687143 USDT aus 3 × ATR (0,00172143), Menge 2’421,55953713, Einsatz 235,38 USDT, geplantes Verlustrisiko 25,46 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 16:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09770000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren 1,21 USDT, nach Gebühren 0,74 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,20485714 USDT aus 3 × ATR (0,02271429), Menge 735,21691356, Einsatz 935,93 USDT, geplantes Verlustrisiko 51,92 USDT, Einstiegsgebühr 0,94 USDT.
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,81500000, Hyperliquid-Kurs 0,81534000 USDT. Stop 0,85871429 USDT aus 3 × ATR (0,01457143), Menge 463,80559162, Einsatz 378,00 USDT, geplantes Verlustrisiko 21,05 USDT, Einstiegsgebühr 0,38 USDT.
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,05391000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04980900 USDT aus 3 × ATR (0,00136700), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,20485714 USDT aus 3 × ATR (0,02271429), Menge 1’265,64875355, Einsatz 1’611,17 USDT, geplantes Verlustrisiko 89,38 USDT, Einstiegsgebühr 1,61 USDT.
- **PENDLE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,81500000, Hyperliquid-Kurs 0,81534000 USDT. Stop 0,85871429 USDT aus 3 × ATR (0,01457143), Menge 300,81187238, Einsatz 245,16 USDT, geplantes Verlustrisiko 13,65 USDT, Einstiegsgebühr 0,25 USDT.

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
