# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 11.12.2026 16:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’001,87 USDT wert (0,02 %, Kursstand 11.12.2026 16:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’571,33 USDT | -4,29 % | -4,31 Pp. | 186 | 251,63 USDT | -1,22× |
| a | normal | 8’877,45 USDT | -11,23 % | -11,24 Pp. | 120 | 254,17 USDT | -3,59× |
| a | aggressiv | 8’633,45 USDT | -13,67 % | -13,68 Pp. | 79 | 293,10 USDT | -3,94× |
| b | vorsichtig | 10’014,03 USDT | 0,14 % | 0,12 Pp. | 5 | 13,68 USDT | 0,87× |
| b | normal | 10’027,68 USDT | 0,28 % | 0,26 Pp. | 5 | 27,31 USDT | 0,86× |
| b | aggressiv | 9’977,03 USDT | -0,23 % | -0,25 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’812,29 USDT | -1,88 % | 1,91 Pp. | 141 | 119,11 USDT | -2,24× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’403,69 USDT | -5,96 % | -2,17 Pp. | 115 | 156,41 USDT | -3,15× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’370,82 USDT | -6,29 % | -2,50 Pp. | 92 | 193,41 USDT | -2,22× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’002,62 USDT | 0,03 % | 3,82 Pp. | 0 | 2,76 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’005,30 USDT | 0,05 % | 3,84 Pp. | 0 | 5,53 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’982,84 USDT | -0,17 % | 3,62 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 56,98000000 USDT (11.12.2026 16:01 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 441,10000000 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 9’267,35154599. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,02709005. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00885000 USDT (11.12.2026 16:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,10180000 USDT (11.12.2026 16:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,93500000 USDT (11.12.2026 16:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,64900000 USDT (11.12.2026 16:01 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00040782 USDT, Menge 3’386’302,67613396. Letzter Kurs 0,00039880 USDT (11.12.2026 16:01 UTC).
- **CC (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06663321 USDT, Menge 15’689,16592770. Letzter Kurs 0,07091300 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 56,98000000 USDT (11.12.2026 16:01 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 441,10000000 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 17’397,22764988. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 31,96135606. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,10180000 USDT (11.12.2026 16:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,93500000 USDT (11.12.2026 16:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,64900000 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 33’779,64369597. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,18783876. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,10180000 USDT (11.12.2026 16:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,93500000 USDT (11.12.2026 16:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,64900000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’440,53000000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’440,53000000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’440,53000000 USDT (11.12.2026 16:01 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 56,98000000 USDT (11.12.2026 16:01 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,07800000 USDT (11.12.2026 16:01 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 441,10000000 USDT (11.12.2026 16:01 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’294,50000000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 4’803,59181866. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 8,85366229. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00885000 USDT (11.12.2026 16:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 62,11444367. Letzter Kurs 0,04095000 USDT (11.12.2026 16:01 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,75000000 USDT (11.12.2026 16:01 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00585000 USDT (11.12.2026 16:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,10180000 USDT (11.12.2026 16:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,93500000 USDT (11.12.2026 16:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,64900000 USDT (11.12.2026 16:01 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 1’782’715,13893056. Letzter Kurs 0,00039880 USDT (11.12.2026 16:01 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 13’042,56727421. Letzter Kurs 0,07091300 USDT (11.12.2026 16:01 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08720000 USDT (11.12.2026 16:01 UTC).
- **LIT (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,12964286 USDT, Menge 243,08879307. Letzter Kurs 1,85885000 USDT (11.12.2026 16:01 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00588000 USDT (11.12.2026 16:01 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 55’289,78696468. Letzter Kurs 0,00648200 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 13,12790387. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,07800000 USDT (11.12.2026 16:01 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’294,50000000 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 9’340,37160135. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 17,21475403. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00885000 USDT (11.12.2026 16:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 164,99464130. Letzter Kurs 0,04095000 USDT (11.12.2026 16:01 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,75000000 USDT (11.12.2026 16:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,10180000 USDT (11.12.2026 16:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,93500000 USDT (11.12.2026 16:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,64900000 USDT (11.12.2026 16:01 UTC).
- **BOME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00042104 USDT, Menge 3’428’539,39935813. Letzter Kurs 0,00039880 USDT (11.12.2026 16:01 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,06480043 USDT, Menge 7’267,87502064. Letzter Kurs 0,07091300 USDT (11.12.2026 16:01 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 986,04179432. Letzter Kurs 0,00648200 USDT (11.12.2026 16:01 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02822000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 25,16444237. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 18’641,79113430. Letzter Kurs 0,09590000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 34,35452303. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 132,90593862. Letzter Kurs 0,04095000 USDT (11.12.2026 16:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,10180000 USDT (11.12.2026 16:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,93500000 USDT (11.12.2026 16:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,64900000 USDT (11.12.2026 16:01 UTC).
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:16 UTC, Stop 0,00703357 USDT, Menge 915,72846338. Letzter Kurs 0,00648200 USDT (11.12.2026 16:01 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02822000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 16:01 UTC, Stop 61,97714286 USDT, Menge 30,98532624. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77600000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’440,53000000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77600000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’440,53000000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77600000 USDT (11.12.2026 16:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 46’702,59000000 USDT (11.12.2026 16:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’440,53000000 USDT (11.12.2026 16:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 58,36000000 USDT (11.12.2026 16:01 UTC).

## Letzte 15 Trades

- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 58,36000000, Hyperliquid-Kurs 58,32150000 USDT. Stop 61,97714286 USDT aus 3 × ATR (0,60285714), Menge 13,12790387, Einsatz 766,14 USDT, geplantes Verlustrisiko 49,07 USDT, Einstiegsgebühr 0,77 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 58,36000000, Hyperliquid-Kurs 58,32150000 USDT. Stop 61,97714286 USDT aus 3 × ATR (0,60285714), Menge 25,16444237, Einsatz 1’468,60 USDT, geplantes Verlustrisiko 94,05 USDT, Einstiegsgebühr 1,47 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 11.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 58,36000000, Hyperliquid-Kurs 58,32150000 USDT. Stop 61,97714286 USDT aus 3 × ATR (0,60285714), Menge 30,98532624, Einsatz 1’808,30 USDT, geplantes Verlustrisiko 115,81 USDT, Einstiegsgebühr 1,81 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,40150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03650000 USDT aus 3 × ATR (1,22750000), Menge 6,61150135, Einsatz 610,91 USDT, geplantes Verlustrisiko 49,75 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 11.12.2026 14:41 UTC. Stop erreicht. Kurs 85,03000000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren -48,74 USDT, nach Gebühren -49,79 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,40150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03650000 USDT aus 3 × ATR (1,22750000), Menge 12,05153228, Einsatz 1’113,58 USDT, geplantes Verlustrisiko 90,68 USDT, Einstiegsgebühr 1,00 USDT.
  - Ausstieg 11.12.2026 14:41 UTC. Stop erreicht. Kurs 85,03000000 USDT, Gebühr 0,92 USDT, Ergebnis vor Gebühren -88,84 USDT, nach Gebühren -90,76 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 54,94050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 49,21778571 USDT aus 3 × ATR (0,95378571), Menge 8,50224808, Einsatz 467,12 USDT, geplantes Verlustrisiko 49,45 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 11.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 52,17750000 USDT, Gebühr 0,40 USDT, Ergebnis vor Gebühren -23,49 USDT, nach Gebühren -24,31 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 15:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 54,94050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 49,21778571 USDT aus 3 × ATR (0,95378571), Menge 16,92618760, Einsatz 929,93 USDT, geplantes Verlustrisiko 98,45 USDT, Einstiegsgebühr 0,84 USDT.
  - Ausstieg 11.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 52,17750000 USDT, Gebühr 0,79 USDT, Ergebnis vor Gebühren -46,77 USDT, nach Gebühren -48,40 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 15:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 54,94050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 49,21778571 USDT aus 3 × ATR (0,95378571), Menge 33,59885950, Einsatz 1’845,94 USDT, geplantes Verlustrisiko 195,43 USDT, Einstiegsgebühr 1,66 USDT.
  - Ausstieg 11.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 52,17750000 USDT, Gebühr 1,58 USDT, Ergebnis vor Gebühren -92,83 USDT, nach Gebühren -96,07 USDT.
- **ME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 13:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02882000, Hyperliquid-Kurs 0,02871000 USDT. Stop 0,03123714 USDT aus 3 × ATR (0,00040286), Menge 758,19332772, Einsatz 21,85 USDT, geplantes Verlustrisiko 1,88 USDT, Einstiegsgebühr 0,02 USDT.
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 11.12.2026 13:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02882000, Hyperliquid-Kurs 0,02871000 USDT. Stop 0,03123714 USDT aus 3 × ATR (0,00040286), Menge 1’240,42863329, Einsatz 35,75 USDT, geplantes Verlustrisiko 3,07 USDT, Einstiegsgebühr 0,04 USDT.
- **MON (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 09:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00622700, Hyperliquid-Kurs 0,00623000 USDT. Stop 0,00703357 USDT aus 3 × ATR (0,00013443), Menge 55’289,78696468, Einsatz 344,29 USDT, geplantes Verlustrisiko 45,33 USDT, Einstiegsgebühr 0,34 USDT.
- **MON (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 09:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00622700, Hyperliquid-Kurs 0,00623000 USDT. Stop 0,00703357 USDT aus 3 × ATR (0,00013443), Menge 986,04179432, Einsatz 6,14 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,01 USDT.
- **MON (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 11.12.2026 09:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00622700, Hyperliquid-Kurs 0,00623000 USDT. Stop 0,00703357 USDT aus 3 × ATR (0,00013443), Menge 915,72846338, Einsatz 5,70 USDT, geplantes Verlustrisiko 0,75 USDT, Einstiegsgebühr 0,01 USDT.
- **PUMP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00239700, Hyperliquid-Kurs 0,00239500 USDT. Stop 0,00217500 USDT aus 3 × ATR (0,00003700), Menge 215’358,61032237, Einsatz 516,21 USDT, geplantes Verlustrisiko 48,79 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 11.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00233600 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren -13,14 USDT, nach Gebühren -14,16 USDT.
- **RUNE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,44200000, Hyperliquid-Kurs 0,44480000 USDT. Stop 0,47800000 USDT aus 3 × ATR (0,00600000), Menge 1’022,42905946, Einsatz 451,91 USDT, geplantes Verlustrisiko 37,75 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 11.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,44400000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren -2,04 USDT, nach Gebühren -2,95 USDT.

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
