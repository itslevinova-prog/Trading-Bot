# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 14:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’815,12 USDT wert (8,15 %, Kursstand 09.12.2026 14:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’935,92 USDT | -0,64 % | -8,79 Pp. | 67 | 122,38 USDT | -0,36× |
| a | normal | 9’604,95 USDT | -3,95 % | -12,10 Pp. | 36 | 131,11 USDT | -2,11× |
| a | aggressiv | 9’599,72 USDT | -4,00 % | -12,15 Pp. | 26 | 157,65 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -8,37 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,58 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,90 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’908,59 USDT | -0,91 % | -4,95 Pp. | 6 | 16,60 USDT | -6,72× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’870,77 USDT | -1,29 % | -5,32 Pp. | 6 | 20,77 USDT | -7,86× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’798,01 USDT | -2,02 % | -6,05 Pp. | 1 | 13,61 USDT | -19,22× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’962,21 USDT | -0,38 % | -4,41 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’924,42 USDT | -0,76 % | -4,79 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’848,84 USDT | -1,51 % | -5,54 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 50,87900000 USDT (09.12.2026 14:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 131,31000000 USDT (09.12.2026 14:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 131,26500000 USDT (09.12.2026 14:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10610000 USDT (09.12.2026 14:51 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 117,90500000 USDT (09.12.2026 14:51 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 134,10500000 USDT (09.12.2026 14:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 16,01550000 USDT (09.12.2026 14:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 252,16500000 USDT (09.12.2026 14:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,96000000 USDT (09.12.2026 14:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 94,84850000 USDT (09.12.2026 14:51 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 465,43000000 USDT (09.12.2026 14:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:36 UTC, Stop 345,43357143 USDT, Menge 1,10010270. Letzter Kurs 363,66500000 USDT (09.12.2026 14:51 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 565,63500000 USDT (09.12.2026 14:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16990000 USDT (09.12.2026 14:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 6,82598571 USDT, Menge 62,46186874. Letzter Kurs 7,00620000 USDT (09.12.2026 14:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 131,31000000 USDT (09.12.2026 14:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 131,26500000 USDT (09.12.2026 14:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10610000 USDT (09.12.2026 14:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 252,16500000 USDT (09.12.2026 14:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,96000000 USDT (09.12.2026 14:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 94,84850000 USDT (09.12.2026 14:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16990000 USDT (09.12.2026 14:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 6,82598571 USDT, Menge 141,53042172. Letzter Kurs 7,00620000 USDT (09.12.2026 14:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 131,31000000 USDT (09.12.2026 14:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16990000 USDT (09.12.2026 14:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,08156697. Letzter Kurs 26’775,50000000 USDT (09.12.2026 14:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 131,26500000 USDT (09.12.2026 14:51 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,39685000 USDT (09.12.2026 14:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 252,16500000 USDT (09.12.2026 14:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,96000000 USDT (09.12.2026 14:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:56 UTC, Stop 36,42335714 USDT, Menge 12,27203513. Letzter Kurs 34,10300000 USDT (09.12.2026 14:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 94,84850000 USDT (09.12.2026 14:51 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 465,43000000 USDT (09.12.2026 14:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:36 UTC, Stop 327,80214286 USDT, Menge 1,38394536. Letzter Kurs 363,66500000 USDT (09.12.2026 14:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 420,58000000 USDT (09.12.2026 14:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 50,87900000 USDT (09.12.2026 14:51 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 565,63500000 USDT (09.12.2026 14:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16990000 USDT (09.12.2026 14:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,16311702. Letzter Kurs 26’775,50000000 USDT (09.12.2026 14:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 131,26500000 USDT (09.12.2026 14:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 94,84850000 USDT (09.12.2026 14:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 14:36 UTC, Stop 327,80214286 USDT, Menge 2,75172698. Letzter Kurs 363,66500000 USDT (09.12.2026 14:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 420,58000000 USDT (09.12.2026 14:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 50,87900000 USDT (09.12.2026 14:51 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 565,63500000 USDT (09.12.2026 14:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16990000 USDT (09.12.2026 14:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 6,64577143 USDT, Menge 3,32151020. Letzter Kurs 7,00620000 USDT (09.12.2026 14:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,28176649. Letzter Kurs 26’775,50000000 USDT (09.12.2026 14:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16990000 USDT (09.12.2026 14:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,79500000 USDT (09.12.2026 14:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,79500000 USDT (09.12.2026 14:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,79500000 USDT (09.12.2026 14:51 UTC).

## Letzte 15 Trades

- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 08.12.2026 11:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xd1df0d…b413`). Beim Folgecheck: Binance-Kurs 0,79900000, Hyperliquid-Kurs 0,79841500 USDT. Stop 0,82077143 USDT aus 3 × ATR (0,00725714), Menge 2’140,21160796, Einsatz 1’710,03 USDT, geplantes Verlustrisiko 50,06 USDT, Einstiegsgebühr 1,71 USDT.
  - Ausstieg 09.12.2026 14:51 UTC. Stop erreicht. Kurs 0,82760000 USDT, Gebühr 1,77 USDT, Ergebnis vor Gebühren -61,21 USDT, nach Gebühren -64,69 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 08.12.2026 11:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xd1df0d…b413`). Beim Folgecheck: Binance-Kurs 0,79900000, Hyperliquid-Kurs 0,79841500 USDT. Stop 0,82077143 USDT aus 3 × ATR (0,00725714), Menge 4’242,03215708, Einsatz 3’389,38 USDT, geplantes Verlustrisiko 99,23 USDT, Einstiegsgebühr 3,39 USDT.
  - Ausstieg 09.12.2026 14:51 UTC. Stop erreicht. Kurs 0,82760000 USDT, Gebühr 3,51 USDT, Ergebnis vor Gebühren -121,32 USDT, nach Gebühren -128,22 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 08.12.2026 11:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xd1df0d…b413`). Beim Folgecheck: Binance-Kurs 0,79900000, Hyperliquid-Kurs 0,79841500 USDT. Stop 0,82077143 USDT aus 3 × ATR (0,00725714), Menge 4’594,62657741, Einsatz 3’671,11 USDT, geplantes Verlustrisiko 107,47 USDT, Einstiegsgebühr 3,67 USDT.
  - Ausstieg 09.12.2026 14:51 UTC. Stop erreicht. Kurs 0,82760000 USDT, Gebühr 3,80 USDT, Ergebnis vor Gebühren -131,41 USDT, nach Gebühren -138,88 USDT.
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 12:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 85,98000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 92,58471429 USDT aus 3 × ATR (1,10078571), Menge 7,39052140, Einsatz 635,44 USDT, geplantes Verlustrisiko 50,00 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 09.12.2026 14:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 89,00700000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren -22,37 USDT, nach Gebühren -23,54 USDT.
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 12:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 85,98000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 92,58471429 USDT aus 3 × ATR (1,10078571), Menge 14,78104281, Einsatz 1’270,87 USDT, geplantes Verlustrisiko 100,00 USDT, Einstiegsgebühr 1,14 USDT.
  - Ausstieg 09.12.2026 14:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 89,00700000 USDT, Gebühr 1,18 USDT, Ergebnis vor Gebühren -44,74 USDT, nach Gebühren -47,07 USDT.
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 12:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 85,98000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 92,58471429 USDT aus 3 × ATR (1,10078571), Menge 29,56208561, Einsatz 2’541,75 USDT, geplantes Verlustrisiko 200,00 USDT, Einstiegsgebühr 2,29 USDT.
  - Ausstieg 09.12.2026 14:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 89,00700000 USDT, Gebühr 2,37 USDT, Ergebnis vor Gebühren -89,48 USDT, nach Gebühren -94,14 USDT.
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,17632857 USDT aus 3 × ATR (0,00214286), Menge 7’334,20612563, Einsatz 1’246,08 USDT, geplantes Verlustrisiko 49,69 USDT, Einstiegsgebühr 1,25 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,00620000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,82598571 USDT aus 3 × ATR (0,06007143), Menge 62,46186874, Einsatz 437,62 USDT, geplantes Verlustrisiko 12,03 USDT, Einstiegsgebühr 0,39 USDT.
- **MET (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,17632857 USDT aus 3 × ATR (0,00214286), Menge 14’182,33697115, Einsatz 2’409,58 USDT, geplantes Verlustrisiko 96,08 USDT, Einstiegsgebühr 2,41 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,00620000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,82598571 USDT aus 3 × ATR (0,06007143), Menge 141,53042172, Einsatz 991,59 USDT, geplantes Verlustrisiko 27,27 USDT, Einstiegsgebühr 0,89 USDT.
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,17632857 USDT aus 3 × ATR (0,00214286), Menge 20’526,86600803, Einsatz 3’487,51 USDT, geplantes Verlustrisiko 139,07 USDT, Einstiegsgebühr 3,49 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,18275714 USDT aus 3 × ATR (0,00214286), Menge 3’745,56936706, Einsatz 636,37 USDT, geplantes Verlustrisiko 49,48 USDT, Einstiegsgebühr 0,64 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,18275714 USDT aus 3 × ATR (0,00214286), Menge 7’473,28763382, Einsatz 1’269,71 USDT, geplantes Verlustrisiko 98,72 USDT, Einstiegsgebühr 1,27 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,00620000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,64577143 USDT aus 3 × ATR (0,06007143), Menge 3,32151020, Einsatz 23,27 USDT, geplantes Verlustrisiko 1,24 USDT, Einstiegsgebühr 0,02 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,18275714 USDT aus 3 × ATR (0,00214286), Menge 13’264,07746752, Einsatz 2’253,57 USDT, geplantes Verlustrisiko 175,22 USDT, Einstiegsgebühr 2,25 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-09 (UTC).

- `0x31aba2…0a80` · Kontowert 2’031’675,61 USD · Monatsrendite 1,66 % · Schwankung 0,00 % · 33 Trades in 30 Tagen
- `0x6b8792…9898` · Kontowert 225’693,46 USD · Monatsrendite 0,61 % · Schwankung 0,00 % · 1711 Trades in 30 Tagen
- `0x8717fc…6a97` · Kontowert 623’542,14 USD · Monatsrendite 0,60 % · Schwankung 0,00 % · 438 Trades in 30 Tagen
- `0xbdc24f…20e9` · Kontowert 190’215,46 USD · Monatsrendite 0,41 % · Schwankung 0,00 % · 50 Trades in 30 Tagen
- `0xcbcfb5…53fc` · Kontowert 101’682,46 USD · Monatsrendite 17,72 % · Schwankung 1,32 % · 330 Trades in 30 Tagen
- `0x2d7db2…6730` · Kontowert 127’069,75 USD · Monatsrendite 25,66 % · Schwankung 6,40 % · 1821 Trades in 30 Tagen
- `0x18f857…b1df` · Kontowert 473’632,17 USD · Monatsrendite 1,11 % · Schwankung 0,28 % · 73 Trades in 30 Tagen
- `0xc6d0ee…4dd7` · Kontowert 275’791,26 USD · Monatsrendite 5,26 % · Schwankung 1,37 % · 69 Trades in 30 Tagen
- `0x6f264c…fa15` · Kontowert 113’040,79 USD · Monatsrendite 13,07 % · Schwankung 3,41 % · 77 Trades in 30 Tagen
- `0xce7b21…9499` · Kontowert 471’469,78 USD · Monatsrendite 10,84 % · Schwankung 2,92 % · 30 Trades in 30 Tagen
