# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 18:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’134,83 USDT wert (-8,65 %, Kursstand 16.12.2026 18:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’425,47 USDT | 4,25 % | 12,91 Pp. | 369 | 381,15 USDT | 0,83× |
| a | normal | 9’006,27 USDT | -9,94 % | -1,29 Pp. | 281 | 373,02 USDT | -2,98× |
| a | aggressiv | 8’786,07 USDT | -12,14 % | -3,49 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’862,99 USDT | -1,37 % | 7,28 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’805,40 USDT | -1,95 % | 6,71 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’605,30 USDT | -3,95 % | 4,70 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’924,77 USDT | -0,75 % | 11,38 Pp. | 524 | 377,40 USDT | 0,16× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’753,26 USDT | -2,47 % | 9,66 Pp. | 295 | 236,19 USDT | -1,85× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’587,27 USDT | -4,13 % | 8,00 Pp. | 141 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’153,91 USDT | 1,54 % | 13,67 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’326,29 USDT | 3,26 % | 15,39 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’794,40 USDT | 7,94 % | 20,08 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’320,27000000 USDT (16.12.2026 18:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,71730000 USDT (16.12.2026 18:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52300000 USDT (16.12.2026 18:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00227900 USDT (16.12.2026 18:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03832000 USDT (16.12.2026 18:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11730000 USDT (16.12.2026 18:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09750000 USDT (16.12.2026 18:26 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,29300000 USDT (16.12.2026 18:26 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05439100 USDT (16.12.2026 18:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08830000 USDT, Menge 8’792,16160647. Letzter Kurs 0,09340000 USDT (16.12.2026 18:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’320,27000000 USDT (16.12.2026 18:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,71730000 USDT (16.12.2026 18:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52300000 USDT (16.12.2026 18:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00227900 USDT (16.12.2026 18:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03832000 USDT (16.12.2026 18:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11730000 USDT (16.12.2026 18:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09750000 USDT (16.12.2026 18:26 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,29300000 USDT (16.12.2026 18:26 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05439100 USDT (16.12.2026 18:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08830000 USDT, Menge 2’523,18561212. Letzter Kurs 0,09340000 USDT (16.12.2026 18:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’320,27000000 USDT (16.12.2026 18:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,71730000 USDT (16.12.2026 18:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03832000 USDT (16.12.2026 18:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11730000 USDT (16.12.2026 18:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09750000 USDT (16.12.2026 18:26 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,29300000 USDT (16.12.2026 18:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’654,03000000 USDT (16.12.2026 18:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’654,03000000 USDT (16.12.2026 18:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’654,03000000 USDT (16.12.2026 18:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’320,27000000 USDT (16.12.2026 18:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,71730000 USDT (16.12.2026 18:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09700000 USDT (16.12.2026 18:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52300000 USDT (16.12.2026 18:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,26000000 USDT (16.12.2026 18:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00227900 USDT (16.12.2026 18:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03832000 USDT (16.12.2026 18:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11730000 USDT (16.12.2026 18:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09750000 USDT (16.12.2026 18:26 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04283200 USDT (16.12.2026 18:26 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31140000 USDT (16.12.2026 18:26 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00275000 USDT (16.12.2026 18:26 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,29300000 USDT (16.12.2026 18:26 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05439100 USDT (16.12.2026 18:26 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:21 UTC, Stop 5,85500000 USDT, Menge 0,00000000. Letzter Kurs 5,48900000 USDT (16.12.2026 18:26 UTC).
- **HBAR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:26 UTC, Stop 0,04112571 USDT, Menge 12’927,45137114. Letzter Kurs 0,04406000 USDT (16.12.2026 18:26 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:56 UTC, Stop 77,90857143 USDT, Menge 5,11961400. Letzter Kurs 83,36000000 USDT (16.12.2026 18:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08320000 USDT, Menge 4’784,27946625. Letzter Kurs 0,09340000 USDT (16.12.2026 18:26 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08701429 USDT, Menge 4’609,17415117. Letzter Kurs 0,09750000 USDT (16.12.2026 18:26 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:01 UTC, Stop 12,70885714 USDT, Menge 57,40740966. Letzter Kurs 13,46450000 USDT (16.12.2026 18:26 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:21 UTC, Stop 0,05997143 USDT, Menge 4’374,06078174. Letzter Kurs 0,06550000 USDT (16.12.2026 18:26 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:26 UTC, Stop 0,07317143 USDT, Menge 143,26438081. Letzter Kurs 0,06760000 USDT (16.12.2026 18:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’320,27000000 USDT (16.12.2026 18:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,71730000 USDT (16.12.2026 18:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09700000 USDT (16.12.2026 18:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52300000 USDT (16.12.2026 18:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,26000000 USDT (16.12.2026 18:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00227900 USDT (16.12.2026 18:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03832000 USDT (16.12.2026 18:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11730000 USDT (16.12.2026 18:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09750000 USDT (16.12.2026 18:26 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04283200 USDT (16.12.2026 18:26 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,29300000 USDT (16.12.2026 18:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08320000 USDT, Menge 2’775,65620654. Letzter Kurs 0,09340000 USDT (16.12.2026 18:26 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 18:26 UTC, Stop 0,07317143 USDT, Menge 53,13794511. Letzter Kurs 0,06760000 USDT (16.12.2026 18:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’320,27000000 USDT (16.12.2026 18:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,71730000 USDT (16.12.2026 18:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09700000 USDT (16.12.2026 18:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52300000 USDT (16.12.2026 18:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 18:01 UTC, Stop 0,08320000 USDT, Menge 16,84244920. Letzter Kurs 0,09340000 USDT (16.12.2026 18:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’654,03000000 USDT (16.12.2026 18:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,26000000 USDT (16.12.2026 18:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’654,03000000 USDT (16.12.2026 18:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,26000000 USDT (16.12.2026 18:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’654,03000000 USDT (16.12.2026 18:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,26000000 USDT (16.12.2026 18:26 UTC).

## Letzte 15 Trades

- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06760000, Hyperliquid-Kurs 0,06738900 USDT. Stop 0,07317143 USDT aus 3 × ATR (0,00092857), Menge 143,26438081, Einsatz 9,68 USDT, geplantes Verlustrisiko 0,82 USDT, Einstiegsgebühr 0,01 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 18:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06760000, Hyperliquid-Kurs 0,06738900 USDT. Stop 0,07317143 USDT aus 3 × ATR (0,00092857), Menge 53,13794511, Einsatz 3,59 USDT, geplantes Verlustrisiko 0,30 USDT, Einstiegsgebühr 0,00 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06780000, Hyperliquid-Kurs 0,06768700 USDT. Stop 0,06222857 USDT aus 3 × ATR (0,00092857), Menge 4’460,43444502, Einsatz 302,42 USDT, geplantes Verlustrisiko 25,43 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 16.12.2026 18:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06770000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -0,45 USDT, nach Gebühren -1,05 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 18:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06780000, Hyperliquid-Kurs 0,06768700 USDT. Stop 0,06222857 USDT aus 3 × ATR (0,00092857), Menge 130,61941801, Einsatz 8,86 USDT, geplantes Verlustrisiko 0,74 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 18:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06770000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06550000, Hyperliquid-Kurs 0,06540000 USDT. Stop 0,05997143 USDT aus 3 × ATR (0,00092143), Menge 4’374,06078174, Einsatz 286,50 USDT, geplantes Verlustrisiko 24,73 USDT, Einstiegsgebühr 0,29 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01195000, Hyperliquid-Kurs 0,01195200 USDT. Stop 0,01075857 USDT aus 3 × ATR (0,00019857), Menge 24’210,62636023, Einsatz 289,32 USDT, geplantes Verlustrisiko 29,40 USDT, Einstiegsgebühr 0,29 USDT.
  - Ausstieg 16.12.2026 18:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01193000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren -0,48 USDT, nach Gebühren -1,06 USDT.
- **BCH (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 16:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 176,60000000, Hyperliquid-Kurs 176,32500000 USDT. Stop 188,38571429 USDT aus 3 × ATR (1,96428571), Menge 1,68460629, Einsatz 297,50 USDT, geplantes Verlustrisiko 20,47 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 16.12.2026 18:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 175,30000000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren 2,19 USDT, nach Gebühren 1,60 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06465000 USDT aus 3 × ATR (0,00095000), Menge 12’270,03319562, Einsatz 828,23 USDT, geplantes Verlustrisiko 36,59 USDT, Einstiegsgebühr 0,83 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06790000 USDT, Gebühr 0,83 USDT, Ergebnis vor Gebühren 4,91 USDT, nach Gebühren 3,25 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06465000 USDT aus 3 × ATR (0,00095000), Menge 3’738,94195016, Einsatz 252,38 USDT, geplantes Verlustrisiko 11,15 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06790000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren 1,50 USDT, nach Gebühren 0,99 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31710000, Hyperliquid-Kurs 0,31691500 USDT. Stop 0,32987143 USDT aus 3 × ATR (0,00425714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31650000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11980000, Hyperliquid-Kurs 0,11968000 USDT. Stop 0,12952857 USDT aus 3 × ATR (0,00162143), Menge 4’971,29031414, Einsatz 595,56 USDT, geplantes Verlustrisiko 49,60 USDT, Einstiegsgebühr 0,60 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12020000 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren -1,99 USDT, nach Gebühren -3,18 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06180000 USDT aus 3 × ATR (0,00095000), Menge 8’519,46168344, Einsatz 575,06 USDT, geplantes Verlustrisiko 49,66 USDT, Einstiegsgebühr 0,58 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06790000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren 3,41 USDT, nach Gebühren 2,25 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31710000, Hyperliquid-Kurs 0,31691500 USDT. Stop 0,34264286 USDT aus 3 × ATR (0,00425714), Menge 1’551,54927471, Einsatz 492,00 USDT, geplantes Verlustrisiko 40,65 USDT, Einstiegsgebühr 0,49 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31650000 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren 0,93 USDT, nach Gebühren -0,05 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06180000 USDT aus 3 × ATR (0,00095000), Menge 3’960,17654414, Einsatz 267,31 USDT, geplantes Verlustrisiko 23,09 USDT, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06790000 USDT, Gebühr 0,27 USDT, Ergebnis vor Gebühren 1,58 USDT, nach Gebühren 1,05 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06750000, Hyperliquid-Kurs 0,06745200 USDT. Stop 0,06180000 USDT aus 3 × ATR (0,00095000), Menge 23,21405116, Einsatz 1,57 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06790000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,01 USDT.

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
