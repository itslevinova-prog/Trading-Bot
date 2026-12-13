# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 13.12.2026 05:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’375,29 USDT wert (3,75 %, Kursstand 13.12.2026 05:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’096,94 USDT | 0,97 % | -2,78 Pp. | 197 | 265,58 USDT | 0,68× |
| a | normal | 8’906,49 USDT | -10,94 % | -14,69 Pp. | 129 | 265,24 USDT | -3,45× |
| a | aggressiv | 8’275,72 USDT | -17,24 % | -21,00 Pp. | 85 | 311,17 USDT | -4,22× |
| b | vorsichtig | 9’963,81 USDT | -0,36 % | -4,11 Pp. | 7 | 23,93 USDT | -1,04× |
| b | normal | 9’895,99 USDT | -1,04 % | -4,79 Pp. | 7 | 42,56 USDT | -1,05× |
| b | aggressiv | 9’672,89 USDT | -3,27 % | -7,02 Pp. | 6 | 63,39 USDT | -2,57× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’939,47 USDT | -0,61 % | -0,41 Pp. | 152 | 126,36 USDT | 0,45× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’493,00 USDT | -5,07 % | -4,87 Pp. | 122 | 161,75 USDT | -1,97× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’165,33 USDT | -8,35 % | -8,15 Pp. | 97 | 201,57 USDT | -2,11× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’936,78 USDT | -0,63 % | -0,43 Pp. | 1 | 6,53 USDT | -14,32× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’865,24 USDT | -1,35 % | -1,15 Pp. | 1 | 12,51 USDT | -14,32× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’705,71 USDT | -2,94 % | -2,74 Pp. | 1 | 15,48 USDT | -14,32× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,09240000 USDT (13.12.2026 05:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,93500000 USDT (13.12.2026 05:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,83000000 USDT (13.12.2026 05:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,07051600 USDT (13.12.2026 05:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06610000 USDT (13.12.2026 05:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02558000 USDT (13.12.2026 05:26 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,22800000 USDT (13.12.2026 05:26 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,20130000 USDT (13.12.2026 05:26 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00866500 USDT (13.12.2026 05:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,01029000 USDT (13.12.2026 05:26 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00845900 USDT (13.12.2026 05:26 UTC).
- **KAS (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 13.12.2026 00:11 UTC, Stop 0,02135629 USDT, Menge 92,50035202. Letzter Kurs 0,02271900 USDT (13.12.2026 05:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,09240000 USDT (13.12.2026 05:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,93500000 USDT (13.12.2026 05:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,83000000 USDT (13.12.2026 05:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06610000 USDT (13.12.2026 05:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02558000 USDT (13.12.2026 05:26 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,22800000 USDT (13.12.2026 05:26 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00866500 USDT (13.12.2026 05:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,01029000 USDT (13.12.2026 05:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,09240000 USDT (13.12.2026 05:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,93500000 USDT (13.12.2026 05:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,83000000 USDT (13.12.2026 05:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06610000 USDT (13.12.2026 05:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02558000 USDT (13.12.2026 05:26 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,20130000 USDT (13.12.2026 05:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 83,06350000 USDT (13.12.2026 05:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,59700000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 26,23627208. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’889,94071429 USDT, Menge 0,05488532. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 83,06350000 USDT (13.12.2026 05:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,59700000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 52,29215536. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’889,94071429 USDT, Menge 0,05254356. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 61,95928571 USDT, Menge 92,46835639. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 84,07521429 USDT, Menge 51,24196569. Letzter Kurs 83,06350000 USDT (13.12.2026 05:26 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’453,50000000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74400000 USDT (13.12.2026 05:26 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00507000 USDT (13.12.2026 05:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,09240000 USDT (13.12.2026 05:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,93500000 USDT (13.12.2026 05:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,83000000 USDT (13.12.2026 05:26 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00041170 USDT (13.12.2026 05:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,07051600 USDT (13.12.2026 05:26 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08550000 USDT (13.12.2026 05:26 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 2,10075000 USDT (13.12.2026 05:26 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00577000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05942000 USDT (13.12.2026 05:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06610000 USDT (13.12.2026 05:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02558000 USDT (13.12.2026 05:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 5’180,26386132. Letzter Kurs 0,09970000 USDT (13.12.2026 05:26 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00866500 USDT (13.12.2026 05:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,01029000 USDT (13.12.2026 05:26 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00845900 USDT (13.12.2026 05:26 UTC).
- **KAS (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 13.12.2026 00:11 UTC, Stop 0,02055657 USDT, Menge 14’684,94840619. Letzter Kurs 0,02271900 USDT (13.12.2026 05:26 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’453,50000000 USDT (13.12.2026 05:26 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74400000 USDT (13.12.2026 05:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,09240000 USDT (13.12.2026 05:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,93500000 USDT (13.12.2026 05:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,83000000 USDT (13.12.2026 05:26 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00041170 USDT (13.12.2026 05:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,07051600 USDT (13.12.2026 05:26 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02783000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05942000 USDT (13.12.2026 05:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06610000 USDT (13.12.2026 05:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02558000 USDT (13.12.2026 05:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 9’990,54417810. Letzter Kurs 0,09970000 USDT (13.12.2026 05:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,01029000 USDT (13.12.2026 05:26 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00845900 USDT (13.12.2026 05:26 UTC).
- **KAS (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 13.12.2026 00:11 UTC, Stop 0,02055657 USDT, Menge 3’259,08575458. Letzter Kurs 0,02271900 USDT (13.12.2026 05:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,09240000 USDT (13.12.2026 05:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,93500000 USDT (13.12.2026 05:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,83000000 USDT (13.12.2026 05:26 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02783000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06610000 USDT (13.12.2026 05:26 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,06940000 USDT (13.12.2026 05:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02558000 USDT (13.12.2026 05:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 21’240,96671741. Letzter Kurs 0,09970000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’486,30000000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,06350000 USDT (13.12.2026 05:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,59700000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,02891758. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’486,30000000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,06350000 USDT (13.12.2026 05:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,59700000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,04609863. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’486,30000000 USDT (13.12.2026 05:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 61,28000000 USDT (13.12.2026 05:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 12.12.2026 12:01 UTC, Stop 83,65092857 USDT, Menge 32,62239659. Letzter Kurs 83,06350000 USDT (13.12.2026 05:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 12.12.2026 12:26 UTC, Stop 77,00928571 USDT, Menge 0,13973603. Letzter Kurs 76,59700000 USDT (13.12.2026 05:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,00012608. Letzter Kurs 48’446,22000000 USDT (13.12.2026 05:26 UTC).

## Letzte 15 Trades

- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03679786 USDT aus 3 × ATR (0,00076071), Menge 20’260,63184357, Einsatz 791,79 USDT, geplantes Verlustrisiko 47,77 USDT, Einstiegsgebühr 0,79 USDT.
  - Ausstieg 13.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03786000 USDT, Gebühr 0,77 USDT, Ergebnis vor Gebühren -24,72 USDT, nach Gebühren -26,28 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03679786 USDT aus 3 × ATR (0,00076071), Menge 30’738,64748235, Einsatz 1’201,27 USDT, geplantes Verlustrisiko 72,48 USDT, Einstiegsgebühr 1,20 USDT.
  - Ausstieg 13.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03786000 USDT, Gebühr 1,16 USDT, Ergebnis vor Gebühren -37,50 USDT, nach Gebühren -39,87 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03679786 USDT aus 3 × ATR (0,00076071), Menge 72’114,63467720, Einsatz 2’818,24 USDT, geplantes Verlustrisiko 170,05 USDT, Einstiegsgebühr 2,82 USDT.
  - Ausstieg 13.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03786000 USDT, Gebühr 2,73 USDT, Ergebnis vor Gebühren -87,98 USDT, nach Gebühren -93,53 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03451571 USDT aus 3 × ATR (0,00076071), Menge 191,56746314, Einsatz 7,49 USDT, geplantes Verlustrisiko 0,89 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 13.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03786000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,23 USDT, nach Gebühren -0,25 USDT.
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 16:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 452,48000000, Hyperliquid-Kurs 452,42000000 USDT. Stop 464,20142857 USDT aus 3 × ATR (1,95357143), Menge 1,64684880, Einsatz 745,17 USDT, geplantes Verlustrisiko 20,81 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 13.12.2026 01:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 451,60000000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren 1,45 USDT, nach Gebühren -0,04 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · b/vorsichtig**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 3 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’889,94071429 USDT aus 3 × ATR (271,31642857), Menge 0,05488532, Einsatz 2’618,24 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 2,62 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · b/normal**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 3 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’889,94071429 USDT aus 3 × ATR (271,31642857), Menge 0,05254356, Einsatz 2’506,53 USDT, geplantes Verlustrisiko 47,74 USDT, Einstiegsgebühr 2,51 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’075,99142857 USDT aus 3 × ATR (271,31642857), Menge 0,02891758, Einsatz 1’379,48 USDT, geplantes Verlustrisiko 49,79 USDT, Einstiegsgebühr 1,38 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’075,99142857 USDT aus 3 × ATR (271,31642857), Menge 0,04609863, Einsatz 2’199,08 USDT, geplantes Verlustrisiko 79,37 USDT, Einstiegsgebühr 2,20 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’075,99142857 USDT aus 3 × ATR (271,31642857), Menge 0,00012608, Einsatz 6,01 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,01 USDT.
- **KAS (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 13.12.2026 00:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,02215600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,02135629 USDT aus 3 × ATR (0,00026657), Menge 92,50035202, Einsatz 2,05 USDT, geplantes Verlustrisiko 0,08 USDT, Einstiegsgebühr 0,00 USDT.
- **KAS (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 13.12.2026 00:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,02215600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,02055657 USDT aus 3 × ATR (0,00026657), Menge 14’684,94840619, Einsatz 325,36 USDT, geplantes Verlustrisiko 23,77 USDT, Einstiegsgebühr 0,15 USDT.
- **KAS (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 13.12.2026 00:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,02215600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,02055657 USDT aus 3 × ATR (0,00026657), Menge 3’259,08575458, Einsatz 72,21 USDT, geplantes Verlustrisiko 5,28 USDT, Einstiegsgebühr 0,03 USDT.
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 09:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00622700, Hyperliquid-Kurs 0,00623000 USDT. Stop 0,00703357 USDT aus 3 × ATR (0,00013443), Menge 55’289,78696468, Einsatz 344,29 USDT, geplantes Verlustrisiko 45,33 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 12.12.2026 19:21 UTC. Stop erreicht. Kurs 0,00708600 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren -47,49 USDT, nach Gebühren -48,23 USDT.
- **MON (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 09:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00622700, Hyperliquid-Kurs 0,00623000 USDT. Stop 0,00703357 USDT aus 3 × ATR (0,00013443), Menge 986,04179432, Einsatz 6,14 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 12.12.2026 19:21 UTC. Stop erreicht. Kurs 0,00708600 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,85 USDT, nach Gebühren -0,86 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-13 (UTC).

- `0x370c3a…7999` · Kontowert 256’332,11 USD · Monatsrendite 1,56 % · Schwankung 0,01 % · 1759 Trades in 30 Tagen
- `0xbe94f0…4a50` · Kontowert 202’999,25 USD · Monatsrendite 1,45 % · Schwankung 0,05 % · 39 Trades in 30 Tagen
- `0xb7267e…c0d4` · Kontowert 205’655,45 USD · Monatsrendite 0,32 % · Schwankung 0,01 % · 140 Trades in 30 Tagen
- `0x3bd40c…8110` · Kontowert 191’562,62 USD · Monatsrendite 27,54 % · Schwankung 2,67 % · 40 Trades in 30 Tagen
- `0xc07e21…b883` · Kontowert 141’949,57 USD · Monatsrendite 1,10 % · Schwankung 0,16 % · 55 Trades in 30 Tagen
- `0x282b57…992c` · Kontowert 191’140,56 USD · Monatsrendite 11,58 % · Schwankung 2,01 % · 48 Trades in 30 Tagen
- `0xfd7777…45fc` · Kontowert 604’558,85 USD · Monatsrendite 41,41 % · Schwankung 7,56 % · 46 Trades in 30 Tagen
- `0x720b7a…bb77` · Kontowert 478’310,81 USD · Monatsrendite 0,99 % · Schwankung 0,18 % · 59 Trades in 30 Tagen
- `0xa188c7…ba8a` · Kontowert 130’052,82 USD · Monatsrendite 0,54 % · Schwankung 0,10 % · 120 Trades in 30 Tagen
- `0xe95953…662d` · Kontowert 115’329,70 USD · Monatsrendite 33,16 % · Schwankung 8,67 % · 1110 Trades in 30 Tagen
