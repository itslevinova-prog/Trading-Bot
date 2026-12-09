# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 13:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’615,71 USDT wert (6,16 %, Kursstand 09.12.2026 13:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’925,56 USDT | -0,74 % | -6,90 Pp. | 59 | 114,11 USDT | 0,83× |
| a | normal | 9’655,85 USDT | -3,44 % | -9,60 Pp. | 33 | 118,46 USDT | -0,34× |
| a | aggressiv | 9’621,70 USDT | -3,78 % | -9,94 Pp. | 24 | 150,36 USDT | -0,61× |
| b | vorsichtig | 10’003,91 USDT | 0,04 % | -6,12 Pp. | 3 | 7,51 USDT | 5,61× |
| b | normal | 10’007,43 USDT | 0,07 % | -6,08 Pp. | 3 | 15,01 USDT | 5,57× |
| b | aggressiv | 10’019,60 USDT | 0,20 % | -5,96 Pp. | 3 | 29,66 USDT | 5,48× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’957,06 USDT | -0,43 % | -2,54 Pp. | 0 | 6,05 USDT | — |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’913,61 USDT | -0,86 % | -2,98 Pp. | 0 | 8,91 USDT | — |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’892,22 USDT | -1,08 % | -3,19 Pp. | 0 | 8,99 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’985,61 USDT | -0,14 % | -2,26 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’971,22 USDT | -0,29 % | -2,40 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’942,44 USDT | -0,58 % | -2,69 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 48,32700000 USDT (09.12.2026 13:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 2’140,21160796. Letzter Kurs 0,81220000 USDT (09.12.2026 13:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:46 UTC, Stop 62,11285714 USDT, Menge 26,27444236. Letzter Kurs 62,05000000 USDT (09.12.2026 13:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,51500000 USDT (09.12.2026 13:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,42500000 USDT (09.12.2026 13:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10490000 USDT (09.12.2026 13:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 03:36 UTC, Stop 40,55607143 USDT, Menge 11,27161461. Letzter Kurs 39,94650000 USDT (09.12.2026 13:16 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 116,22500000 USDT (09.12.2026 13:16 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 133,11500000 USDT (09.12.2026 13:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:01 UTC, Stop 385,85785714 USDT, Menge 1,80409254. Letzter Kurs 360,79500000 USDT (09.12.2026 13:16 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:06 UTC, Stop 32,85921429 USDT, Menge 0,00334904. Letzter Kurs 32,26900000 USDT (09.12.2026 13:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 15,60550000 USDT (09.12.2026 13:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 11:16 UTC, Stop 29,28507143 USDT, Menge 0,11546350. Letzter Kurs 32,25550000 USDT (09.12.2026 13:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’242,03215708. Letzter Kurs 0,81220000 USDT (09.12.2026 13:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:46 UTC, Stop 62,11285714 USDT, Menge 52,08018812. Letzter Kurs 62,05000000 USDT (09.12.2026 13:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,51500000 USDT (09.12.2026 13:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,42500000 USDT (09.12.2026 13:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10490000 USDT (09.12.2026 13:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’594,62657741. Letzter Kurs 0,81220000 USDT (09.12.2026 13:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:46 UTC, Stop 62,11285714 USDT, Menge 0,10011457. Letzter Kurs 62,05000000 USDT (09.12.2026 13:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,51500000 USDT (09.12.2026 13:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 1’517,76863711. Letzter Kurs 0,77100000 USDT (09.12.2026 13:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 3’024,74304970. Letzter Kurs 0,77100000 USDT (09.12.2026 13:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 5’629,47571584. Letzter Kurs 0,77100000 USDT (09.12.2026 13:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 7,39052140. Letzter Kurs 87,89200000 USDT (09.12.2026 13:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,08156697. Letzter Kurs 26’574,50000000 USDT (09.12.2026 13:16 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 93,89179883. Letzter Kurs 7,61620000 USDT (09.12.2026 13:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 84,52635714 USDT, Menge 6,67886211. Letzter Kurs 92,49450000 USDT (09.12.2026 13:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 3,51055745. Letzter Kurs 210,02500000 USDT (09.12.2026 13:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 132,42500000 USDT (09.12.2026 13:16 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,32620000 USDT (09.12.2026 13:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 14,78104281. Letzter Kurs 87,89200000 USDT (09.12.2026 13:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,16311702. Letzter Kurs 26’574,50000000 USDT (09.12.2026 13:16 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 187,39738814. Letzter Kurs 7,61620000 USDT (09.12.2026 13:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 84,52635714 USDT, Menge 13,32119198. Letzter Kurs 92,49450000 USDT (09.12.2026 13:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 7,00152516. Letzter Kurs 210,02500000 USDT (09.12.2026 13:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 132,42500000 USDT (09.12.2026 13:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 29,56208561. Letzter Kurs 87,89200000 USDT (09.12.2026 13:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,28176649. Letzter Kurs 26’574,50000000 USDT (09.12.2026 13:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77100000 USDT (09.12.2026 13:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77100000 USDT (09.12.2026 13:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77100000 USDT (09.12.2026 13:16 UTC).

## Letzte 15 Trades

- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 3,32620000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 3,17920000 USDT aus 3 × ATR (0,02450000), Menge 325,73492770, Einsatz 1’083,46 USDT, geplantes Verlustrisiko 49,79 USDT, Einstiegsgebühr 0,98 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 02:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,12670000, Hyperliquid-Kurs 0,12663500 USDT. Stop 0,13049286 USDT aus 3 × ATR (0,00126429), Menge 7,17695624, Einsatz 0,91 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 13:01 UTC. Stop erreicht. Kurs 0,13050000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,03 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 91,83350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,52635714 USDT aus 3 × ATR (1,21785714), Menge 6,67886211, Einsatz 613,34 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,55 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 209,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 195,58642857 USDT aus 3 × ATR (2,30642857), Menge 3,51055745, Einsatz 735,20 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,66 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 132,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 124,10642857 USDT aus 3 × ATR (1,32642857), Menge 6,08824772, Einsatz 804,04 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,72 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 91,83350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,52635714 USDT aus 3 × ATR (1,21785714), Menge 13,32119198, Einsatz 1’223,33 USDT, geplantes Verlustrisiko 99,45 USDT, Einstiegsgebühr 1,10 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 209,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 195,58642857 USDT aus 3 × ATR (2,30642857), Menge 7,00152516, Einsatz 1’466,29 USDT, geplantes Verlustrisiko 99,44 USDT, Einstiegsgebühr 1,32 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 132,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 124,10642857 USDT aus 3 × ATR (1,32642857), Menge 1,77825892, Einsatz 234,85 USDT, geplantes Verlustrisiko 14,56 USDT, Einstiegsgebühr 0,21 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · b/vorsichtig**
  - Einstieg 08.12.2026 07:41 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 3 verlangt (`0x00f749…fbfc`, `0x314896…f90e`, `0x4971b0…0cd0`). Beim Folgecheck: Binance-Kurs 47’584,15000000, Hyperliquid-Kurs 47’527,50000000 USDT. Stop 45’999,09142857 USDT aus 3 × ATR (528,35285714), Menge 0,02970034, Einsatz 1’413,27 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 1,41 USDT.
  - Ausstieg 09.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49’637,24000000 USDT, Gebühr 1,47 USDT, Ergebnis vor Gebühren 60,98 USDT, nach Gebühren 58,09 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · b/normal**
  - Einstieg 08.12.2026 07:41 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 3 verlangt (`0x00f749…fbfc`, `0x314896…f90e`, `0x4971b0…0cd0`). Beim Folgecheck: Binance-Kurs 47’584,15000000, Hyperliquid-Kurs 47’527,50000000 USDT. Stop 45’999,09142857 USDT aus 3 × ATR (528,35285714), Menge 0,05922802, Einsatz 2’818,32 USDT, geplantes Verlustrisiko 99,42 USDT, Einstiegsgebühr 2,82 USDT.
  - Ausstieg 09.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49’637,24000000 USDT, Gebühr 2,94 USDT, Ergebnis vor Gebühren 121,60 USDT, nach Gebühren 115,84 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · b/aggressiv**
  - Einstieg 08.12.2026 07:41 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 3 verlangt (`0x00f749…fbfc`, `0x314896…f90e`, `0x4971b0…0cd0`). Beim Folgecheck: Binance-Kurs 47’584,15000000, Hyperliquid-Kurs 47’527,50000000 USDT. Stop 45’999,09142857 USDT aus 3 × ATR (528,35285714), Menge 0,11775719, Einsatz 5’603,38 USDT, geplantes Verlustrisiko 197,67 USDT, Einstiegsgebühr 5,60 USDT.
  - Ausstieg 09.12.2026 12:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49’637,24000000 USDT, Gebühr 5,85 USDT, Ergebnis vor Gebühren 241,77 USDT, nach Gebühren 230,32 USDT.
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41130000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,92892857 USDT aus 3 × ATR (0,08627143), Menge 93,89179883, Einsatz 695,86 USDT, geplantes Verlustrisiko 49,90 USDT, Einstiegsgebühr 0,63 USDT.
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 12:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41130000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,92892857 USDT aus 3 × ATR (0,08627143), Menge 187,39738814, Einsatz 1’388,86 USDT, geplantes Verlustrisiko 99,59 USDT, Einstiegsgebühr 1,25 USDT.
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 26’424,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 26’989,35714286 USDT aus 3 × ATR (94,14285714), Menge 0,08156697, Einsatz 2’155,37 USDT, geplantes Verlustrisiko 49,99 USDT, Einstiegsgebühr 1,94 USDT.
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 26’424,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 26’989,35714286 USDT aus 3 × ATR (94,14285714), Menge 0,16311702, Einsatz 4’310,29 USDT, geplantes Verlustrisiko 99,98 USDT, Einstiegsgebühr 3,88 USDT.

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
