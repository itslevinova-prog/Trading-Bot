# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 14.12.2026 00:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’273,28 USDT wert (2,73 %, Kursstand 14.12.2026 00:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’112,65 USDT | 1,13 % | -1,61 Pp. | 199 | 266,07 USDT | 0,80× |
| a | normal | 8’927,08 USDT | -10,73 % | -13,46 Pp. | 129 | 265,24 USDT | -3,45× |
| a | aggressiv | 8’322,05 USDT | -16,78 % | -19,51 Pp. | 85 | 311,17 USDT | -4,22× |
| b | vorsichtig | 9’904,82 USDT | -0,95 % | -3,68 Pp. | 8 | 28,69 USDT | -3,33× |
| b | normal | 9’811,28 USDT | -1,89 % | -4,62 Pp. | 8 | 48,50 USDT | -3,33× |
| b | aggressiv | 9’474,76 USDT | -5,25 % | -7,99 Pp. | 8 | 84,37 USDT | -5,58× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’937,64 USDT | -0,62 % | 0,56 Pp. | 159 | 129,11 USDT | -0,38× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’465,05 USDT | -5,35 % | -4,17 Pp. | 127 | 165,03 USDT | -2,92× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’129,44 USDT | -8,71 % | -7,52 Pp. | 99 | 203,50 USDT | -2,65× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’927,82 USDT | -0,72 % | 0,46 Pp. | 4 | 10,28 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’852,99 USDT | -1,47 % | -0,29 Pp. | 4 | 19,98 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’746,16 USDT | -2,54 % | -1,36 Pp. | 4 | 28,95 USDT | -10,80× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,09310000 USDT (14.12.2026 00:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,90800000 USDT (14.12.2026 00:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,78800000 USDT (14.12.2026 00:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06620000 USDT (14.12.2026 00:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02641000 USDT (14.12.2026 00:26 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,22100000 USDT (14.12.2026 00:26 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19920000 USDT (14.12.2026 00:26 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00843200 USDT (14.12.2026 00:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00896000 USDT (14.12.2026 00:26 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00857600 USDT (14.12.2026 00:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,09310000 USDT (14.12.2026 00:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,90800000 USDT (14.12.2026 00:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,78800000 USDT (14.12.2026 00:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06620000 USDT (14.12.2026 00:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02641000 USDT (14.12.2026 00:26 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,22100000 USDT (14.12.2026 00:26 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00843200 USDT (14.12.2026 00:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00896000 USDT (14.12.2026 00:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,09310000 USDT (14.12.2026 00:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,90800000 USDT (14.12.2026 00:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,78800000 USDT (14.12.2026 00:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06620000 USDT (14.12.2026 00:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02641000 USDT (14.12.2026 00:26 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19920000 USDT (14.12.2026 00:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 83,47850000 USDT (14.12.2026 00:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,80500000 USDT (14.12.2026 00:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’889,94071429 USDT, Menge 0,05488532. Letzter Kurs 47’969,92000000 USDT (14.12.2026 00:26 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 142,13785714 USDT, Menge 24,83587951. Letzter Kurs 140,21500000 USDT (14.12.2026 00:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 83,47850000 USDT (14.12.2026 00:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,80500000 USDT (14.12.2026 00:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’889,94071429 USDT, Menge 0,05254356. Letzter Kurs 47’969,92000000 USDT (14.12.2026 00:26 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 142,13785714 USDT, Menge 21,34781336. Letzter Kurs 140,21500000 USDT (14.12.2026 00:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 84,07521429 USDT, Menge 51,24196569. Letzter Kurs 83,47850000 USDT (14.12.2026 00:26 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 142,13785714 USDT, Menge 36,98705217. Letzter Kurs 140,21500000 USDT (14.12.2026 00:26 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74100000 USDT (14.12.2026 00:26 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00486000 USDT (14.12.2026 00:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,09310000 USDT (14.12.2026 00:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,90800000 USDT (14.12.2026 00:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,78800000 USDT (14.12.2026 00:26 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08620000 USDT (14.12.2026 00:26 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00574000 USDT (14.12.2026 00:26 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05816000 USDT (14.12.2026 00:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06620000 USDT (14.12.2026 00:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02641000 USDT (14.12.2026 00:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 5’180,26386132. Letzter Kurs 0,10230000 USDT (14.12.2026 00:26 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00843200 USDT (14.12.2026 00:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00896000 USDT (14.12.2026 00:26 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00857600 USDT (14.12.2026 00:26 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74100000 USDT (14.12.2026 00:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,09310000 USDT (14.12.2026 00:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,90800000 USDT (14.12.2026 00:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,78800000 USDT (14.12.2026 00:26 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02753000 USDT (14.12.2026 00:26 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05816000 USDT (14.12.2026 00:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06620000 USDT (14.12.2026 00:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02641000 USDT (14.12.2026 00:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 9’990,54417810. Letzter Kurs 0,10230000 USDT (14.12.2026 00:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00896000 USDT (14.12.2026 00:26 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00857600 USDT (14.12.2026 00:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,09310000 USDT (14.12.2026 00:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,90800000 USDT (14.12.2026 00:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,78800000 USDT (14.12.2026 00:26 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02753000 USDT (14.12.2026 00:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06620000 USDT (14.12.2026 00:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02641000 USDT (14.12.2026 00:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 21’240,96671741. Letzter Kurs 0,10230000 USDT (14.12.2026 00:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,47850000 USDT (14.12.2026 00:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,80500000 USDT (14.12.2026 00:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,02891758. Letzter Kurs 47’969,92000000 USDT (14.12.2026 00:26 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 140,21500000 USDT (14.12.2026 00:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,47850000 USDT (14.12.2026 00:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,80500000 USDT (14.12.2026 00:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,04609863. Letzter Kurs 47’969,92000000 USDT (14.12.2026 00:26 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 140,21500000 USDT (14.12.2026 00:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 12.12.2026 12:01 UTC, Stop 83,65092857 USDT, Menge 32,62239659. Letzter Kurs 83,47850000 USDT (14.12.2026 00:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 12.12.2026 12:26 UTC, Stop 77,00928571 USDT, Menge 0,13973603. Letzter Kurs 76,80500000 USDT (14.12.2026 00:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,00012608. Letzter Kurs 47’969,92000000 USDT (14.12.2026 00:26 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 140,21500000 USDT (14.12.2026 00:26 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 50’009,04285714 USDT aus 3 × ATR (509,10714286), Menge 0,01589315, Einsatz 746,25 USDT, geplantes Verlustrisiko 50,09 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 47’801,25000000 USDT, Gebühr 0,76 USDT, Ergebnis vor Gebühren -13,46 USDT, nach Gebühren -14,97 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’547,84000000 USDT aus 3 × ATR (16,08500000), Menge 0,50332256, Einsatz 730,49 USDT, geplantes Verlustrisiko 50,09 USDT, Einstiegsgebühr 0,73 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 1’475,31000000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren -12,07 USDT, nach Gebühren -13,54 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 65,28428571 USDT aus 3 × ATR (0,89071429), Menge 9,15649810, Einsatz 548,84 USDT, geplantes Verlustrisiko 50,08 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 61,56000000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren -14,83 USDT, nach Gebühren -15,95 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 50’009,04285714 USDT aus 3 × ATR (509,10714286), Menge 0,03184274, Einsatz 1’495,16 USDT, geplantes Verlustrisiko 100,36 USDT, Einstiegsgebühr 1,50 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 47’801,25000000 USDT, Gebühr 1,52 USDT, Ergebnis vor Gebühren -26,97 USDT, nach Gebühren -29,98 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’547,84000000 USDT aus 3 × ATR (16,08500000), Menge 1,00835747, Einsatz 1’463,46 USDT, geplantes Verlustrisiko 100,34 USDT, Einstiegsgebühr 1,46 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 1’475,31000000 USDT, Gebühr 1,49 USDT, Ergebnis vor Gebühren -24,18 USDT, nach Gebühren -27,13 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 65,28428571 USDT aus 3 × ATR (0,89071429), Menge 18,34280958, Einsatz 1’099,47 USDT, geplantes Verlustrisiko 100,33 USDT, Einstiegsgebühr 1,10 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 61,56000000 USDT, Gebühr 1,13 USDT, Ergebnis vor Gebühren -29,72 USDT, nach Gebühren -31,94 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 50’009,04285714 USDT aus 3 × ATR (509,10714286), Menge 0,06391124, Einsatz 3’000,91 USDT, geplantes Verlustrisiko 201,42 USDT, Einstiegsgebühr 3,00 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 47’801,25000000 USDT, Gebühr 3,06 USDT, Ergebnis vor Gebühren -54,12 USDT, nach Gebühren -60,18 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’547,84000000 USDT aus 3 × ATR (16,08500000), Menge 2,02356273, Einsatz 2’936,86 USDT, geplantes Verlustrisiko 201,36 USDT, Einstiegsgebühr 2,94 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 1’475,31000000 USDT, Gebühr 2,99 USDT, Ergebnis vor Gebühren -48,53 USDT, nach Gebühren -54,45 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 65,28428571 USDT aus 3 × ATR (0,89071429), Menge 18,34677197, Einsatz 1’099,71 USDT, geplantes Verlustrisiko 100,35 USDT, Einstiegsgebühr 1,10 USDT.
  - Ausstieg 14.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 61,56000000 USDT, Gebühr 1,13 USDT, Ergebnis vor Gebühren -29,72 USDT, nach Gebühren -31,95 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 142,13785714 USDT aus 3 × ATR (0,57928571), Menge 24,83587951, Einsatz 3’486,96 USDT, geplantes Verlustrisiko 49,48 USDT, Einstiegsgebühr 3,14 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 142,13785714 USDT aus 3 × ATR (0,57928571), Menge 21,34781336, Einsatz 2’997,23 USDT, geplantes Verlustrisiko 42,53 USDT, Einstiegsgebühr 2,70 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 142,13785714 USDT aus 3 × ATR (0,57928571), Menge 36,98705217, Einsatz 5’192,98 USDT, geplantes Verlustrisiko 73,68 USDT, Einstiegsgebühr 4,67 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 13,29576057, Einsatz 1’866,72 USDT, geplantes Verlustrisiko 49,61 USDT, Einstiegsgebühr 1,68 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 26,38281531, Einsatz 3’704,15 USDT, geplantes Verlustrisiko 98,45 USDT, Einstiegsgebühr 3,33 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 49,84755459, Einsatz 6’998,60 USDT, geplantes Verlustrisiko 186,01 USDT, Einstiegsgebühr 6,30 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-14 (UTC).

- `0xbdc24f…20e9` · Kontowert 195’481,90 USD · Monatsrendite 3,19 % · Schwankung 0,01 % · 50 Trades in 30 Tagen
- `0x34808c…1b18` · Kontowert 190’222,32 USD · Monatsrendite 1,42 % · Schwankung 0,00 % · 32 Trades in 30 Tagen
- `0x6a9c6c…4ebb` · Kontowert 707’836,09 USD · Monatsrendite 1,12 % · Schwankung 0,00 % · 953 Trades in 30 Tagen
- `0xb2b8a3…e298` · Kontowert 150’377,72 USD · Monatsrendite 0,89 % · Schwankung 0,00 % · 673 Trades in 30 Tagen
- `0x6cb748…ea08` · Kontowert 111’198,99 USD · Monatsrendite 0,18 % · Schwankung 0,01 % · 424 Trades in 30 Tagen
- `0xe9e282…80a5` · Kontowert 231’802,38 USD · Monatsrendite 29,08 % · Schwankung 2,55 % · 719 Trades in 30 Tagen
- `0x6a336e…af3a` · Kontowert 211’954,98 USD · Monatsrendite 0,20 % · Schwankung 0,02 % · 34 Trades in 30 Tagen
- `0xbe94f0…4a50` · Kontowert 209’552,18 USD · Monatsrendite 4,72 % · Schwankung 0,75 % · 42 Trades in 30 Tagen
- `0x5afbef…0d42` · Kontowert 205’126,77 USD · Monatsrendite 1,63 % · Schwankung 0,28 % · 179 Trades in 30 Tagen
- `0x8c4933…8e9b` · Kontowert 228’181,56 USD · Monatsrendite 5,04 % · Schwankung 0,88 % · 36 Trades in 30 Tagen
