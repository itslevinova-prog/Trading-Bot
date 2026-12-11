# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 11.12.2026 17:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’063,89 USDT wert (0,64 %, Kursstand 11.12.2026 17:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’567,27 USDT | -4,33 % | -4,97 Pp. | 187 | 253,50 USDT | -1,32× |
| a | normal | 8’915,87 USDT | -10,84 % | -11,48 Pp. | 121 | 257,83 USDT | -3,74× |
| a | aggressiv | 8’668,80 USDT | -13,31 % | -13,95 Pp. | 80 | 295,00 USDT | -4,00× |
| b | vorsichtig | 9’998,94 USDT | -0,01 % | -0,65 Pp. | 5 | 13,68 USDT | 0,87× |
| b | normal | 9’997,56 USDT | -0,02 % | -0,66 Pp. | 5 | 27,31 USDT | 0,86× |
| b | aggressiv | 9’923,35 USDT | -0,77 % | -1,41 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’804,18 USDT | -1,96 % | 1,24 Pp. | 143 | 120,22 USDT | -2,35× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’398,48 USDT | -6,02 % | -2,82 Pp. | 117 | 158,65 USDT | -3,28× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’378,57 USDT | -6,21 % | -3,02 Pp. | 94 | 197,44 USDT | -2,45× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’983,50 USDT | -0,17 % | 3,03 Pp. | 0 | 2,76 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’967,02 USDT | -0,33 % | 2,87 Pp. | 0 | 5,53 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’921,02 USDT | -0,79 % | 2,41 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 56,95000000 USDT (11.12.2026 17:56 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 445,07000000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 9’267,35154599. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00882000 USDT (11.12.2026 17:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,10380000 USDT (11.12.2026 17:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,94700000 USDT (11.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,68400000 USDT (11.12.2026 17:56 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00040782 USDT, Menge 3’386’302,67613396. Letzter Kurs 0,00040090 USDT (11.12.2026 17:56 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,07003000 USDT (11.12.2026 17:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06710000 USDT (11.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03601929 USDT, Menge 233,93541265. Letzter Kurs 0,03999000 USDT (11.12.2026 17:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02354000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 56,95000000 USDT (11.12.2026 17:56 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 445,07000000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 17’397,22764988. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,10380000 USDT (11.12.2026 17:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,94700000 USDT (11.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,68400000 USDT (11.12.2026 17:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06710000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 60,51857143 USDT, Menge 2,14733245. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03601929 USDT, Menge 244,54567651. Letzter Kurs 0,03999000 USDT (11.12.2026 17:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02354000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 33’779,64369597. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,10380000 USDT (11.12.2026 17:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,94700000 USDT (11.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,68400000 USDT (11.12.2026 17:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06710000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 60,51857143 USDT, Menge 0,00000000. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03601929 USDT, Menge 388,53398793. Letzter Kurs 0,03999000 USDT (11.12.2026 17:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02354000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’446,88000000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’446,88000000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’446,88000000 USDT (11.12.2026 17:56 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 56,95000000 USDT (11.12.2026 17:56 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,09600000 USDT (11.12.2026 17:56 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 445,07000000 USDT (11.12.2026 17:56 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’422,50000000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 4’803,59181866. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00882000 USDT (11.12.2026 17:56 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,75800000 USDT (11.12.2026 17:56 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00575000 USDT (11.12.2026 17:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,10380000 USDT (11.12.2026 17:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,94700000 USDT (11.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,68400000 USDT (11.12.2026 17:56 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00040090 USDT (11.12.2026 17:56 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,07003000 USDT (11.12.2026 17:56 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08820000 USDT (11.12.2026 17:56 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,85175000 USDT (11.12.2026 17:56 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00591000 USDT (11.12.2026 17:56 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00655900 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05638000 USDT (11.12.2026 17:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06710000 USDT (11.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03192857 USDT, Menge 1’416,80006186. Letzter Kurs 0,03999000 USDT (11.12.2026 17:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02354000 USDT (11.12.2026 17:56 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,09600000 USDT (11.12.2026 17:56 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’422,50000000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 9’340,37160135. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00882000 USDT (11.12.2026 17:56 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,75800000 USDT (11.12.2026 17:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,10380000 USDT (11.12.2026 17:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,94700000 USDT (11.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,68400000 USDT (11.12.2026 17:56 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00040090 USDT (11.12.2026 17:56 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,07003000 USDT (11.12.2026 17:56 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00655900 USDT (11.12.2026 17:56 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02803000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05638000 USDT (11.12.2026 17:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06710000 USDT (11.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03192857 USDT, Menge 3’091,40496439. Letzter Kurs 0,03999000 USDT (11.12.2026 17:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02354000 USDT (11.12.2026 17:56 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 18’641,79113430. Letzter Kurs 0,09600000 USDT (11.12.2026 17:56 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,10380000 USDT (11.12.2026 17:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,94700000 USDT (11.12.2026 17:56 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,68400000 USDT (11.12.2026 17:56 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00655900 USDT (11.12.2026 17:56 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02803000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06710000 USDT (11.12.2026 17:56 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,03192857 USDT, Menge 6’167,10352957. Letzter Kurs 0,03999000 USDT (11.12.2026 17:56 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:26 UTC, Stop 0,06172857 USDT, Menge 0,00000000. Letzter Kurs 0,06810000 USDT (11.12.2026 17:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02354000 USDT (11.12.2026 17:56 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78000000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’446,88000000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78000000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’446,88000000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78000000 USDT (11.12.2026 17:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 46’992,18000000 USDT (11.12.2026 17:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’446,88000000 USDT (11.12.2026 17:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 59,17000000 USDT (11.12.2026 17:56 UTC).

## Letzte 15 Trades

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
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,01965857 USDT aus 3 × ATR (0,00052357), Menge 415,54323718, Einsatz 9,47 USDT, geplantes Verlustrisiko 1,32 USDT, Einstiegsgebühr 0,01 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03601929 USDT aus 3 × ATR (0,00136357), Menge 233,93541265, Einsatz 9,38 USDT, geplantes Verlustrisiko 0,97 USDT, Einstiegsgebühr 0,01 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03601929 USDT aus 3 × ATR (0,00136357), Menge 244,54567651, Einsatz 9,81 USDT, geplantes Verlustrisiko 1,02 USDT, Einstiegsgebühr 0,01 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03601929 USDT aus 3 × ATR (0,00136357), Menge 388,53398793, Einsatz 15,58 USDT, geplantes Verlustrisiko 1,62 USDT, Einstiegsgebühr 0,02 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03192857 USDT aus 3 × ATR (0,00136357), Menge 1’416,80006186, Einsatz 56,83 USDT, geplantes Verlustrisiko 11,69 USDT, Einstiegsgebühr 0,06 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03192857 USDT aus 3 × ATR (0,00136357), Menge 3’091,40496439, Einsatz 124,00 USDT, geplantes Verlustrisiko 25,51 USDT, Einstiegsgebühr 0,12 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04011000, Hyperliquid-Kurs 0,03999000 USDT. Stop 0,03192857 USDT aus 3 × ATR (0,00136357), Menge 6’167,10352957, Einsatz 247,36 USDT, geplantes Verlustrisiko 50,90 USDT, Einstiegsgebühr 0,25 USDT.
- **SYRUP (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 11.12.2026 16:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06910000, Hyperliquid-Kurs 0,06912800 USDT. Stop 0,06172857 USDT aus 3 × ATR (0,00122857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04383000, Hyperliquid-Kurs 0,04377000 USDT. Stop 0,05511000 USDT aus 3 × ATR (0,00188000), Menge 62,11444367, Einsatz 2,72 USDT, geplantes Verlustrisiko 0,71 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 11.12.2026 16:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04028000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,22 USDT, nach Gebühren 0,22 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04383000, Hyperliquid-Kurs 0,04377000 USDT. Stop 0,05511000 USDT aus 3 × ATR (0,00188000), Menge 164,99464130, Einsatz 7,23 USDT, geplantes Verlustrisiko 1,88 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 11.12.2026 16:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04028000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,59 USDT, nach Gebühren 0,57 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-11 (UTC).

- `0x0cba95…ad5c` · Kontowert 106’279,48 USD · Monatsrendite 0,86 % · Schwankung 0,00 % · 1191 Trades in 30 Tagen
- `0x5afbef…0d42` · Kontowert 253’404,21 USD · Monatsrendite 0,53 % · Schwankung 0,00 % · 59 Trades in 30 Tagen
- `0x9cf5ba…cbaf` · Kontowert 200’912,67 USD · Monatsrendite 12,79 % · Schwankung 0,29 % · 125 Trades in 30 Tagen
- `0x42eb71…272c` · Kontowert 143’270,45 USD · Monatsrendite 0,17 % · Schwankung 0,00 % · 551 Trades in 30 Tagen
- `0x071089…9a5f` · Kontowert 129’117,93 USD · Monatsrendite 44,60 % · Schwankung 2,91 % · 44 Trades in 30 Tagen
- `0xb9a54a…81cf` · Kontowert 194’865,63 USD · Monatsrendite 36,03 % · Schwankung 2,75 % · 102 Trades in 30 Tagen
- `0x9df107…2411` · Kontowert 775’168,70 USD · Monatsrendite 45,11 % · Schwankung 3,97 % · 63 Trades in 30 Tagen
- `0xc57eeb…d63e` · Kontowert 210’260,44 USD · Monatsrendite 12,07 % · Schwankung 1,45 % · 33 Trades in 30 Tagen
- `0x8d393b…0c5a` · Kontowert 179’692,63 USD · Monatsrendite 88,61 % · Schwankung 11,97 % · 232 Trades in 30 Tagen
- `0xe5c18c…f5ca` · Kontowert 877’692,16 USD · Monatsrendite 36,81 % · Schwankung 4,97 % · 513 Trades in 30 Tagen
