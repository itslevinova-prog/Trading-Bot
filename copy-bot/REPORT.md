# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 16:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’173,87 USDT wert (-8,26 %, Kursstand 16.12.2026 16:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’399,42 USDT | 3,99 % | 12,26 Pp. | 353 | 369,28 USDT | 0,85× |
| a | normal | 8’963,12 USDT | -10,37 % | -2,11 Pp. | 264 | 366,74 USDT | -3,01× |
| a | aggressiv | 8’756,27 USDT | -12,44 % | -4,18 Pp. | 110 | 336,23 USDT | -4,47× |
| b | vorsichtig | 9’857,34 USDT | -1,43 % | 6,83 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’794,22 USDT | -2,06 % | 6,20 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’583,59 USDT | -4,16 % | 4,10 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’961,00 USDT | -0,39 % | 11,37 Pp. | 483 | 346,73 USDT | 0,23× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’735,76 USDT | -2,64 % | 9,11 Pp. | 279 | 231,06 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’559,33 USDT | -4,41 % | 7,35 Pp. | 131 | 227,30 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’158,83 USDT | 1,59 % | 13,34 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’336,41 USDT | 3,36 % | 15,12 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’815,91 USDT | 8,16 % | 19,92 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’316,86000000 USDT (16.12.2026 16:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72090000 USDT (16.12.2026 16:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52300000 USDT (16.12.2026 16:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00228000 USDT (16.12.2026 16:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03964000 USDT (16.12.2026 16:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11780000 USDT (16.12.2026 16:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09750000 USDT (16.12.2026 16:06 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 11,22945468. Letzter Kurs 84,09000000 USDT (16.12.2026 16:06 UTC).
- **BCH (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 171,84285714 USDT, Menge 0,00000000. Letzter Kurs 177,20000000 USDT (16.12.2026 16:06 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 1’438,64054661. Letzter Kurs 0,31730000 USDT (16.12.2026 16:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01143714 USDT, Menge 31’718,75708132. Letzter Kurs 0,01202000 USDT (16.12.2026 16:06 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:06 UTC, Stop 0,00177357 USDT, Menge 0,00000000. Letzter Kurs 0,00183700 USDT (16.12.2026 16:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’316,86000000 USDT (16.12.2026 16:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72090000 USDT (16.12.2026 16:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52300000 USDT (16.12.2026 16:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00228000 USDT (16.12.2026 16:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03964000 USDT (16.12.2026 16:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11780000 USDT (16.12.2026 16:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09750000 USDT (16.12.2026 16:06 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 19,36401343. Letzter Kurs 84,09000000 USDT (16.12.2026 16:06 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,30501429 USDT, Menge 41,99877886. Letzter Kurs 0,31730000 USDT (16.12.2026 16:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 16:01 UTC, Stop 0,07113571 USDT, Menge 0,00000000. Letzter Kurs 0,06790000 USDT (16.12.2026 16:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01143714 USDT, Menge 20’181,00672455. Letzter Kurs 0,01202000 USDT (16.12.2026 16:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’316,86000000 USDT (16.12.2026 16:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72090000 USDT (16.12.2026 16:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03964000 USDT (16.12.2026 16:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11780000 USDT (16.12.2026 16:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09750000 USDT (16.12.2026 16:06 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 15:26 UTC, Stop 87,07428571 USDT, Menge 0,60050710. Letzter Kurs 84,09000000 USDT (16.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’836,33000000 USDT (16.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’836,33000000 USDT (16.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’836,33000000 USDT (16.12.2026 16:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’316,86000000 USDT (16.12.2026 16:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72090000 USDT (16.12.2026 16:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09830000 USDT (16.12.2026 16:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52300000 USDT (16.12.2026 16:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,40000000 USDT (16.12.2026 16:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00228000 USDT (16.12.2026 16:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03964000 USDT (16.12.2026 16:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11780000 USDT (16.12.2026 16:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09750000 USDT (16.12.2026 16:06 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06050000 USDT (16.12.2026 16:06 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01087000 USDT (16.12.2026 16:06 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04373300 USDT (16.12.2026 16:06 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 7,97805559. Letzter Kurs 84,09000000 USDT (16.12.2026 16:06 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31110000 USDT (16.12.2026 16:06 UTC).
- **BCH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:36 UTC, Stop 166,18571429 USDT, Menge 2,71764980. Letzter Kurs 177,20000000 USDT (16.12.2026 16:06 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00282000 USDT (16.12.2026 16:06 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 1’685,00111994. Letzter Kurs 0,31730000 USDT (16.12.2026 16:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:01 UTC, Stop 0,07407143 USDT, Menge 8’284,62916203. Letzter Kurs 0,06790000 USDT (16.12.2026 16:06 UTC).
- **BSV (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:01 UTC, Stop 14,24628571 USDT, Menge 6,80150601. Letzter Kurs 13,44650000 USDT (16.12.2026 16:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01085429 USDT, Menge 41’907,27060239. Letzter Kurs 0,01202000 USDT (16.12.2026 16:06 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:06 UTC, Stop 0,00171014 USDT, Menge 322’203,98610882. Letzter Kurs 0,00183700 USDT (16.12.2026 16:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’316,86000000 USDT (16.12.2026 16:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72090000 USDT (16.12.2026 16:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09830000 USDT (16.12.2026 16:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52300000 USDT (16.12.2026 16:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,40000000 USDT (16.12.2026 16:06 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00228000 USDT (16.12.2026 16:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03964000 USDT (16.12.2026 16:06 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11780000 USDT (16.12.2026 16:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09750000 USDT (16.12.2026 16:06 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04373300 USDT (16.12.2026 16:06 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 15:26 UTC, Stop 90,10857143 USDT, Menge 10,64617497. Letzter Kurs 84,09000000 USDT (16.12.2026 16:06 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 129,88800399. Letzter Kurs 0,31730000 USDT (16.12.2026 16:06 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 16:01 UTC, Stop 0,07407143 USDT, Menge 60,70976510. Letzter Kurs 0,06790000 USDT (16.12.2026 16:06 UTC).
- **BSV (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 16.12.2026 16:01 UTC, Stop 14,24628571 USDT, Menge 0,00000000. Letzter Kurs 13,44650000 USDT (16.12.2026 16:06 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:06 UTC, Stop 0,01085429 USDT, Menge 20’841,60682935. Letzter Kurs 0,01202000 USDT (16.12.2026 16:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’316,86000000 USDT (16.12.2026 16:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72090000 USDT (16.12.2026 16:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09830000 USDT (16.12.2026 16:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52300000 USDT (16.12.2026 16:06 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:51 UTC, Stop 0,29262857 USDT, Menge 4,99046471. Letzter Kurs 0,31730000 USDT (16.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’836,33000000 USDT (16.12.2026 16:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,40000000 USDT (16.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’836,33000000 USDT (16.12.2026 16:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,40000000 USDT (16.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’836,33000000 USDT (16.12.2026 16:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,40000000 USDT (16.12.2026 16:06 UTC).

## Letzte 15 Trades

- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06600000, Hyperliquid-Kurs 0,06600000 USDT. Stop 0,06803571 USDT aus 3 × ATR (0,00067857), Menge 5’770,45718474, Einsatz 380,85 USDT, geplantes Verlustrisiko 12,52 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 16.12.2026 16:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06570000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren 1,73 USDT, nach Gebühren 0,97 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06600000, Hyperliquid-Kurs 0,06600000 USDT. Stop 0,06803571 USDT aus 3 × ATR (0,00067857), Menge 3’680,66813119, Einsatz 242,92 USDT, geplantes Verlustrisiko 7,99 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 16:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06570000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren 1,10 USDT, nach Gebühren 0,62 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09380000, Hyperliquid-Kurs 0,09367800 USDT. Stop 0,08270000 USDT aus 3 × ATR (0,00185000), Menge 4’423,50909952, Einsatz 414,93 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 0,41 USDT.
  - Ausstieg 16.12.2026 16:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09160000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren -9,73 USDT, nach Gebühren -10,55 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06600000, Hyperliquid-Kurs 0,06600000 USDT. Stop 0,07007143 USDT aus 3 × ATR (0,00067857), Menge 10’456,94709984, Einsatz 690,16 USDT, geplantes Verlustrisiko 44,00 USDT, Einstiegsgebühr 0,69 USDT.
  - Ausstieg 16.12.2026 16:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06570000 USDT, Gebühr 0,69 USDT, Ergebnis vor Gebühren 3,14 USDT, nach Gebühren 1,76 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06600000, Hyperliquid-Kurs 0,06600000 USDT. Stop 0,07007143 USDT aus 3 × ATR (0,00067857), Menge 3’783,66165598, Einsatz 249,72 USDT, geplantes Verlustrisiko 15,92 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 16:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06570000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren 1,14 USDT, nach Gebühren 0,64 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01202000, Hyperliquid-Kurs 0,01200200 USDT. Stop 0,01143714 USDT aus 3 × ATR (0,00019429), Menge 31’718,75708132, Einsatz 381,26 USDT, geplantes Verlustrisiko 19,23 USDT, Einstiegsgebühr 0,38 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00183700, Hyperliquid-Kurs 0,00183700 USDT. Stop 0,00177357 USDT aus 3 × ATR (0,00002114), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01202000, Hyperliquid-Kurs 0,01200200 USDT. Stop 0,01143714 USDT aus 3 × ATR (0,00019429), Menge 20’181,00672455, Einsatz 242,58 USDT, geplantes Verlustrisiko 12,24 USDT, Einstiegsgebühr 0,24 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01202000, Hyperliquid-Kurs 0,01200200 USDT. Stop 0,01085429 USDT aus 3 × ATR (0,00019429), Menge 41’907,27060239, Einsatz 503,73 USDT, geplantes Verlustrisiko 49,81 USDT, Einstiegsgebühr 0,50 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00183700, Hyperliquid-Kurs 0,00183700 USDT. Stop 0,00171014 USDT aus 3 × ATR (0,00002114), Menge 322’203,98610882, Einsatz 591,89 USDT, geplantes Verlustrisiko 42,02 USDT, Einstiegsgebühr 0,59 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 16:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01202000, Hyperliquid-Kurs 0,01200200 USDT. Stop 0,01085429 USDT aus 3 × ATR (0,00019429), Menge 20’841,60682935, Einsatz 250,52 USDT, geplantes Verlustrisiko 24,77 USDT, Einstiegsgebühr 0,25 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00432000, Hyperliquid-Kurs 0,00430600 USDT. Stop 0,00466071 USDT aus 3 × ATR (0,00011357), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00431000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **CFX (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03298000, Hyperliquid-Kurs 0,03283500 USDT. Stop 0,02858286 USDT aus 3 × ATR (0,00146571), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 16:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03298000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06280000, Hyperliquid-Kurs 0,06270000 USDT. Stop 0,05701429 USDT aus 3 × ATR (0,00096429), Menge 5’529,22044210, Einsatz 347,24 USDT, geplantes Verlustrisiko 32,65 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 16:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06220000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -3,32 USDT, nach Gebühren -4,01 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00432000, Hyperliquid-Kurs 0,00430600 USDT. Stop 0,00500143 USDT aus 3 × ATR (0,00011357), Menge 71’983,25243941, Einsatz 310,97 USDT, geplantes Verlustrisiko 49,72 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 16.12.2026 16:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00431000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren 0,72 USDT, nach Gebühren 0,10 USDT.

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
