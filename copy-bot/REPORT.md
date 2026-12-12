# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 12.12.2026 08:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’178,11 USDT wert (1,78 %, Kursstand 12.12.2026 08:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’536,92 USDT | -4,63 % | -6,41 Pp. | 192 | 259,00 USDT | -1,44× |
| a | normal | 8’994,22 USDT | -10,06 % | -11,84 Pp. | 125 | 261,37 USDT | -3,51× |
| a | aggressiv | 8’486,74 USDT | -15,13 % | -16,91 Pp. | 84 | 305,17 USDT | -4,01× |
| b | vorsichtig | 9’964,24 USDT | -0,36 % | -2,14 Pp. | 7 | 21,31 USDT | -1,04× |
| b | normal | 9’932,11 USDT | -0,68 % | -2,46 Pp. | 7 | 40,05 USDT | -1,05× |
| b | aggressiv | 9’795,80 USDT | -2,04 % | -3,82 Pp. | 6 | 63,39 USDT | -2,57× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’741,17 USDT | -2,59 % | -0,49 Pp. | 145 | 121,25 USDT | -2,20× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’340,60 USDT | -6,59 % | -4,50 Pp. | 119 | 160,65 USDT | -3,05× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’277,63 USDT | -7,22 % | -5,13 Pp. | 96 | 201,57 USDT | -2,11× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’971,40 USDT | -0,29 % | 1,81 Pp. | 0 | 4,40 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’942,75 USDT | -0,57 % | 1,52 Pp. | 0 | 8,79 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’895,15 USDT | -1,05 % | 1,05 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 57,91000000 USDT (12.12.2026 08:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 448,52000000 USDT (12.12.2026 08:11 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00875000 USDT (12.12.2026 08:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,09880000 USDT (12.12.2026 08:11 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,91900000 USDT (12.12.2026 08:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,83900000 USDT (12.12.2026 08:11 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,06941600 USDT (12.12.2026 08:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06560000 USDT (12.12.2026 08:11 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02508000 USDT (12.12.2026 08:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,04354214 USDT, Menge 14’146,04880580. Letzter Kurs 0,03938000 USDT (12.12.2026 08:11 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,22400000 USDT (12.12.2026 08:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 57,91000000 USDT (12.12.2026 08:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 448,52000000 USDT (12.12.2026 08:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,09880000 USDT (12.12.2026 08:11 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,91900000 USDT (12.12.2026 08:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,83900000 USDT (12.12.2026 08:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06560000 USDT (12.12.2026 08:11 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02508000 USDT (12.12.2026 08:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,04354214 USDT, Menge 26’700,37136765. Letzter Kurs 0,03938000 USDT (12.12.2026 08:11 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,22400000 USDT (12.12.2026 08:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,09880000 USDT (12.12.2026 08:11 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,91900000 USDT (12.12.2026 08:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,83900000 USDT (12.12.2026 08:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06560000 USDT (12.12.2026 08:11 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02508000 USDT (12.12.2026 08:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 22,28814118. Letzter Kurs 82,92050000 USDT (12.12.2026 08:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,47900000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 26,23627208. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 85,03264286 USDT, Menge 44,53479686. Letzter Kurs 82,92050000 USDT (12.12.2026 08:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,47900000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 12.12.2026 07:56 UTC, Stop 61,92642857 USDT, Menge 52,29215536. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 61,95928571 USDT, Menge 92,46835639. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**. Einstieg 12.12.2026 05:41 UTC, Stop 84,07521429 USDT, Menge 51,24196569. Letzter Kurs 82,92050000 USDT (12.12.2026 08:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 57,91000000 USDT (12.12.2026 08:11 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,16300000 USDT (12.12.2026 08:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 448,52000000 USDT (12.12.2026 08:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’353,00000000 USDT (12.12.2026 08:11 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’525,53000000 USDT (12.12.2026 08:11 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00875000 USDT (12.12.2026 08:11 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74800000 USDT (12.12.2026 08:11 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00551000 USDT (12.12.2026 08:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,09880000 USDT (12.12.2026 08:11 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,91900000 USDT (12.12.2026 08:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,83900000 USDT (12.12.2026 08:11 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00040600 USDT (12.12.2026 08:11 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,06941600 USDT (12.12.2026 08:11 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08500000 USDT (12.12.2026 08:11 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,90595000 USDT (12.12.2026 08:11 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00585000 USDT (12.12.2026 08:11 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00625400 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05498000 USDT (12.12.2026 08:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06560000 USDT (12.12.2026 08:11 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02508000 USDT (12.12.2026 08:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 5’180,26386132. Letzter Kurs 0,09950000 USDT (12.12.2026 08:11 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,16300000 USDT (12.12.2026 08:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’353,00000000 USDT (12.12.2026 08:11 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00875000 USDT (12.12.2026 08:11 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,74800000 USDT (12.12.2026 08:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,09880000 USDT (12.12.2026 08:11 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,91900000 USDT (12.12.2026 08:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,83900000 USDT (12.12.2026 08:11 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00040600 USDT (12.12.2026 08:11 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,06941600 USDT (12.12.2026 08:11 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00625400 USDT (12.12.2026 08:11 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02780000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05498000 USDT (12.12.2026 08:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06560000 USDT (12.12.2026 08:11 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02508000 USDT (12.12.2026 08:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 9’990,54417810. Letzter Kurs 0,09950000 USDT (12.12.2026 08:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,09880000 USDT (12.12.2026 08:11 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,91900000 USDT (12.12.2026 08:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,83900000 USDT (12.12.2026 08:11 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00625400 USDT (12.12.2026 08:11 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02780000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06560000 USDT (12.12.2026 08:11 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,07000000 USDT (12.12.2026 08:11 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02508000 USDT (12.12.2026 08:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 12.12.2026 01:16 UTC, Stop 0,10505714 USDT, Menge 21’240,96671741. Letzter Kurs 0,09950000 USDT (12.12.2026 08:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,76700000 USDT (12.12.2026 08:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 47’525,53000000 USDT (12.12.2026 08:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’460,08000000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 82,92050000 USDT (12.12.2026 08:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,47900000 USDT (12.12.2026 08:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,76700000 USDT (12.12.2026 08:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 47’525,53000000 USDT (12.12.2026 08:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’460,08000000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 82,92050000 USDT (12.12.2026 08:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,47900000 USDT (12.12.2026 08:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,76700000 USDT (12.12.2026 08:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 47’525,53000000 USDT (12.12.2026 08:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’460,08000000 USDT (12.12.2026 08:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 60,03000000 USDT (12.12.2026 08:11 UTC).

## Letzte 15 Trades

- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 12.12.2026 07:56 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x335194…5e89`, `0x377325…a3a6`, `0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,15000000, Hyperliquid-Kurs 60,09250000 USDT. Stop 61,92642857 USDT aus 3 × ATR (0,59214286), Menge 26,23627208, Einsatz 1’578,11 USDT, geplantes Verlustrisiko 49,81 USDT, Einstiegsgebühr 1,58 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 12.12.2026 07:56 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x335194…5e89`, `0x377325…a3a6`, `0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,15000000, Hyperliquid-Kurs 60,09250000 USDT. Stop 61,92642857 USDT aus 3 × ATR (0,59214286), Menge 52,29215536, Einsatz 3’145,37 USDT, geplantes Verlustrisiko 99,28 USDT, Einstiegsgebühr 3,15 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 58,71000000, Hyperliquid-Kurs 58,65550000 USDT. Stop 60,51857143 USDT aus 3 × ATR (0,60285714), Menge 2,14733245, Einsatz 126,07 USDT, geplantes Verlustrisiko 4,14 USDT, Einstiegsgebühr 0,13 USDT.
  - Ausstieg 12.12.2026 07:16 UTC. Stop erreicht. Kurs 60,57000000 USDT, Gebühr 0,13 USDT, Ergebnis vor Gebühren -3,99 USDT, nach Gebühren -4,25 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 58,71000000, Hyperliquid-Kurs 58,65550000 USDT. Stop 60,51857143 USDT aus 3 × ATR (0,60285714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 12.12.2026 07:16 UTC. Stop erreicht. Kurs 60,57000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 48’481,72142857 USDT aus 3 × ATR (509,10714286), Menge 0,03074528, Einsatz 1’443,63 USDT, geplantes Verlustrisiko 49,89 USDT, Einstiegsgebühr 1,44 USDT.
  - Ausstieg 12.12.2026 05:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 47’556,87000000 USDT, Gebühr 1,46 USDT, Ergebnis vor Gebühren -18,52 USDT, nach Gebühren -21,43 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’499,58500000 USDT aus 3 × ATR (16,08500000), Menge 0,97420233, Einsatz 1’413,89 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 1,41 USDT.
  - Ausstieg 12.12.2026 05:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1’459,77000000 USDT, Gebühr 1,42 USDT, Ergebnis vor Gebühren -8,22 USDT, nach Gebühren -11,06 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 48’481,72142857 USDT aus 3 × ATR (509,10714286), Menge 0,06135636, Einsatz 2’880,95 USDT, geplantes Verlustrisiko 99,57 USDT, Einstiegsgebühr 2,88 USDT.
  - Ausstieg 12.12.2026 05:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 47’556,87000000 USDT, Gebühr 2,92 USDT, Ergebnis vor Gebühren -36,97 USDT, nach Gebühren -42,76 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’499,58500000 USDT aus 3 × ATR (16,08500000), Menge 1,94387097, Einsatz 2’821,20 USDT, geplantes Verlustrisiko 99,54 USDT, Einstiegsgebühr 2,82 USDT.
  - Ausstieg 12.12.2026 05:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1’459,77000000 USDT, Gebühr 2,84 USDT, Ergebnis vor Gebühren -16,41 USDT, nach Gebühren -22,07 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 48’481,72142857 USDT aus 3 × ATR (509,10714286), Menge 0,12232389, Einsatz 5’743,64 USDT, geplantes Verlustrisiko 198,50 USDT, Einstiegsgebühr 5,74 USDT.
  - Ausstieg 12.12.2026 05:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 47’556,87000000 USDT, Gebühr 5,82 USDT, Ergebnis vor Gebühren -73,70 USDT, nach Gebühren -85,26 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’499,58500000 USDT aus 3 × ATR (16,08500000), Menge 2,87428824, Einsatz 4’171,54 USDT, geplantes Verlustrisiko 147,18 USDT, Einstiegsgebühr 4,17 USDT.
  - Ausstieg 12.12.2026 05:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1’459,77000000 USDT, Gebühr 4,20 USDT, Ergebnis vor Gebühren -24,26 USDT, nach Gebühren -32,63 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 12.12.2026 05:41 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x335194…5e89`, `0x377325…a3a6`, `0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 59,96000000, Hyperliquid-Kurs 59,91750000 USDT. Stop 61,95928571 USDT aus 3 × ATR (0,66642857), Menge 92,46835639, Einsatz 5’544,40 USDT, geplantes Verlustrisiko 196,14 USDT, Einstiegsgebühr 5,54 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**
  - Einstieg 12.12.2026 05:41 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 83,00700000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,07521429 USDT aus 3 × ATR (0,35607143), Menge 51,24196569, Einsatz 4’253,44 USDT, geplantes Verlustrisiko 62,44 USDT, Einstiegsgebühr 3,83 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10102857 USDT aus 3 × ATR (0,00134286), Menge 34’665,27225730, Einsatz 3’362,53 USDT, geplantes Verlustrisiko 146,52 USDT, Einstiegsgebühr 3,36 USDT.
  - Ausstieg 12.12.2026 03:46 UTC. Stop erreicht. Kurs 0,10130000 USDT, Gebühr 3,51 USDT, Ergebnis vor Gebühren -149,06 USDT, nach Gebühren -155,93 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,10760000, Hyperliquid-Kurs 0,10753500 USDT. Stop 0,12065000 USDT aus 3 × ATR (0,00435000), Menge 3’765,99466871, Einsatz 405,22 USDT, geplantes Verlustrisiko 50,01 USDT, Einstiegsgebühr 0,41 USDT.
  - Ausstieg 12.12.2026 02:06 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09780000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren 36,91 USDT, nach Gebühren 36,13 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,10760000, Hyperliquid-Kurs 0,10753500 USDT. Stop 0,12065000 USDT aus 3 × ATR (0,00435000), Menge 70,18838325, Einsatz 7,55 USDT, geplantes Verlustrisiko 0,93 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 12.12.2026 02:06 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09780000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,69 USDT, nach Gebühren 0,67 USDT.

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
