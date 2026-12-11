# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 11.12.2026 01:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’134,20 USDT wert (1,34 %, Kursstand 11.12.2026 01:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’592,93 USDT | -4,07 % | -5,41 Pp. | 180 | 237,95 USDT | -0,97× |
| a | normal | 9’002,12 USDT | -9,98 % | -11,32 Pp. | 116 | 243,53 USDT | -3,23× |
| a | aggressiv | 8’739,41 USDT | -12,61 % | -13,95 Pp. | 78 | 284,42 USDT | -3,54× |
| b | vorsichtig | 9’951,62 USDT | -0,48 % | -1,83 Pp. | 4 | 12,63 USDT | -1,48× |
| b | normal | 9’903,16 USDT | -0,97 % | -2,31 Pp. | 4 | 25,22 USDT | -1,49× |
| b | aggressiv | 9’840,86 USDT | -1,59 % | -2,93 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’764,28 USDT | -2,36 % | 0,16 Pp. | 129 | 104,38 USDT | -0,91× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’491,98 USDT | -5,08 % | -2,56 Pp. | 108 | 141,61 USDT | -1,83× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’470,03 USDT | -5,30 % | -2,78 Pp. | 89 | 183,40 USDT | -1,14× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’001,02 USDT | 0,01 % | 2,53 Pp. | 0 | 2,76 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’001,99 USDT | 0,02 % | 2,54 Pp. | 0 | 5,53 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’006,56 USDT | 0,07 % | 2,58 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 58,67000000 USDT (11.12.2026 01:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 444,37000000 USDT (11.12.2026 01:11 UTC).
- **AR (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,89657143 USDT, Menge 628,90821033. Letzter Kurs 1,96900000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 9’267,35154599. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,02709005. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **LIT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,86264286 USDT, Menge 374,32636389. Letzter Kurs 1,98905000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 58,67000000 USDT (11.12.2026 01:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 444,37000000 USDT (11.12.2026 01:11 UTC).
- **AR (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,89657143 USDT, Menge 1’180,77656564. Letzter Kurs 1,96900000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 17’397,22764988. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 31,96135606. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **LIT (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,86264286 USDT, Menge 702,56887326. Letzter Kurs 1,98905000 USDT (11.12.2026 01:11 UTC).
- **AR (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 1,89657143 USDT, Menge 2’293,26830852. Letzter Kurs 1,96900000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 33’779,64369597. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,18783876. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’461,61000000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 62,61214286 USDT, Menge 17,84733293. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’461,61000000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 62,61214286 USDT, Menge 35,60656155. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’461,61000000 USDT (11.12.2026 01:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 58,67000000 USDT (11.12.2026 01:11 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 88,51650000 USDT (11.12.2026 01:11 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,67000000 USDT (11.12.2026 01:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 50,56050000 USDT (11.12.2026 01:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 444,37000000 USDT (11.12.2026 01:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 25’834,50000000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **xyz:NOW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 78,74592857 USDT, Menge 16,81370134. Letzter Kurs 79,63050000 USDT (11.12.2026 01:11 UTC).
- **AR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,82414286 USDT, Menge 328,49207638. Letzter Kurs 1,96900000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 4’803,59181866. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 8,85366229. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **LIT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,73623571 USDT, Menge 191,84310756. Letzter Kurs 1,98905000 USDT (11.12.2026 01:11 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 88,51650000 USDT (11.12.2026 01:11 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,67000000 USDT (11.12.2026 01:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 50,56050000 USDT (11.12.2026 01:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 25’834,50000000 USDT (11.12.2026 01:11 UTC).
- **AR (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,82414286 USDT, Menge 638,78060656. Letzter Kurs 1,96900000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 9’340,37160135. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 17,21475403. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **LIT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,73623571 USDT, Menge 372,99278417. Letzter Kurs 1,98905000 USDT (11.12.2026 01:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 50,56050000 USDT (11.12.2026 01:11 UTC).
- **AR (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 1,82414286 USDT, Menge 1’275,06622784. Letzter Kurs 1,96900000 USDT (11.12.2026 01:11 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 18’641,79113430. Letzter Kurs 0,09450000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 34,35452303. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **LIT (Krypto, Hyperliquid), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 1,73623571 USDT, Menge 648,31868576. Letzter Kurs 1,98905000 USDT (11.12.2026 01:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74100000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’461,61000000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74100000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’461,61000000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74100000 USDT (11.12.2026 01:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 47’320,50000000 USDT (11.12.2026 01:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’461,61000000 USDT (11.12.2026 01:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 60,03000000 USDT (11.12.2026 01:11 UTC).

## Letzte 15 Trades

- **AR (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,89657143 USDT aus 3 × ATR (0,02414286), Menge 628,90821033, Einsatz 1’238,32 USDT, geplantes Verlustrisiko 47,98 USDT, Einstiegsgebühr 1,24 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08950714 USDT aus 3 × ATR (0,00166429), Menge 9’267,35154599, Einsatz 875,76 USDT, geplantes Verlustrisiko 47,98 USDT, Einstiegsgebühr 0,88 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,03000000, Hyperliquid-Kurs 59,95450000 USDT. Stop 57,33000000 USDT aus 3 × ATR (0,90000000), Menge 17,02709005, Einsatz 1’022,14 USDT, geplantes Verlustrisiko 47,97 USDT, Einstiegsgebühr 1,02 USDT.
- **LIT (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 1,98905000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 1,86264286 USDT aus 3 × ATR (0,04213571), Menge 374,32636389, Einsatz 744,55 USDT, geplantes Verlustrisiko 47,97 USDT, Einstiegsgebühr 0,34 USDT.
- **AR (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,89657143 USDT aus 3 × ATR (0,02414286), Menge 1’180,77656564, Einsatz 2’324,95 USDT, geplantes Verlustrisiko 90,09 USDT, Einstiegsgebühr 2,32 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08950714 USDT aus 3 × ATR (0,00166429), Menge 17’397,22764988, Einsatz 1’644,04 USDT, geplantes Verlustrisiko 90,06 USDT, Einstiegsgebühr 1,64 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,03000000, Hyperliquid-Kurs 59,95450000 USDT. Stop 57,33000000 USDT aus 3 × ATR (0,90000000), Menge 31,96135606, Einsatz 1’918,64 USDT, geplantes Verlustrisiko 90,05 USDT, Einstiegsgebühr 1,92 USDT.
- **LIT (Krypto, Hyperliquid), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 1,98905000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 1,86264286 USDT aus 3 × ATR (0,04213571), Menge 702,56887326, Einsatz 1’397,44 USDT, geplantes Verlustrisiko 90,03 USDT, Einstiegsgebühr 0,63 USDT.
- **AR (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,89657143 USDT aus 3 × ATR (0,02414286), Menge 2’293,26830852, Einsatz 4’515,45 USDT, geplantes Verlustrisiko 174,96 USDT, Einstiegsgebühr 4,52 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08950714 USDT aus 3 × ATR (0,00166429), Menge 33’779,64369597, Einsatz 3’192,18 USDT, geplantes Verlustrisiko 174,87 USDT, Einstiegsgebühr 3,19 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,03000000, Hyperliquid-Kurs 59,95450000 USDT. Stop 57,33000000 USDT aus 3 × ATR (0,90000000), Menge 17,18783876, Einsatz 1’031,79 USDT, geplantes Verlustrisiko 48,42 USDT, Einstiegsgebühr 1,03 USDT.
- **AR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,82414286 USDT aus 3 × ATR (0,02414286), Menge 328,49207638, Einsatz 646,80 USDT, geplantes Verlustrisiko 48,83 USDT, Einstiegsgebühr 0,65 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09450000, Hyperliquid-Kurs 0,09446800 USDT. Stop 0,08451429 USDT aus 3 × ATR (0,00166429), Menge 4’803,59181866, Einsatz 453,94 USDT, geplantes Verlustrisiko 48,83 USDT, Einstiegsgebühr 0,45 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 60,03000000, Hyperliquid-Kurs 59,95450000 USDT. Stop 54,63000000 USDT aus 3 × ATR (0,90000000), Menge 8,85366229, Einsatz 531,49 USDT, geplantes Verlustrisiko 48,82 USDT, Einstiegsgebühr 0,53 USDT.
- **LIT (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 1,98905000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 1,73623571 USDT aus 3 × ATR (0,04213571), Menge 191,84310756, Einsatz 381,59 USDT, geplantes Verlustrisiko 48,82 USDT, Einstiegsgebühr 0,17 USDT.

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
