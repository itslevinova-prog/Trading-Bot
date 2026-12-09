# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 14:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’637,00 USDT wert (6,37 %, Kursstand 09.12.2026 14:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’952,90 USDT | -0,47 % | -6,84 Pp. | 64 | 118,19 USDT | 0,35× |
| a | normal | 9’623,77 USDT | -3,76 % | -10,13 Pp. | 35 | 124,30 USDT | -1,18× |
| a | aggressiv | 9’655,81 USDT | -3,44 % | -9,81 Pp. | 25 | 150,36 USDT | -0,61× |
| b | vorsichtig | 9’987,21 USDT | -0,13 % | -6,50 Pp. | 3 | 7,51 USDT | 5,61× |
| b | normal | 9’974,15 USDT | -0,26 % | -6,63 Pp. | 3 | 15,01 USDT | 5,57× |
| b | aggressiv | 9’957,68 USDT | -0,42 % | -6,79 Pp. | 3 | 29,66 USDT | 5,48× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’917,63 USDT | -0,82 % | -3,14 Pp. | 3 | 12,74 USDT | 0,43× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’869,89 USDT | -1,30 % | -3,62 Pp. | 3 | 13,09 USDT | 3,05× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’787,62 USDT | -2,12 % | -4,44 Pp. | 0 | 8,99 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’974,88 USDT | -0,25 % | -2,57 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’949,77 USDT | -0,50 % | -2,82 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’899,54 USDT | -1,00 % | -3,32 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 49,69400000 USDT (09.12.2026 14:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 2’140,21160796. Letzter Kurs 0,81080000 USDT (09.12.2026 14:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 131,92000000 USDT (09.12.2026 14:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 131,68000000 USDT (09.12.2026 14:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10610000 USDT (09.12.2026 14:31 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 03:36 UTC, Stop 40,55607143 USDT, Menge 11,27161461. Letzter Kurs 40,51100000 USDT (09.12.2026 14:31 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 115,60500000 USDT (09.12.2026 14:31 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 132,78500000 USDT (09.12.2026 14:31 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 16,46250000 USDT (09.12.2026 14:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 248,22000000 USDT (09.12.2026 14:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,98000000 USDT (09.12.2026 14:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:56 UTC, Stop 34,42492857 USDT, Menge 0,00000000. Letzter Kurs 33,58400000 USDT (09.12.2026 14:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 95,27050000 USDT (09.12.2026 14:31 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 458,42500000 USDT (09.12.2026 14:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’242,03215708. Letzter Kurs 0,81080000 USDT (09.12.2026 14:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 131,92000000 USDT (09.12.2026 14:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 131,68000000 USDT (09.12.2026 14:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10610000 USDT (09.12.2026 14:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 248,22000000 USDT (09.12.2026 14:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,98000000 USDT (09.12.2026 14:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 95,27050000 USDT (09.12.2026 14:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’594,62657741. Letzter Kurs 0,81080000 USDT (09.12.2026 14:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 131,92000000 USDT (09.12.2026 14:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 1’517,76863711. Letzter Kurs 0,78200000 USDT (09.12.2026 14:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 3’024,74304970. Letzter Kurs 0,78200000 USDT (09.12.2026 14:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 5’629,47571584. Letzter Kurs 0,78200000 USDT (09.12.2026 14:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 7,39052140. Letzter Kurs 90,26300000 USDT (09.12.2026 14:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,08156697. Letzter Kurs 26’697,00000000 USDT (09.12.2026 14:31 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 93,89179883. Letzter Kurs 7,76095000 USDT (09.12.2026 14:31 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 3,51055745. Letzter Kurs 210,75500000 USDT (09.12.2026 14:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 131,68000000 USDT (09.12.2026 14:31 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,38290000 USDT (09.12.2026 14:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,22000000 USDT (09.12.2026 14:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,98000000 USDT (09.12.2026 14:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:56 UTC, Stop 36,42335714 USDT, Menge 12,27203513. Letzter Kurs 33,58400000 USDT (09.12.2026 14:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 95,27050000 USDT (09.12.2026 14:31 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 458,42500000 USDT (09.12.2026 14:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 14,78104281. Letzter Kurs 90,26300000 USDT (09.12.2026 14:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,16311702. Letzter Kurs 26’697,00000000 USDT (09.12.2026 14:31 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 187,39738814. Letzter Kurs 7,76095000 USDT (09.12.2026 14:31 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 7,00152516. Letzter Kurs 210,75500000 USDT (09.12.2026 14:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 131,68000000 USDT (09.12.2026 14:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 95,27050000 USDT (09.12.2026 14:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 29,56208561. Letzter Kurs 90,26300000 USDT (09.12.2026 14:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,28176649. Letzter Kurs 26’697,00000000 USDT (09.12.2026 14:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78200000 USDT (09.12.2026 14:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78200000 USDT (09.12.2026 14:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78200000 USDT (09.12.2026 14:31 UTC).

## Letzte 15 Trades

- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 10:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 362,58000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 385,85785714 USDT aus 3 × ATR (7,75928571), Menge 1,80409254, Einsatz 654,13 USDT, geplantes Verlustrisiko 43,21 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 09.12.2026 14:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 361,74500000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 1,51 USDT, nach Gebühren 0,33 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 10:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 30,75450000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,85921429 USDT aus 3 × ATR (0,70157143), Menge 0,00334904, Einsatz 0,10 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 14:31 UTC. Stop erreicht. Kurs 33,62100000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 14:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 458,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 468,40428571 USDT aus 3 × ATR (3,32642857), Menge 1,32396415, Einsatz 606,94 USDT, geplantes Verlustrisiko 14,32 USDT, Einstiegsgebühr 0,55 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 14:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 458,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 478,38357143 USDT aus 3 × ATR (3,32642857), Menge 1,78029110, Einsatz 816,13 USDT, geplantes Verlustrisiko 37,03 USDT, Einstiegsgebühr 0,73 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 14:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 462,14000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 442,18142857 USDT aus 3 × ATR (3,32642857), Menge 1,99467261, Einsatz 921,82 USDT, geplantes Verlustrisiko 41,43 USDT, Einstiegsgebühr 0,83 USDT.
  - Ausstieg 09.12.2026 14:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 459,65000000 USDT, Gebühr 0,83 USDT, Ergebnis vor Gebühren -4,97 USDT, nach Gebühren -6,62 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 14:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 462,14000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 442,18142857 USDT aus 3 × ATR (3,32642857), Menge 0,00568402, Einsatz 2,63 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 14:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 459,65000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,40150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 88,71900000 USDT aus 3 × ATR (1,22750000), Menge 0,03353177, Einsatz 3,10 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,40150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 88,71900000 USDT aus 3 × ATR (1,22750000), Menge 0,15785943, Einsatz 14,59 USDT, geplantes Verlustrisiko 0,61 USDT, Einstiegsgebühr 0,01 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,40150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03650000 USDT aus 3 × ATR (1,22750000), Menge 6,61150135, Einsatz 610,91 USDT, geplantes Verlustrisiko 49,75 USDT, Einstiegsgebühr 0,55 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,40150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03650000 USDT aus 3 × ATR (1,22750000), Menge 12,05153228, Einsatz 1’113,58 USDT, geplantes Verlustrisiko 90,68 USDT, Einstiegsgebühr 1,00 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,53250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 96,18607143 USDT aus 3 × ATR (1,21785714), Menge 0,01481364, Einsatz 1,37 USDT, geplantes Verlustrisiko 0,06 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 14:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,32850000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,53250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 96,18607143 USDT aus 3 × ATR (1,21785714), Menge 0,07176510, Einsatz 6,64 USDT, geplantes Verlustrisiko 0,27 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 14:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,32850000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,00 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,53250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 99,83964286 USDT aus 3 × ATR (1,21785714), Menge 6,65921516, Einsatz 616,19 USDT, geplantes Verlustrisiko 49,81 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 09.12.2026 14:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,32850000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren 1,36 USDT, nach Gebühren 0,25 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 92,53250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 99,83964286 USDT aus 3 × ATR (1,21785714), Menge 12,44127119, Einsatz 1’151,22 USDT, geplantes Verlustrisiko 93,06 USDT, Einstiegsgebühr 1,04 USDT.
  - Ausstieg 09.12.2026 14:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,32850000 USDT, Gebühr 1,03 USDT, Ergebnis vor Gebühren 2,54 USDT, nach Gebühren 0,47 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 32,42650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 34,42492857 USDT aus 3 × ATR (0,66614286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.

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
