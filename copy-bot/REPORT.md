# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 17:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’205,21 USDT wert (-7,95 %, Kursstand 16.12.2026 17:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’365,44 USDT | 3,65 % | 11,60 Pp. | 363 | 375,26 USDT | 0,82× |
| a | normal | 8’924,82 USDT | -10,75 % | -2,80 Pp. | 271 | 371,48 USDT | -3,00× |
| a | aggressiv | 8’736,11 USDT | -12,64 % | -4,69 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’852,81 USDT | -1,47 % | 6,48 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’785,24 USDT | -2,15 % | 5,80 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’566,16 USDT | -4,34 % | 3,61 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’905,19 USDT | -0,95 % | 10,51 Pp. | 504 | 362,48 USDT | 0,16× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’698,12 USDT | -3,02 % | 8,44 Pp. | 288 | 234,48 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’552,13 USDT | -4,48 % | 6,98 Pp. | 133 | 227,30 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’148,67 USDT | 1,49 % | 12,94 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’315,82 USDT | 3,16 % | 14,61 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’775,14 USDT | 7,75 % | 19,21 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’317,23000000 USDT (16.12.2026 17:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72370000 USDT (16.12.2026 17:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52700000 USDT (16.12.2026 17:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00229800 USDT (16.12.2026 17:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03966000 USDT (16.12.2026 17:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11790000 USDT (16.12.2026 17:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09760000 USDT (16.12.2026 17:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 8,58976757. Letzter Kurs 0,06510000 USDT (16.12.2026 17:11 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,27300000 USDT (16.12.2026 17:11 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,85871429 USDT, Menge 463,80559162. Letzter Kurs 0,81300000 USDT (16.12.2026 17:11 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05404000 USDT (16.12.2026 17:11 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 17:11 UTC, Stop 0,33027143 USDT, Menge 1’434,44415514. Letzter Kurs 0,31750000 USDT (16.12.2026 17:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’317,23000000 USDT (16.12.2026 17:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72370000 USDT (16.12.2026 17:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52700000 USDT (16.12.2026 17:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00229800 USDT (16.12.2026 17:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03966000 USDT (16.12.2026 17:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11790000 USDT (16.12.2026 17:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09760000 USDT (16.12.2026 17:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 14,81215066. Letzter Kurs 0,06510000 USDT (16.12.2026 17:11 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,27300000 USDT (16.12.2026 17:11 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,85871429 USDT, Menge 300,81187238. Letzter Kurs 0,81300000 USDT (16.12.2026 17:11 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05404000 USDT (16.12.2026 17:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 17:06 UTC, Stop 0,08734286 USDT, Menge 0,00000000. Letzter Kurs 0,09240000 USDT (16.12.2026 17:11 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 17:11 UTC, Stop 0,33027143 USDT, Menge 41,91200132. Letzter Kurs 0,31750000 USDT (16.12.2026 17:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’317,23000000 USDT (16.12.2026 17:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72370000 USDT (16.12.2026 17:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03966000 USDT (16.12.2026 17:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11790000 USDT (16.12.2026 17:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09760000 USDT (16.12.2026 17:11 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,27300000 USDT (16.12.2026 17:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’982,67000000 USDT (16.12.2026 17:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’982,67000000 USDT (16.12.2026 17:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’982,67000000 USDT (16.12.2026 17:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’317,23000000 USDT (16.12.2026 17:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72370000 USDT (16.12.2026 17:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09770000 USDT (16.12.2026 17:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52700000 USDT (16.12.2026 17:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,25000000 USDT (16.12.2026 17:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00229800 USDT (16.12.2026 17:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03966000 USDT (16.12.2026 17:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11790000 USDT (16.12.2026 17:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09760000 USDT (16.12.2026 17:11 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06020000 USDT (16.12.2026 17:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04333700 USDT (16.12.2026 17:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31140000 USDT (16.12.2026 17:11 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00278000 USDT (16.12.2026 17:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 11’293,59102171. Letzter Kurs 0,06510000 USDT (16.12.2026 17:11 UTC).
- **BCH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:36 UTC, Stop 188,38571429 USDT, Menge 1,68460629. Letzter Kurs 177,40000000 USDT (16.12.2026 17:11 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,27300000 USDT (16.12.2026 17:11 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,90242857 USDT, Menge 557,05646099. Letzter Kurs 0,81300000 USDT (16.12.2026 17:11 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05404000 USDT (16.12.2026 17:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:06 UTC, Stop 0,08228571 USDT, Menge 4’819,48947173. Letzter Kurs 0,09240000 USDT (16.12.2026 17:11 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:06 UTC, Stop 0,06266114 USDT, Menge 5’998,75320096. Letzter Kurs 0,07034800 USDT (16.12.2026 17:11 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:11 UTC, Stop 0,34304286 USDT, Menge 1’890,17815026. Letzter Kurs 0,31750000 USDT (16.12.2026 17:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:11 UTC, Stop 0,05310000 USDT, Menge 580,72978911. Letzter Kurs 0,04800000 USDT (16.12.2026 17:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’317,23000000 USDT (16.12.2026 17:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72370000 USDT (16.12.2026 17:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09770000 USDT (16.12.2026 17:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52700000 USDT (16.12.2026 17:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,25000000 USDT (16.12.2026 17:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00229800 USDT (16.12.2026 17:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03966000 USDT (16.12.2026 17:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11790000 USDT (16.12.2026 17:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09760000 USDT (16.12.2026 17:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04333700 USDT (16.12.2026 17:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 121,99105235. Letzter Kurs 0,06510000 USDT (16.12.2026 17:11 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,27300000 USDT (16.12.2026 17:11 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,90242857 USDT, Menge 283,29617344. Letzter Kurs 0,81300000 USDT (16.12.2026 17:11 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 17:11 UTC, Stop 0,34304286 USDT, Menge 115,95493169. Letzter Kurs 0,31750000 USDT (16.12.2026 17:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’317,23000000 USDT (16.12.2026 17:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72370000 USDT (16.12.2026 17:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09770000 USDT (16.12.2026 17:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52700000 USDT (16.12.2026 17:11 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 17:11 UTC, Stop 0,34304286 USDT, Menge 4,96016770. Letzter Kurs 0,31750000 USDT (16.12.2026 17:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’982,67000000 USDT (16.12.2026 17:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,25000000 USDT (16.12.2026 17:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’982,67000000 USDT (16.12.2026 17:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,25000000 USDT (16.12.2026 17:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’982,67000000 USDT (16.12.2026 17:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,25000000 USDT (16.12.2026 17:11 UTC).

## Letzte 15 Trades

- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01148929 USDT aus 3 × ATR (0,00019357), Menge 37’618,21514263, Einsatz 454,05 USDT, geplantes Verlustrisiko 22,73 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren -0,38 USDT, nach Gebühren -1,28 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01148929 USDT aus 3 × ATR (0,00019357), Menge 765,49263578, Einsatz 9,24 USDT, geplantes Verlustrisiko 0,46 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01090857 USDT aus 3 × ATR (0,00019357), Menge 41’869,14658272, Einsatz 505,36 USDT, geplantes Verlustrisiko 49,59 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren -0,42 USDT, nach Gebühren -1,43 USDT.
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,44000000, Hyperliquid-Kurs 4,43340000 USDT. Stop 4,75714286 USDT aus 3 × ATR (0,05285714), Menge 27,70445143, Einsatz 123,01 USDT, geplantes Verlustrisiko 9,04 USDT, Einstiegsgebühr 0,12 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,43000000 USDT, Gebühr 0,12 USDT, Ergebnis vor Gebühren 0,28 USDT, nach Gebühren 0,03 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01090857 USDT aus 3 × ATR (0,00019357), Menge 3’118,78890444, Einsatz 37,64 USDT, geplantes Verlustrisiko 3,69 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,11 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01090857 USDT aus 3 × ATR (0,00019357), Menge 130,84627741, Einsatz 1,58 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,33027143 USDT aus 3 × ATR (0,00425714), Menge 1’434,44415514, Einsatz 455,44 USDT, geplantes Verlustrisiko 19,25 USDT, Einstiegsgebühr 0,46 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,33027143 USDT aus 3 × ATR (0,00425714), Menge 41,91200132, Einsatz 13,31 USDT, geplantes Verlustrisiko 0,56 USDT, Einstiegsgebühr 0,01 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,34304286 USDT aus 3 × ATR (0,00425714), Menge 1’890,17815026, Einsatz 600,13 USDT, geplantes Verlustrisiko 49,53 USDT, Einstiegsgebühr 0,60 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04800000, Hyperliquid-Kurs 0,04783000 USDT. Stop 0,05310000 USDT aus 3 × ATR (0,00085000), Menge 580,72978911, Einsatz 27,88 USDT, geplantes Verlustrisiko 3,02 USDT, Einstiegsgebühr 0,03 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,34304286 USDT aus 3 × ATR (0,00425714), Menge 115,95493169, Einsatz 36,82 USDT, geplantes Verlustrisiko 3,04 USDT, Einstiegsgebühr 0,04 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,34304286 USDT aus 3 × ATR (0,00425714), Menge 4,96016770, Einsatz 1,57 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,30501429 USDT aus 3 × ATR (0,00412857), Menge 1’438,64054661, Einsatz 456,62 USDT, geplantes Verlustrisiko 18,71 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 17:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31710000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren -0,43 USDT, nach Gebühren -1,34 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,48300000, Hyperliquid-Kurs 5,47870000 USDT. Stop 5,67307143 USDT aus 3 × ATR (0,06335714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,49500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31740000, Hyperliquid-Kurs 0,31737500 USDT. Stop 0,30501429 USDT aus 3 × ATR (0,00412857), Menge 41,99877886, Einsatz 13,33 USDT, geplantes Verlustrisiko 0,55 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 17:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31710000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,04 USDT.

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
