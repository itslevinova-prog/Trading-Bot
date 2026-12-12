# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 12.12.2026 01:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’145,84 USDT wert (1,46 %, Kursstand 12.12.2026 01:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’487,88 USDT | -5,12 % | -6,58 Pp. | 191 | 257,87 USDT | -1,59× |
| a | normal | 8’949,78 USDT | -10,50 % | -11,96 Pp. | 123 | 260,61 USDT | -3,50× |
| a | aggressiv | 8’683,50 USDT | -13,16 % | -14,62 Pp. | 82 | 301,66 USDT | -3,59× |
| b | vorsichtig | 9’976,04 USDT | -0,24 % | -1,70 Pp. | 5 | 16,85 USDT | 0,87× |
| b | normal | 9’954,17 USDT | -0,46 % | -1,92 Pp. | 5 | 31,15 USDT | 0,86× |
| b | aggressiv | 9’852,92 USDT | -1,47 % | -2,93 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’756,32 USDT | -2,44 % | -0,03 Pp. | 145 | 121,25 USDT | -2,20× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’372,94 USDT | -6,27 % | -3,86 Pp. | 119 | 160,65 USDT | -3,05× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’384,65 USDT | -6,15 % | -3,75 Pp. | 96 | 201,57 USDT | -2,11× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’976,81 USDT | -0,23 % | 2,18 Pp. | 0 | 4,40 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’953,60 USDT | -0,46 % | 1,94 Pp. | 0 | 8,79 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’911,64 USDT | -0,88 % | 1,52 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09730000 USDT (12.12.2026 01:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 57,52000000 USDT (12.12.2026 01:26 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 447,74000000 USDT (12.12.2026 01:26 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00881000 USDT (12.12.2026 01:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,10120000 USDT (12.12.2026 01:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,92400000 USDT (12.12.2026 01:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,73400000 USDT (12.12.2026 01:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,06924800 USDT (12.12.2026 01:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06710000 USDT (12.12.2026 01:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02525000 USDT (12.12.2026 01:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,04354214 USDT, Menge 14’146,04880580. Letzter Kurs 0,04043000 USDT (12.12.2026 01:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09730000 USDT (12.12.2026 01:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 57,52000000 USDT (12.12.2026 01:26 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 447,74000000 USDT (12.12.2026 01:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,10120000 USDT (12.12.2026 01:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,92400000 USDT (12.12.2026 01:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,73400000 USDT (12.12.2026 01:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06710000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 60,51857143 USDT, Menge 2,14733245. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02525000 USDT (12.12.2026 01:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,04354214 USDT, Menge 26’700,37136765. Letzter Kurs 0,04043000 USDT (12.12.2026 01:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,10120000 USDT (12.12.2026 01:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,92400000 USDT (12.12.2026 01:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,73400000 USDT (12.12.2026 01:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06710000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 60,51857143 USDT, Menge 0,00000000. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02525000 USDT (12.12.2026 01:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10102857 USDT, Menge 34’665,27225730. Letzter Kurs 0,09730000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’455,10000000 USDT (12.12.2026 01:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 82,94550000 USDT (12.12.2026 01:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,43800000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’455,10000000 USDT (12.12.2026 01:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 82,94550000 USDT (12.12.2026 01:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,43800000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’455,10000000 USDT (12.12.2026 01:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 57,52000000 USDT (12.12.2026 01:26 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 44,97400000 USDT (12.12.2026 01:26 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 447,74000000 USDT (12.12.2026 01:26 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’325,50000000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00881000 USDT (12.12.2026 01:26 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74500000 USDT (12.12.2026 01:26 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00594000 USDT (12.12.2026 01:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,10120000 USDT (12.12.2026 01:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,92400000 USDT (12.12.2026 01:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,73400000 USDT (12.12.2026 01:26 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00040740 USDT (12.12.2026 01:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,06924800 USDT (12.12.2026 01:26 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08640000 USDT (12.12.2026 01:26 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,89040000 USDT (12.12.2026 01:26 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00584000 USDT (12.12.2026 01:26 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00639800 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05560000 USDT (12.12.2026 01:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06710000 USDT (12.12.2026 01:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02525000 USDT (12.12.2026 01:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 5’180,26386132. Letzter Kurs 0,09730000 USDT (12.12.2026 01:26 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 44,97400000 USDT (12.12.2026 01:26 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’325,50000000 USDT (12.12.2026 01:26 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00881000 USDT (12.12.2026 01:26 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74500000 USDT (12.12.2026 01:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,10120000 USDT (12.12.2026 01:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,92400000 USDT (12.12.2026 01:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,73400000 USDT (12.12.2026 01:26 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00040740 USDT (12.12.2026 01:26 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,06924800 USDT (12.12.2026 01:26 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00639800 USDT (12.12.2026 01:26 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02804000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05560000 USDT (12.12.2026 01:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06710000 USDT (12.12.2026 01:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02525000 USDT (12.12.2026 01:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 9’990,54417810. Letzter Kurs 0,09730000 USDT (12.12.2026 01:26 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,10120000 USDT (12.12.2026 01:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,92400000 USDT (12.12.2026 01:26 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,73400000 USDT (12.12.2026 01:26 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00639800 USDT (12.12.2026 01:26 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02804000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06710000 USDT (12.12.2026 01:26 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,06880000 USDT (12.12.2026 01:26 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02525000 USDT (12.12.2026 01:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 21’240,96671741. Letzter Kurs 0,09730000 USDT (12.12.2026 01:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,76900000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’455,10000000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 82,94550000 USDT (12.12.2026 01:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,43800000 USDT (12.12.2026 01:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,76900000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’455,10000000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 82,94550000 USDT (12.12.2026 01:26 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,43800000 USDT (12.12.2026 01:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,76900000 USDT (12.12.2026 01:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 47’374,83000000 USDT (12.12.2026 01:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’455,10000000 USDT (12.12.2026 01:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 59,78000000 USDT (12.12.2026 01:26 UTC).

## Letzte 15 Trades

- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04027000, Hyperliquid-Kurs 0,04022000 USDT. Stop 0,04354214 USDT aus 3 × ATR (0,00109071), Menge 14’146,04880580, Einsatz 569,66 USDT, geplantes Verlustrisiko 47,47 USDT, Einstiegsgebühr 0,57 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04027000, Hyperliquid-Kurs 0,04022000 USDT. Stop 0,04354214 USDT aus 3 × ATR (0,00109071), Menge 26’700,37136765, Einsatz 1’075,22 USDT, geplantes Verlustrisiko 89,61 USDT, Einstiegsgebühr 1,08 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10102857 USDT aus 3 × ATR (0,00134286), Menge 34’665,27225730, Einsatz 3’362,53 USDT, geplantes Verlustrisiko 146,52 USDT, Einstiegsgebühr 3,36 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10505714 USDT aus 3 × ATR (0,00134286), Menge 5’180,26386132, Einsatz 502,49 USDT, geplantes Verlustrisiko 42,78 USDT, Einstiegsgebühr 0,50 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10505714 USDT aus 3 × ATR (0,00134286), Menge 9’990,54417810, Einsatz 969,08 USDT, geplantes Verlustrisiko 82,51 USDT, Einstiegsgebühr 0,97 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10505714 USDT aus 3 × ATR (0,00134286), Menge 21’240,96671741, Einsatz 2’060,37 USDT, geplantes Verlustrisiko 175,43 USDT, Einstiegsgebühr 2,06 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08950714 USDT aus 3 × ATR (0,00166429), Menge 9’267,35154599, Einsatz 875,76 USDT, geplantes Verlustrisiko 47,98 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09730000 USDT, Gebühr 0,90 USDT, Ergebnis vor Gebühren 25,95 USDT, nach Gebühren 24,17 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03601929 USDT aus 3 × ATR (0,00136357), Menge 233,93541265, Einsatz 9,38 USDT, geplantes Verlustrisiko 0,97 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04060000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,11 USDT, nach Gebühren 0,10 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08950714 USDT aus 3 × ATR (0,00166429), Menge 17’397,22764988, Einsatz 1’644,04 USDT, geplantes Verlustrisiko 90,06 USDT, Einstiegsgebühr 1,64 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09730000 USDT, Gebühr 1,69 USDT, Ergebnis vor Gebühren 48,71 USDT, nach Gebühren 45,38 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03601929 USDT aus 3 × ATR (0,00136357), Menge 244,54567651, Einsatz 9,81 USDT, geplantes Verlustrisiko 1,02 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04060000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,12 USDT, nach Gebühren 0,10 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08950714 USDT aus 3 × ATR (0,00166429), Menge 33’779,64369597, Einsatz 3’192,18 USDT, geplantes Verlustrisiko 174,87 USDT, Einstiegsgebühr 3,19 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09730000 USDT, Gebühr 3,29 USDT, Ergebnis vor Gebühren 94,58 USDT, nach Gebühren 88,10 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03601929 USDT aus 3 × ATR (0,00136357), Menge 388,53398793, Einsatz 15,58 USDT, geplantes Verlustrisiko 1,62 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04060000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,19 USDT, nach Gebühren 0,16 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08451429 USDT aus 3 × ATR (0,00166429), Menge 4’803,59181866, Einsatz 453,94 USDT, geplantes Verlustrisiko 48,83 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09730000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren 13,45 USDT, nach Gebühren 12,53 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03192857 USDT aus 3 × ATR (0,00136357), Menge 1’416,80006186, Einsatz 56,83 USDT, geplantes Verlustrisiko 11,69 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04060000 USDT, Gebühr 0,06 USDT, Ergebnis vor Gebühren 0,69 USDT, nach Gebühren 0,58 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08451429 USDT aus 3 × ATR (0,00166429), Menge 9’340,37160135, Einsatz 882,67 USDT, geplantes Verlustrisiko 94,94 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 12.12.2026 01:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09730000 USDT, Gebühr 0,91 USDT, Ergebnis vor Gebühren 26,15 USDT, nach Gebühren 24,36 USDT.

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
