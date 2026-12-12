# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 12.12.2026 00:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’121,53 USDT wert (1,22 %, Kursstand 12.12.2026 00:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’504,96 USDT | -4,95 % | -6,17 Pp. | 189 | 256,39 USDT | -1,71× |
| a | normal | 8’967,88 USDT | -10,32 % | -11,54 Pp. | 121 | 257,83 USDT | -3,74× |
| a | aggressiv | 8’716,26 USDT | -12,84 % | -14,05 Pp. | 80 | 295,00 USDT | -4,00× |
| b | vorsichtig | 9’981,89 USDT | -0,18 % | -1,40 Pp. | 5 | 16,85 USDT | 0,87× |
| b | normal | 9’965,42 USDT | -0,35 % | -1,56 Pp. | 5 | 31,15 USDT | 0,86× |
| b | aggressiv | 9’870,63 USDT | -1,29 % | -2,51 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’760,06 USDT | -2,40 % | 0,24 Pp. | 143 | 120,22 USDT | -2,35× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’368,43 USDT | -6,32 % | -3,67 Pp. | 117 | 158,65 USDT | -3,28× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’414,99 USDT | -5,85 % | -3,21 Pp. | 94 | 197,44 USDT | -2,45× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’972,09 USDT | -0,28 % | 2,36 Pp. | 0 | 4,40 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’944,16 USDT | -0,56 % | 2,08 Pp. | 0 | 8,79 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’892,45 USDT | -1,08 % | 1,57 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 57,48000000 USDT (12.12.2026 00:31 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 447,40000000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 9’267,35154599. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00884000 USDT (12.12.2026 00:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,10290000 USDT (12.12.2026 00:31 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,91600000 USDT (12.12.2026 00:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,70800000 USDT (12.12.2026 00:31 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,06931400 USDT (12.12.2026 00:31 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06750000 USDT (12.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03601929 USDT, Menge 233,93541265. Letzter Kurs 0,04112000 USDT (12.12.2026 00:31 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02545000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 57,48000000 USDT (12.12.2026 00:31 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 447,40000000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 17’397,22764988. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,10290000 USDT (12.12.2026 00:31 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,91600000 USDT (12.12.2026 00:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,70800000 USDT (12.12.2026 00:31 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06750000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 60,51857143 USDT, Menge 2,14733245. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03601929 USDT, Menge 244,54567651. Letzter Kurs 0,04112000 USDT (12.12.2026 00:31 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02545000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 33’779,64369597. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,10290000 USDT (12.12.2026 00:31 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,91600000 USDT (12.12.2026 00:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,70800000 USDT (12.12.2026 00:31 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06750000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 60,51857143 USDT, Menge 0,00000000. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03601929 USDT, Menge 388,53398793. Letzter Kurs 0,04112000 USDT (12.12.2026 00:31 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02545000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’453,77000000 USDT (12.12.2026 00:31 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 82,90950000 USDT (12.12.2026 00:31 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,42600000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’453,77000000 USDT (12.12.2026 00:31 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 82,90950000 USDT (12.12.2026 00:31 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,42600000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’453,77000000 USDT (12.12.2026 00:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 57,48000000 USDT (12.12.2026 00:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 44,85100000 USDT (12.12.2026 00:31 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 447,40000000 USDT (12.12.2026 00:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’312,50000000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 4’803,59181866. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00884000 USDT (12.12.2026 00:31 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74700000 USDT (12.12.2026 00:31 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00558000 USDT (12.12.2026 00:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,10290000 USDT (12.12.2026 00:31 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,91600000 USDT (12.12.2026 00:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,70800000 USDT (12.12.2026 00:31 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00041190 USDT (12.12.2026 00:31 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,06931400 USDT (12.12.2026 00:31 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08670000 USDT (12.12.2026 00:31 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,89655000 USDT (12.12.2026 00:31 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00584000 USDT (12.12.2026 00:31 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00646900 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05571000 USDT (12.12.2026 00:31 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06750000 USDT (12.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03192857 USDT, Menge 1’416,80006186. Letzter Kurs 0,04112000 USDT (12.12.2026 00:31 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02545000 USDT (12.12.2026 00:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 44,85100000 USDT (12.12.2026 00:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’312,50000000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 9’340,37160135. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00884000 USDT (12.12.2026 00:31 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74700000 USDT (12.12.2026 00:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,10290000 USDT (12.12.2026 00:31 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,91600000 USDT (12.12.2026 00:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,70800000 USDT (12.12.2026 00:31 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00041190 USDT (12.12.2026 00:31 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,06931400 USDT (12.12.2026 00:31 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00646900 USDT (12.12.2026 00:31 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02793000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05571000 USDT (12.12.2026 00:31 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06750000 USDT (12.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03192857 USDT, Menge 3’091,40496439. Letzter Kurs 0,04112000 USDT (12.12.2026 00:31 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02545000 USDT (12.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 18’641,79113430. Letzter Kurs 0,09640000 USDT (12.12.2026 00:31 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,10290000 USDT (12.12.2026 00:31 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,91600000 USDT (12.12.2026 00:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,70800000 USDT (12.12.2026 00:31 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00646900 USDT (12.12.2026 00:31 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02793000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06750000 USDT (12.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03192857 USDT, Menge 6’167,10352957. Letzter Kurs 0,04112000 USDT (12.12.2026 00:31 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,06650000 USDT (12.12.2026 00:31 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02545000 USDT (12.12.2026 00:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77600000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’453,77000000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 82,90950000 USDT (12.12.2026 00:31 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,42600000 USDT (12.12.2026 00:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77600000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’453,77000000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 82,90950000 USDT (12.12.2026 00:31 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,42600000 USDT (12.12.2026 00:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77600000 USDT (12.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 47’261,32000000 USDT (12.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’453,77000000 USDT (12.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 59,88000000 USDT (12.12.2026 00:31 UTC).

## Letzte 15 Trades

- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03264286 USDT aus 3 × ATR (0,69671429), Menge 22,28814118, Einsatz 1’848,63 USDT, geplantes Verlustrisiko 49,95 USDT, Einstiegsgebühr 1,66 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 78,59185714 USDT aus 3 × ATR (0,71628571), Menge 21,82607903, Einsatz 1’668,45 USDT, geplantes Verlustrisiko 49,95 USDT, Einstiegsgebühr 1,50 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03264286 USDT aus 3 × ATR (0,69671429), Menge 44,53479686, Einsatz 3’693,83 USDT, geplantes Verlustrisiko 99,82 USDT, Einstiegsgebühr 3,32 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 78,59185714 USDT aus 3 × ATR (0,71628571), Menge 7,48182297, Einsatz 571,93 USDT, geplantes Verlustrisiko 17,12 USDT, Einstiegsgebühr 0,51 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 87,12278571 USDT aus 3 × ATR (0,69671429), Menge 11,50714351, Einsatz 954,43 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,86 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 80,74071429 USDT aus 3 × ATR (0,71628571), Menge 11,23183244, Einsatz 858,59 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,77 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 87,12278571 USDT aus 3 × ATR (0,69671429), Menge 22,95167811, Einsatz 1’903,67 USDT, geplantes Verlustrisiko 99,46 USDT, Einstiegsgebühr 1,71 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 80,74071429 USDT aus 3 × ATR (0,71628571), Menge 22,40062416, Einsatz 1’712,37 USDT, geplantes Verlustrisiko 99,44 USDT, Einstiegsgebühr 1,54 USDT.
- **BIO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 23:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01310000, Hyperliquid-Kurs 0,01307700 USDT. Stop 0,01392929 USDT aus 3 × ATR (0,00027643), Menge 55’671,32111190, Einsatz 729,29 USDT, geplantes Verlustrisiko 47,67 USDT, Einstiegsgebühr 0,73 USDT.
  - Ausstieg 12.12.2026 00:01 UTC. Stop erreicht. Kurs 0,01407000 USDT, Gebühr 0,78 USDT, Ergebnis vor Gebühren -54,00 USDT, nach Gebühren -55,51 USDT.
- **BOME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00039460, Hyperliquid-Kurs 0,00039300 USDT. Stop 0,00040782 USDT aus 3 × ATR (0,00000441), Menge 3’386’302,67613396, Einsatz 1’336,24 USDT, geplantes Verlustrisiko 47,49 USDT, Einstiegsgebühr 1,34 USDT.
  - Ausstieg 11.12.2026 22:06 UTC. Stop erreicht. Kurs 0,00040850 USDT, Gebühr 1,38 USDT, Ergebnis vor Gebühren -47,07 USDT, nach Gebühren -49,79 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,02122929 USDT aus 3 × ATR (0,00052357), Menge 581,71999584, Einsatz 13,26 USDT, geplantes Verlustrisiko 0,94 USDT, Einstiegsgebühr 0,01 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,02122929 USDT aus 3 × ATR (0,00052357), Menge 565,28508437, Einsatz 12,89 USDT, geplantes Verlustrisiko 0,91 USDT, Einstiegsgebühr 0,01 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,02122929 USDT aus 3 × ATR (0,00052357), Menge 833,75955842, Einsatz 19,01 USDT, geplantes Verlustrisiko 1,35 USDT, Einstiegsgebühr 0,02 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,01965857 USDT aus 3 × ATR (0,00052357), Menge 391,43128124, Einsatz 8,92 USDT, geplantes Verlustrisiko 1,25 USDT, Einstiegsgebühr 0,01 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,01965857 USDT aus 3 × ATR (0,00052357), Menge 383,96219894, Einsatz 8,75 USDT, geplantes Verlustrisiko 1,22 USDT, Einstiegsgebühr 0,01 USDT.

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
