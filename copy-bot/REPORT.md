# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 14:41 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’727,65 USDT wert (7,28 %, Kursstand 09.12.2026 14:41 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’917,54 USDT | -0,82 % | -8,10 Pp. | 66 | 118,96 USDT | 0,18× |
| a | normal | 9’597,65 USDT | -4,02 % | -11,30 Pp. | 35 | 124,30 USDT | -1,18× |
| a | aggressiv | 9’593,73 USDT | -4,06 % | -11,34 Pp. | 25 | 150,36 USDT | -0,61× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,49 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,71 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,03 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’908,78 USDT | -0,91 % | -4,10 Pp. | 5 | 15,36 USDT | -4,48× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’852,80 USDT | -1,47 % | -4,66 Pp. | 5 | 18,25 USDT | -5,08× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’800,50 USDT | -1,99 % | -5,18 Pp. | 0 | 8,99 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’970,01 USDT | -0,30 % | -3,49 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’940,02 USDT | -0,60 % | -3,79 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’880,04 USDT | -1,20 % | -4,39 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 50,43200000 USDT (09.12.2026 14:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 2’140,21160796. Letzter Kurs 0,81580000 USDT (09.12.2026 14:41 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,76000000 USDT (09.12.2026 14:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,70500000 USDT (09.12.2026 14:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10580000 USDT (09.12.2026 14:41 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 117,87500000 USDT (09.12.2026 14:41 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 132,99500000 USDT (09.12.2026 14:41 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 16,13650000 USDT (09.12.2026 14:41 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 249,69500000 USDT (09.12.2026 14:41 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,31000000 USDT (09.12.2026 14:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 95,32200000 USDT (09.12.2026 14:41 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 461,55500000 USDT (09.12.2026 14:41 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:36 UTC, Stop 345,43357143 USDT, Menge 1,10010270. Letzter Kurs 357,73500000 USDT (09.12.2026 14:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’242,03215708. Letzter Kurs 0,81580000 USDT (09.12.2026 14:41 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,76000000 USDT (09.12.2026 14:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,70500000 USDT (09.12.2026 14:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10580000 USDT (09.12.2026 14:41 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 249,69500000 USDT (09.12.2026 14:41 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,31000000 USDT (09.12.2026 14:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 95,32200000 USDT (09.12.2026 14:41 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’594,62657741. Letzter Kurs 0,81580000 USDT (09.12.2026 14:41 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,76000000 USDT (09.12.2026 14:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 7,39052140. Letzter Kurs 89,42200000 USDT (09.12.2026 14:41 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,08156697. Letzter Kurs 26’739,50000000 USDT (09.12.2026 14:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 132,70500000 USDT (09.12.2026 14:41 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,39855000 USDT (09.12.2026 14:41 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,69500000 USDT (09.12.2026 14:41 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,31000000 USDT (09.12.2026 14:41 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:56 UTC, Stop 36,42335714 USDT, Menge 12,27203513. Letzter Kurs 34,26200000 USDT (09.12.2026 14:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 95,32200000 USDT (09.12.2026 14:41 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 461,55500000 USDT (09.12.2026 14:41 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:36 UTC, Stop 327,80214286 USDT, Menge 1,38394536. Letzter Kurs 357,73500000 USDT (09.12.2026 14:41 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 423,60500000 USDT (09.12.2026 14:41 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 50,43200000 USDT (09.12.2026 14:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 14,78104281. Letzter Kurs 89,42200000 USDT (09.12.2026 14:41 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,16311702. Letzter Kurs 26’739,50000000 USDT (09.12.2026 14:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 132,70500000 USDT (09.12.2026 14:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 95,32200000 USDT (09.12.2026 14:41 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 14:36 UTC, Stop 327,80214286 USDT, Menge 2,75172698. Letzter Kurs 357,73500000 USDT (09.12.2026 14:41 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 423,60500000 USDT (09.12.2026 14:41 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 50,43200000 USDT (09.12.2026 14:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 29,56208561. Letzter Kurs 89,42200000 USDT (09.12.2026 14:41 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,28176649. Letzter Kurs 26’739,50000000 USDT (09.12.2026 14:41 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78700000 USDT (09.12.2026 14:41 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78700000 USDT (09.12.2026 14:41 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78700000 USDT (09.12.2026 14:41 UTC).

## Letzte 15 Trades

- **GRAM (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 09.12.2026 00:21 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75500000, Hyperliquid-Kurs 0,75410500 USDT. Stop 0,78628571 USDT aus 3 × ATR (0,01042857), Menge 1’517,76863711, Einsatz 1’145,92 USDT, geplantes Verlustrisiko 49,82 USDT, Einstiegsgebühr 1,15 USDT.
  - Ausstieg 09.12.2026 14:41 UTC. Stop erreicht. Kurs 0,78700000 USDT, Gebühr 1,19 USDT, Ergebnis vor Gebühren -48,57 USDT, nach Gebühren -50,91 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 09.12.2026 00:21 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75500000, Hyperliquid-Kurs 0,75410500 USDT. Stop 0,78628571 USDT aus 3 × ATR (0,01042857), Menge 3’024,74304970, Einsatz 2’283,68 USDT, geplantes Verlustrisiko 99,29 USDT, Einstiegsgebühr 2,28 USDT.
  - Ausstieg 09.12.2026 14:41 UTC. Stop erreicht. Kurs 0,78700000 USDT, Gebühr 2,38 USDT, Ergebnis vor Gebühren -96,79 USDT, nach Gebühren -101,46 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 09.12.2026 00:21 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75500000, Hyperliquid-Kurs 0,75410500 USDT. Stop 0,78628571 USDT aus 3 × ATR (0,01042857), Menge 5’629,47571584, Einsatz 4’250,25 USDT, geplantes Verlustrisiko 184,80 USDT, Einstiegsgebühr 4,25 USDT.
  - Ausstieg 09.12.2026 14:41 UTC. Stop erreicht. Kurs 0,78700000 USDT, Gebühr 4,43 USDT, Ergebnis vor Gebühren -180,14 USDT, nach Gebühren -188,82 USDT.
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41130000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,92892857 USDT aus 3 × ATR (0,08627143), Menge 93,89179883, Einsatz 695,86 USDT, geplantes Verlustrisiko 49,90 USDT, Einstiegsgebühr 0,63 USDT.
  - Ausstieg 09.12.2026 14:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,82515000 USDT, Gebühr 0,66 USDT, Ergebnis vor Gebühren -38,86 USDT, nach Gebühren -40,14 USDT.
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41130000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,92892857 USDT aus 3 × ATR (0,08627143), Menge 187,39738814, Einsatz 1’388,86 USDT, geplantes Verlustrisiko 99,59 USDT, Einstiegsgebühr 1,25 USDT.
  - Ausstieg 09.12.2026 14:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,82515000 USDT, Gebühr 1,32 USDT, Ergebnis vor Gebühren -77,55 USDT, nach Gebühren -80,12 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 14:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 423,60500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 446,71357143 USDT aus 3 × ATR (3,85142857), Menge 2,07384926, Einsatz 878,49 USDT, geplantes Verlustrisiko 49,55 USDT, Einstiegsgebühr 0,79 USDT.
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 14:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,43200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 53,97028571 USDT aus 3 × ATR (0,58971429), Menge 1,15551416, Einsatz 58,27 USDT, geplantes Verlustrisiko 4,20 USDT, Einstiegsgebühr 0,05 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 14:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 423,60500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 446,71357143 USDT aus 3 × ATR (3,85142857), Menge 4,12458887, Einsatz 1’747,20 USDT, geplantes Verlustrisiko 98,54 USDT, Einstiegsgebühr 1,57 USDT.
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 14:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,43200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 53,97028571 USDT aus 3 × ATR (0,58971429), Menge 0,76086804, Einsatz 38,37 USDT, geplantes Verlustrisiko 2,76 USDT, Einstiegsgebühr 0,03 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 03:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 39,27850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 40,55607143 USDT aus 3 × ATR (0,42585714), Menge 11,27161461, Einsatz 442,73 USDT, geplantes Verlustrisiko 15,21 USDT, Einstiegsgebühr 0,40 USDT.
  - Ausstieg 09.12.2026 14:36 UTC. Stop erreicht. Kurs 40,89950000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren -18,27 USDT, nach Gebühren -19,08 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 32,42650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 34,42492857 USDT aus 3 × ATR (0,66614286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 14:36 UTC. Stop erreicht. Kurs 34,43800000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 209,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 195,58642857 USDT aus 3 × ATR (2,30642857), Menge 3,51055745, Einsatz 735,20 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,66 USDT.
  - Ausstieg 09.12.2026 14:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 211,73000000 USDT, Gebühr 0,67 USDT, Ergebnis vor Gebühren 8,09 USDT, nach Gebühren 6,76 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 209,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 195,58642857 USDT aus 3 × ATR (2,30642857), Menge 7,00152516, Einsatz 1’466,29 USDT, geplantes Verlustrisiko 99,44 USDT, Einstiegsgebühr 1,32 USDT.
  - Ausstieg 09.12.2026 14:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 211,73000000 USDT, Gebühr 1,33 USDT, Ergebnis vor Gebühren 16,14 USDT, nach Gebühren 13,48 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 14:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 345,43357143 USDT aus 3 × ATR (5,87714286), Menge 1,10010270, Einsatz 399,41 USDT, geplantes Verlustrisiko 20,10 USDT, Einstiegsgebühr 0,36 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 14:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 327,80214286 USDT aus 3 × ATR (5,87714286), Menge 1,38394536, Einsatz 502,46 USDT, geplantes Verlustrisiko 49,66 USDT, Einstiegsgebühr 0,45 USDT.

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
