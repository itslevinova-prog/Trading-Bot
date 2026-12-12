# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 12.12.2026 11:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’234,38 USDT wert (2,34 %, Kursstand 12.12.2026 11:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’505,59 USDT | -4,94 % | -7,29 Pp. | 194 | 261,85 USDT | -1,35× |
| a | normal | 8’964,99 USDT | -10,35 % | -12,69 Pp. | 127 | 264,01 USDT | -3,34× |
| a | aggressiv | 8’420,59 USDT | -15,79 % | -18,14 Pp. | 84 | 308,44 USDT | -4,01× |
| b | vorsichtig | 9’956,94 USDT | -0,43 % | -2,77 Pp. | 7 | 21,31 USDT | -1,04× |
| b | normal | 9’918,12 USDT | -0,82 % | -3,16 Pp. | 7 | 40,05 USDT | -1,05× |
| b | aggressiv | 9’774,04 USDT | -2,26 % | -4,60 Pp. | 6 | 63,39 USDT | -2,57× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’749,57 USDT | -2,50 % | -0,95 Pp. | 146 | 122,11 USDT | -2,10× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’367,96 USDT | -6,32 % | -4,77 Pp. | 119 | 160,65 USDT | -3,05× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’315,26 USDT | -6,85 % | -5,29 Pp. | 96 | 201,57 USDT | -2,11× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’952,09 USDT | -0,48 % | 1,08 Pp. | 0 | 4,40 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’904,10 USDT | -0,96 % | 0,60 Pp. | 0 | 8,79 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’826,38 USDT | -1,74 % | -0,18 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 58,08000000 USDT (12.12.2026 11:16 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00872000 USDT (12.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,09890000 USDT (12.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,90400000 USDT (12.12.2026 11:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,83500000 USDT (12.12.2026 11:16 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,06956300 USDT (12.12.2026 11:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06560000 USDT (12.12.2026 11:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02449000 USDT (12.12.2026 11:16 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,22000000 USDT (12.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03679786 USDT, Menge 20’260,63184357. Letzter Kurs 0,03790000 USDT (12.12.2026 11:16 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19740000 USDT (12.12.2026 11:16 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00866300 USDT (12.12.2026 11:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 58,08000000 USDT (12.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,09890000 USDT (12.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,90400000 USDT (12.12.2026 11:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,83500000 USDT (12.12.2026 11:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06560000 USDT (12.12.2026 11:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02449000 USDT (12.12.2026 11:16 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,22000000 USDT (12.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03679786 USDT, Menge 30’738,64748235. Letzter Kurs 0,03790000 USDT (12.12.2026 11:16 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00866300 USDT (12.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,09890000 USDT (12.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,90400000 USDT (12.12.2026 11:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,83500000 USDT (12.12.2026 11:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06560000 USDT (12.12.2026 11:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02449000 USDT (12.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03679786 USDT, Menge 72’114,63467720. Letzter Kurs 0,03790000 USDT (12.12.2026 11:16 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19740000 USDT (12.12.2026 11:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 83,02050000 USDT (12.12.2026 11:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,49500000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 26,23627208. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 83,02050000 USDT (12.12.2026 11:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,49500000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 52,29215536. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 61,95928571 USDT, Menge 92,46835639. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 84,07521429 USDT, Menge 51,24196569. Letzter Kurs 83,02050000 USDT (12.12.2026 11:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 58,08000000 USDT (12.12.2026 11:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,38700000 USDT (12.12.2026 11:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’358,50000000 USDT (12.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’788,29000000 USDT (12.12.2026 11:16 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00872000 USDT (12.12.2026 11:16 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,73800000 USDT (12.12.2026 11:16 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00539000 USDT (12.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,09890000 USDT (12.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,90400000 USDT (12.12.2026 11:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,83500000 USDT (12.12.2026 11:16 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00040190 USDT (12.12.2026 11:16 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,06956300 USDT (12.12.2026 11:16 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08490000 USDT (12.12.2026 11:16 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,91165000 USDT (12.12.2026 11:16 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00579000 USDT (12.12.2026 11:16 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00622900 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05478000 USDT (12.12.2026 11:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06560000 USDT (12.12.2026 11:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02449000 USDT (12.12.2026 11:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 5’180,26386132. Letzter Kurs 0,09840000 USDT (12.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 12.12.2026 09:06 UTC, Stop 0,03451571 USDT, Menge 191,56746314. Letzter Kurs 0,03790000 USDT (12.12.2026 11:16 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00866300 USDT (12.12.2026 11:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,38700000 USDT (12.12.2026 11:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’358,50000000 USDT (12.12.2026 11:16 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00872000 USDT (12.12.2026 11:16 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,73800000 USDT (12.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,09890000 USDT (12.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,90400000 USDT (12.12.2026 11:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,83500000 USDT (12.12.2026 11:16 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00040190 USDT (12.12.2026 11:16 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,06956300 USDT (12.12.2026 11:16 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00622900 USDT (12.12.2026 11:16 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02792000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05478000 USDT (12.12.2026 11:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06560000 USDT (12.12.2026 11:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02449000 USDT (12.12.2026 11:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 9’990,54417810. Letzter Kurs 0,09840000 USDT (12.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,09890000 USDT (12.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,90400000 USDT (12.12.2026 11:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,83500000 USDT (12.12.2026 11:16 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00622900 USDT (12.12.2026 11:16 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02792000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06560000 USDT (12.12.2026 11:16 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,06900000 USDT (12.12.2026 11:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02449000 USDT (12.12.2026 11:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 21’240,96671741. Letzter Kurs 0,09840000 USDT (12.12.2026 11:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77700000 USDT (12.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 47’788,29000000 USDT (12.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’464,86000000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,02050000 USDT (12.12.2026 11:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,49500000 USDT (12.12.2026 11:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77700000 USDT (12.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 47’788,29000000 USDT (12.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’464,86000000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,02050000 USDT (12.12.2026 11:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,49500000 USDT (12.12.2026 11:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77700000 USDT (12.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 47’788,29000000 USDT (12.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’464,86000000 USDT (12.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 60,21000000 USDT (12.12.2026 11:16 UTC).

## Letzte 15 Trades

- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 11:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00867300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00897171 USDT aus 3 × ATR (0,00009957), Menge 44’004,92463727, Einsatz 381,65 USDT, geplantes Verlustrisiko 13,49 USDT, Einstiegsgebühr 0,17 USDT.
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**
  - Einstieg 12.12.2026 11:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00867300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00897171 USDT aus 3 × ATR (0,00009957), Menge 34’070,14227589, Einsatz 295,49 USDT, geplantes Verlustrisiko 10,45 USDT, Einstiegsgebühr 0,13 USDT.
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 11:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00867300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00927043 USDT aus 3 × ATR (0,00009957), Menge 70’977,03604095, Einsatz 615,58 USDT, geplantes Verlustrisiko 42,98 USDT, Einstiegsgebühr 0,28 USDT.
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 21:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 456,31000000, Hyperliquid-Kurs 456,15500000 USDT. Stop 475,07285714 USDT aus 3 × ATR (6,25428571), Menge 0,73304094, Einsatz 334,49 USDT, geplantes Verlustrisiko 14,44 USDT, Einstiegsgebühr 0,33 USDT.
  - Ausstieg 12.12.2026 10:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 449,49000000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 5,00 USDT, nach Gebühren 4,34 USDT.
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 21:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 456,31000000, Hyperliquid-Kurs 456,15500000 USDT. Stop 475,07285714 USDT aus 3 × ATR (6,25428571), Menge 0,58018429, Einsatz 264,74 USDT, geplantes Verlustrisiko 11,43 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 12.12.2026 10:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 449,49000000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren 3,96 USDT, nach Gebühren 3,43 USDT.
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 21:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 456,31000000, Hyperliquid-Kurs 456,15500000 USDT. Stop 493,83571429 USDT aus 3 × ATR (6,25428571), Menge 1,28600197, Einsatz 586,82 USDT, geplantes Verlustrisiko 49,48 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 12.12.2026 10:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 449,49000000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren 8,77 USDT, nach Gebühren 7,61 USDT.
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 12.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,19720000, Hyperliquid-Kurs 0,19687000 USDT. Stop 0,19261429 USDT aus 3 × ATR (0,00152857), Menge 5’095,24585442, Einsatz 1’004,78 USDT, geplantes Verlustrisiko 25,35 USDT, Einstiegsgebühr 1,00 USDT.
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 12.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,19720000, Hyperliquid-Kurs 0,19687000 USDT. Stop 0,19261429 USDT aus 3 × ATR (0,00152857), Menge 2’268,41361156, Einsatz 447,33 USDT, geplantes Verlustrisiko 11,29 USDT, Einstiegsgebühr 0,45 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03679786 USDT aus 3 × ATR (0,00076071), Menge 20’260,63184357, Einsatz 791,79 USDT, geplantes Verlustrisiko 47,77 USDT, Einstiegsgebühr 0,79 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03679786 USDT aus 3 × ATR (0,00076071), Menge 30’738,64748235, Einsatz 1’201,27 USDT, geplantes Verlustrisiko 72,48 USDT, Einstiegsgebühr 1,20 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03679786 USDT aus 3 × ATR (0,00076071), Menge 72’114,63467720, Einsatz 2’818,24 USDT, geplantes Verlustrisiko 170,05 USDT, Einstiegsgebühr 2,82 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 12.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,03908000, Hyperliquid-Kurs 0,03901000 USDT. Stop 0,03451571 USDT aus 3 × ATR (0,00076071), Menge 191,56746314, Einsatz 7,49 USDT, geplantes Verlustrisiko 0,89 USDT, Einstiegsgebühr 0,01 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04027000, Hyperliquid-Kurs 0,04022000 USDT. Stop 0,04354214 USDT aus 3 × ATR (0,00109071), Menge 14’146,04880580, Einsatz 569,66 USDT, geplantes Verlustrisiko 47,47 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 12.12.2026 09:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03921000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren 14,99 USDT, nach Gebühren 13,87 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04027000, Hyperliquid-Kurs 0,04022000 USDT. Stop 0,04354214 USDT aus 3 × ATR (0,00109071), Menge 26’700,37136765, Einsatz 1’075,22 USDT, geplantes Verlustrisiko 89,61 USDT, Einstiegsgebühr 1,08 USDT.
  - Ausstieg 12.12.2026 09:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03921000 USDT, Gebühr 1,05 USDT, Ergebnis vor Gebühren 28,30 USDT, nach Gebühren 26,18 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 12.12.2026 07:56 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x335194…5e89`, `0x377325…a3a6`, `0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,15000000, Hyperliquid-Kurs 60,09250000 USDT. Stop 61,92642857 USDT aus 3 × ATR (0,59214286), Menge 26,23627208, Einsatz 1’578,11 USDT, geplantes Verlustrisiko 49,81 USDT, Einstiegsgebühr 1,58 USDT.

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
