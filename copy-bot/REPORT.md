# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 12.12.2026 14:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’297,26 USDT wert (2,97 %, Kursstand 12.12.2026 14:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’999,13 USDT | -0,01 % | -2,98 Pp. | 196 | 264,16 USDT | 0,78× |
| a | normal | 8’915,14 USDT | -10,85 % | -13,82 Pp. | 128 | 264,08 USDT | -3,34× |
| a | aggressiv | 8’397,96 USDT | -16,02 % | -18,99 Pp. | 84 | 308,44 USDT | -4,01× |
| b | vorsichtig | 9’953,37 USDT | -0,47 % | -3,44 Pp. | 7 | 21,31 USDT | -1,04× |
| b | normal | 9’909,08 USDT | -0,91 % | -3,88 Pp. | 7 | 40,05 USDT | -1,05× |
| b | aggressiv | 9’758,01 USDT | -2,42 % | -5,39 Pp. | 6 | 63,39 USDT | -2,57× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’004,15 USDT | 0,04 % | 0,99 Pp. | 148 | 123,93 USDT | 0,81× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’479,96 USDT | -5,20 % | -4,25 Pp. | 120 | 161,62 USDT | -1,99× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’237,01 USDT | -7,63 % | -6,68 Pp. | 96 | 201,57 USDT | -2,11× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’939,61 USDT | -0,60 % | 0,35 Pp. | 1 | 5,16 USDT | -14,32× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’879,12 USDT | -1,21 % | -0,26 Pp. | 1 | 10,31 USDT | -14,32× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’773,75 USDT | -2,26 % | -1,31 Pp. | 1 | 15,47 USDT | -14,32× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,09740000 USDT (12.12.2026 14:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,92000000 USDT (12.12.2026 14:36 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,82400000 USDT (12.12.2026 14:36 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,06976500 USDT (12.12.2026 14:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06520000 USDT (12.12.2026 14:36 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02453000 USDT (12.12.2026 14:36 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,21300000 USDT (12.12.2026 14:36 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03679786 USDT, Menge 20’260,63184357. Letzter Kurs 0,03832000 USDT (12.12.2026 14:36 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19750000 USDT (12.12.2026 14:36 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00853900 USDT (12.12.2026 14:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,01145000 USDT (12.12.2026 14:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,09740000 USDT (12.12.2026 14:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,92000000 USDT (12.12.2026 14:36 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,82400000 USDT (12.12.2026 14:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06520000 USDT (12.12.2026 14:36 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02453000 USDT (12.12.2026 14:36 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,21300000 USDT (12.12.2026 14:36 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03679786 USDT, Menge 30’738,64748235. Letzter Kurs 0,03832000 USDT (12.12.2026 14:36 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00853900 USDT (12.12.2026 14:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,01145000 USDT (12.12.2026 14:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,09740000 USDT (12.12.2026 14:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,92000000 USDT (12.12.2026 14:36 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,82400000 USDT (12.12.2026 14:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06520000 USDT (12.12.2026 14:36 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02453000 USDT (12.12.2026 14:36 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03679786 USDT, Menge 72’114,63467720. Letzter Kurs 0,03832000 USDT (12.12.2026 14:36 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19750000 USDT (12.12.2026 14:36 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 83,04450000 USDT (12.12.2026 14:36 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,44200000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 26,23627208. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 83,04450000 USDT (12.12.2026 14:36 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,44200000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 52,29215536. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 61,95928571 USDT, Menge 92,46835639. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 84,07521429 USDT, Menge 51,24196569. Letzter Kurs 83,04450000 USDT (12.12.2026 14:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,63500000 USDT (12.12.2026 14:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’403,50000000 USDT (12.12.2026 14:36 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 48’081,87000000 USDT (12.12.2026 14:36 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74300000 USDT (12.12.2026 14:36 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00523000 USDT (12.12.2026 14:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,09740000 USDT (12.12.2026 14:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,92000000 USDT (12.12.2026 14:36 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,82400000 USDT (12.12.2026 14:36 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00040170 USDT (12.12.2026 14:36 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,06976500 USDT (12.12.2026 14:36 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08560000 USDT (12.12.2026 14:36 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,94485000 USDT (12.12.2026 14:36 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00569000 USDT (12.12.2026 14:36 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00627000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05462000 USDT (12.12.2026 14:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06520000 USDT (12.12.2026 14:36 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02453000 USDT (12.12.2026 14:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 5’180,26386132. Letzter Kurs 0,09970000 USDT (12.12.2026 14:36 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03451571 USDT, Menge 191,56746314. Letzter Kurs 0,03832000 USDT (12.12.2026 14:36 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00853900 USDT (12.12.2026 14:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,01145000 USDT (12.12.2026 14:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,63500000 USDT (12.12.2026 14:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’403,50000000 USDT (12.12.2026 14:36 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74300000 USDT (12.12.2026 14:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,09740000 USDT (12.12.2026 14:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,92000000 USDT (12.12.2026 14:36 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,82400000 USDT (12.12.2026 14:36 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00040170 USDT (12.12.2026 14:36 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,06976500 USDT (12.12.2026 14:36 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00627000 USDT (12.12.2026 14:36 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02761000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05462000 USDT (12.12.2026 14:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06520000 USDT (12.12.2026 14:36 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02453000 USDT (12.12.2026 14:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 9’990,54417810. Letzter Kurs 0,09970000 USDT (12.12.2026 14:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,01145000 USDT (12.12.2026 14:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,09740000 USDT (12.12.2026 14:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,92000000 USDT (12.12.2026 14:36 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,82400000 USDT (12.12.2026 14:36 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00627000 USDT (12.12.2026 14:36 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02761000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06520000 USDT (12.12.2026 14:36 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,06830000 USDT (12.12.2026 14:36 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02453000 USDT (12.12.2026 14:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 21’240,96671741. Letzter Kurs 0,09970000 USDT (12.12.2026 14:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 48’081,87000000 USDT (12.12.2026 14:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’472,71000000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,04450000 USDT (12.12.2026 14:36 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,44200000 USDT (12.12.2026 14:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 48’081,87000000 USDT (12.12.2026 14:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’472,71000000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,04450000 USDT (12.12.2026 14:36 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,44200000 USDT (12.12.2026 14:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 48’081,87000000 USDT (12.12.2026 14:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’472,71000000 USDT (12.12.2026 14:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 60,37000000 USDT (12.12.2026 14:36 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 12.12.2026 12:01 UTC, Stop 83,65092857 USDT, Menge 32,62239659. Letzter Kurs 83,04450000 USDT (12.12.2026 14:36 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 12.12.2026 12:26 UTC, Stop 77,00928571 USDT, Menge 0,13973603. Letzter Kurs 76,44200000 USDT (12.12.2026 14:36 UTC).

## Letzte 15 Trades

- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01268643 USDT aus 3 × ATR (0,00042214), Menge 38’709,40581924, Einsatz 442,06 USDT, geplantes Verlustrisiko 49,96 USDT, Einstiegsgebühr 0,44 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01268643 USDT aus 3 × ATR (0,00042214), Menge 3’992,82982360, Einsatz 45,60 USDT, geplantes Verlustrisiko 5,15 USDT, Einstiegsgebühr 0,05 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01395286 USDT aus 3 × ATR (0,00042214), Menge 19’548,35461479, Einsatz 223,24 USDT, geplantes Verlustrisiko 50,01 USDT, Einstiegsgebühr 0,22 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01395286 USDT aus 3 × ATR (0,00042214), Menge 37’042,74859219, Einsatz 423,03 USDT, geplantes Verlustrisiko 94,76 USDT, Einstiegsgebühr 0,42 USDT.
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00864000, Hyperliquid-Kurs 0,00861000 USDT. Stop 0,00834214 USDT aus 3 × ATR (0,00009929), Menge 152’240,43475584, Einsatz 1’315,36 USDT, geplantes Verlustrisiko 47,93 USDT, Einstiegsgebühr 1,32 USDT.
  - Ausstieg 12.12.2026 14:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 1,86 USDT, Ergebnis vor Gebühren 541,98 USDT, nach Gebühren 538,80 USDT.
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00864000, Hyperliquid-Kurs 0,00861000 USDT. Stop 0,00804429 USDT aus 3 × ATR (0,00009929), Menge 79’685,64544447, Einsatz 688,48 USDT, geplantes Verlustrisiko 48,80 USDT, Einstiegsgebühr 0,69 USDT.
  - Ausstieg 12.12.2026 14:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 0,97 USDT, Ergebnis vor Gebühren 283,68 USDT, nach Gebühren 282,02 USDT.
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00864000, Hyperliquid-Kurs 0,00861000 USDT. Stop 0,00804429 USDT aus 3 × ATR (0,00009929), Menge 44’830,84310214, Einsatz 387,34 USDT, geplantes Verlustrisiko 27,45 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 12.12.2026 14:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren 159,60 USDT, nach Gebühren 158,66 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 13:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 62,46000000, Hyperliquid-Kurs 62,38450000 USDT. Stop 64,68214286 USDT aus 3 × ATR (0,74071429), Menge 0,15135140, Einsatz 9,45 USDT, geplantes Verlustrisiko 0,36 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 12.12.2026 13:41 UTC. Drei Tage Haltedauer erreicht. Kurs 57,92000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,69 USDT, nach Gebühren 0,67 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 13:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 62,46000000, Hyperliquid-Kurs 62,38450000 USDT. Stop 64,68214286 USDT aus 3 × ATR (0,74071429), Menge 0,33012721, Einsatz 20,62 USDT, geplantes Verlustrisiko 0,78 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 12.12.2026 13:41 UTC. Drei Tage Haltedauer erreicht. Kurs 57,92000000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 1,50 USDT, nach Gebühren 1,46 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 13:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 62,46000000, Hyperliquid-Kurs 62,38450000 USDT. Stop 66,90428571 USDT aus 3 × ATR (0,74071429), Menge 10,86821468, Einsatz 678,83 USDT, geplantes Verlustrisiko 49,71 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 12.12.2026 13:41 UTC. Drei Tage Haltedauer erreicht. Kurs 57,92000000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren 49,34 USDT, nach Gebühren 48,03 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 12.12.2026 12:26 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,47400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 77,00928571 USDT aus 3 × ATR (0,08921429), Menge 0,13973603, Einsatz 10,69 USDT, geplantes Verlustrisiko 0,09 USDT, Einstiegsgebühr 0,01 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 09.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75700000, Hyperliquid-Kurs 0,75729500 USDT. Stop 0,80671429 USDT aus 3 × ATR (0,00828571), Menge 975,07703109, Einsatz 738,13 USDT, geplantes Verlustrisiko 50,00 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 12.12.2026 12:01 UTC. Drei Tage Haltedauer erreicht. Kurs 0,77900000 USDT, Gebühr 0,76 USDT, Ergebnis vor Gebühren -21,45 USDT, nach Gebühren -22,95 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 09.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75700000, Hyperliquid-Kurs 0,75729500 USDT. Stop 0,80671429 USDT aus 3 × ATR (0,00828571), Menge 1’950,15406217, Einsatz 1’476,27 USDT, geplantes Verlustrisiko 100,00 USDT, Einstiegsgebühr 1,48 USDT.
  - Ausstieg 12.12.2026 12:01 UTC. Drei Tage Haltedauer erreicht. Kurs 0,77900000 USDT, Gebühr 1,52 USDT, Ergebnis vor Gebühren -42,90 USDT, nach Gebühren -45,90 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 09.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75700000, Hyperliquid-Kurs 0,75729500 USDT. Stop 0,80671429 USDT aus 3 × ATR (0,00828571), Menge 3’900,30812434, Einsatz 2’952,53 USDT, geplantes Verlustrisiko 200,00 USDT, Einstiegsgebühr 2,95 USDT.
  - Ausstieg 12.12.2026 12:01 UTC. Drei Tage Haltedauer erreicht. Kurs 0,77900000 USDT, Gebühr 3,04 USDT, Ergebnis vor Gebühren -85,81 USDT, nach Gebühren -91,80 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 12.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,99050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 83,65092857 USDT aus 3 × ATR (0,11007143), Menge 32,62239659, Einsatz 2’707,35 USDT, geplantes Verlustrisiko 26,44 USDT, Einstiegsgebühr 2,44 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-12 (UTC).

- `0x769209…c591` · Kontowert 433’323,61 USD · Monatsrendite 5,08 % · Schwankung 0,00 % · 166 Trades in 30 Tagen
- `0x5afbef…0d42` · Kontowert 202’926,04 USD · Monatsrendite 0,76 % · Schwankung 0,03 % · 87 Trades in 30 Tagen
- `0x42eb71…272c` · Kontowert 167’068,41 USD · Monatsrendite 1,29 % · Schwankung 0,06 % · 831 Trades in 30 Tagen
- `0x3bde9a…17ef` · Kontowert 752’054,90 USD · Monatsrendite 2,73 % · Schwankung 0,23 % · 50 Trades in 30 Tagen
- `0xf20033…c917` · Kontowert 376’498,88 USD · Monatsrendite 8,15 % · Schwankung 0,90 % · 1167 Trades in 30 Tagen
- `0xaa8e44…876d` · Kontowert 471’665,21 USD · Monatsrendite 11,58 % · Schwankung 1,45 % · 1113 Trades in 30 Tagen
- `0x8c4933…8e9b` · Kontowert 228’184,99 USD · Monatsrendite 5,04 % · Schwankung 0,68 % · 35 Trades in 30 Tagen
- `0x377325…a3a6` · Kontowert 2’371’850,51 USD · Monatsrendite 1,63 % · Schwankung 0,26 % · 111 Trades in 30 Tagen
- `0x335194…5e89` · Kontowert 150’065,66 USD · Monatsrendite 16,06 % · Schwankung 2,81 % · 48 Trades in 30 Tagen
- `0xd647f7…86cc` · Kontowert 105’169,29 USD · Monatsrendite 10,04 % · Schwankung 1,83 % · 36 Trades in 30 Tagen
