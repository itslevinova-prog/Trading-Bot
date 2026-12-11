# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 11.12.2026 00:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’049,96 USDT wert (0,50 %, Kursstand 11.12.2026 00:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’602,31 USDT | -3,98 % | -4,48 Pp. | 180 | 234,48 USDT | -0,97× |
| a | normal | 9’010,53 USDT | -9,89 % | -10,39 Pp. | 116 | 237,01 USDT | -3,23× |
| a | aggressiv | 8’748,15 USDT | -12,52 % | -13,02 Pp. | 78 | 275,68 USDT | -3,54× |
| b | vorsichtig | 9’977,69 USDT | -0,22 % | -0,72 Pp. | 4 | 12,63 USDT | -1,48× |
| b | normal | 9’955,17 USDT | -0,45 % | -0,95 Pp. | 4 | 25,22 USDT | -1,49× |
| b | aggressiv | 9’919,12 USDT | -0,81 % | -1,31 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’764,42 USDT | -2,36 % | 0,97 Pp. | 129 | 102,57 USDT | -0,91× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’478,99 USDT | -5,21 % | -1,88 Pp. | 108 | 138,10 USDT | -1,83× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’467,79 USDT | -5,32 % | -1,99 Pp. | 89 | 176,48 USDT | -1,14× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’018,38 USDT | 0,18 % | 3,51 Pp. | 0 | 2,76 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’036,75 USDT | 0,37 % | 3,70 Pp. | 0 | 5,53 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’072,39 USDT | 0,72 % | 4,05 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09350000 USDT (11.12.2026 00:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 58,04000000 USDT (11.12.2026 00:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 441,58000000 USDT (11.12.2026 00:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09350000 USDT (11.12.2026 00:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 58,04000000 USDT (11.12.2026 00:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 441,58000000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’451,12000000 USDT (11.12.2026 00:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 62,61214286 USDT, Menge 17,84733293. Letzter Kurs 59,82000000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’451,12000000 USDT (11.12.2026 00:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 62,61214286 USDT, Menge 35,60656155. Letzter Kurs 59,82000000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’451,12000000 USDT (11.12.2026 00:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 58,04000000 USDT (11.12.2026 00:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 87,50850000 USDT (11.12.2026 00:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,32300000 USDT (11.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 50,28800000 USDT (11.12.2026 00:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 441,58000000 USDT (11.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 25’789,50000000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **xyz:NOW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 78,74592857 USDT, Menge 16,81370134. Letzter Kurs 79,59900000 USDT (11.12.2026 00:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 87,50850000 USDT (11.12.2026 00:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,32300000 USDT (11.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 50,28800000 USDT (11.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 25’789,50000000 USDT (11.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 50,28800000 USDT (11.12.2026 00:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,73700000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’451,12000000 USDT (11.12.2026 00:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 59,82000000 USDT (11.12.2026 00:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,73700000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’451,12000000 USDT (11.12.2026 00:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 59,82000000 USDT (11.12.2026 00:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,73700000 USDT (11.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 46’927,13000000 USDT (11.12.2026 00:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’451,12000000 USDT (11.12.2026 00:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 59,82000000 USDT (11.12.2026 00:36 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 48’481,72142857 USDT aus 3 × ATR (509,10714286), Menge 0,03074528, Einsatz 1’443,63 USDT, geplantes Verlustrisiko 49,89 USDT, Einstiegsgebühr 1,44 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’499,58500000 USDT aus 3 × ATR (16,08500000), Menge 0,97420233, Einsatz 1’413,89 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 1,41 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 62,61214286 USDT aus 3 × ATR (0,89071429), Menge 17,84733293, Einsatz 1’069,77 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 1,07 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 48’481,72142857 USDT aus 3 × ATR (509,10714286), Menge 0,06135636, Einsatz 2’880,95 USDT, geplantes Verlustrisiko 99,57 USDT, Einstiegsgebühr 2,88 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’499,58500000 USDT aus 3 × ATR (16,08500000), Menge 1,94387097, Einsatz 2’821,20 USDT, geplantes Verlustrisiko 99,54 USDT, Einstiegsgebühr 2,82 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 62,61214286 USDT aus 3 × ATR (0,89071429), Menge 35,60656155, Einsatz 2’134,26 USDT, geplantes Verlustrisiko 99,51 USDT, Einstiegsgebühr 2,13 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 48’481,72142857 USDT aus 3 × ATR (509,10714286), Menge 0,12232389, Einsatz 5’743,64 USDT, geplantes Verlustrisiko 198,50 USDT, Einstiegsgebühr 5,74 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’499,58500000 USDT aus 3 × ATR (16,08500000), Menge 2,87428824, Einsatz 4’171,54 USDT, geplantes Verlustrisiko 147,18 USDT, Einstiegsgebühr 4,17 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 50’009,04285714 USDT aus 3 × ATR (509,10714286), Menge 0,01589315, Einsatz 746,25 USDT, geplantes Verlustrisiko 50,09 USDT, Einstiegsgebühr 0,75 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’547,84000000 USDT aus 3 × ATR (16,08500000), Menge 0,50332256, Einsatz 730,49 USDT, geplantes Verlustrisiko 50,09 USDT, Einstiegsgebühr 0,73 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 65,28428571 USDT aus 3 × ATR (0,89071429), Menge 9,15649810, Einsatz 548,84 USDT, geplantes Verlustrisiko 50,08 USDT, Einstiegsgebühr 0,55 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 50’009,04285714 USDT aus 3 × ATR (509,10714286), Menge 0,03184274, Einsatz 1’495,16 USDT, geplantes Verlustrisiko 100,36 USDT, Einstiegsgebühr 1,50 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 1’451,33000000, Hyperliquid-Kurs 1’450,55000000 USDT. Stop 1’547,84000000 USDT aus 3 × ATR (16,08500000), Menge 1,00835747, Einsatz 1’463,46 USDT, geplantes Verlustrisiko 100,34 USDT, Einstiegsgebühr 1,46 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 65,28428571 USDT aus 3 × ATR (0,89071429), Menge 18,34280958, Einsatz 1’099,47 USDT, geplantes Verlustrisiko 100,33 USDT, Einstiegsgebühr 1,10 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 11.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x071089…9a5f`, `0x42eb71…272c`, `0xc57eeb…d63e`). Beim Folgecheck: Binance-Kurs 46’954,40000000, Hyperliquid-Kurs 46’929,50000000 USDT. Stop 50’009,04285714 USDT aus 3 × ATR (509,10714286), Menge 0,06391124, Einsatz 3’000,91 USDT, geplantes Verlustrisiko 201,42 USDT, Einstiegsgebühr 3,00 USDT.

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
