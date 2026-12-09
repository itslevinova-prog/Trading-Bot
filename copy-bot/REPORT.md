# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 13:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’658,06 USDT wert (6,58 %, Kursstand 09.12.2026 13:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’917,59 USDT | -0,82 % | -7,40 Pp. | 61 | 117,05 USDT | 0,34× |
| a | normal | 9’631,40 USDT | -3,69 % | -10,27 Pp. | 34 | 124,27 USDT | -1,18× |
| a | aggressiv | 9’627,53 USDT | -3,72 % | -10,31 Pp. | 25 | 150,36 USDT | -0,61× |
| b | vorsichtig | 9’982,66 USDT | -0,17 % | -6,75 Pp. | 3 | 7,51 USDT | 5,61× |
| b | normal | 9’965,08 USDT | -0,35 % | -6,93 Pp. | 3 | 15,01 USDT | 5,57× |
| b | aggressiv | 9’940,79 USDT | -0,59 % | -7,17 Pp. | 3 | 29,66 USDT | 5,48× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’947,63 USDT | -0,52 % | -3,04 Pp. | 1 | 8,33 USDT | 4,76× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’895,94 USDT | -1,04 % | -3,56 Pp. | 1 | 10,02 USDT | 4,76× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’881,49 USDT | -1,19 % | -3,71 Pp. | 0 | 8,99 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’971,96 USDT | -0,28 % | -2,80 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’943,92 USDT | -0,56 % | -3,08 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’887,84 USDT | -1,12 % | -3,64 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 48,66200000 USDT (09.12.2026 13:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 2’140,21160796. Letzter Kurs 0,80890000 USDT (09.12.2026 13:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,71500000 USDT (09.12.2026 13:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,62500000 USDT (09.12.2026 13:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10420000 USDT (09.12.2026 13:51 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 03:36 UTC, Stop 40,55607143 USDT, Menge 11,27161461. Letzter Kurs 39,98150000 USDT (09.12.2026 13:51 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 115,97500000 USDT (09.12.2026 13:51 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 132,65000000 USDT (09.12.2026 13:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:01 UTC, Stop 385,85785714 USDT, Menge 1,80409254. Letzter Kurs 363,54500000 USDT (09.12.2026 13:51 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:06 UTC, Stop 32,85921429 USDT, Menge 0,00334904. Letzter Kurs 32,62750000 USDT (09.12.2026 13:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 15,62700000 USDT (09.12.2026 13:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 250,01500000 USDT (09.12.2026 13:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,21000000 USDT (09.12.2026 13:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’242,03215708. Letzter Kurs 0,80890000 USDT (09.12.2026 13:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,71500000 USDT (09.12.2026 13:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,62500000 USDT (09.12.2026 13:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10420000 USDT (09.12.2026 13:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 250,01500000 USDT (09.12.2026 13:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,21000000 USDT (09.12.2026 13:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’594,62657741. Letzter Kurs 0,80890000 USDT (09.12.2026 13:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,71500000 USDT (09.12.2026 13:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 1’517,76863711. Letzter Kurs 0,78500000 USDT (09.12.2026 13:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 3’024,74304970. Letzter Kurs 0,78500000 USDT (09.12.2026 13:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 5’629,47571584. Letzter Kurs 0,78500000 USDT (09.12.2026 13:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 7,39052140. Letzter Kurs 87,93100000 USDT (09.12.2026 13:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,08156697. Letzter Kurs 26’608,50000000 USDT (09.12.2026 13:51 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 93,89179883. Letzter Kurs 7,67840000 USDT (09.12.2026 13:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 3,51055745. Letzter Kurs 209,90000000 USDT (09.12.2026 13:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 132,62500000 USDT (09.12.2026 13:51 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,33995000 USDT (09.12.2026 13:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 250,01500000 USDT (09.12.2026 13:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,21000000 USDT (09.12.2026 13:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 14,78104281. Letzter Kurs 87,93100000 USDT (09.12.2026 13:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,16311702. Letzter Kurs 26’608,50000000 USDT (09.12.2026 13:51 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 187,39738814. Letzter Kurs 7,67840000 USDT (09.12.2026 13:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 7,00152516. Letzter Kurs 209,90000000 USDT (09.12.2026 13:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 132,62500000 USDT (09.12.2026 13:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 29,56208561. Letzter Kurs 87,93100000 USDT (09.12.2026 13:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,28176649. Letzter Kurs 26’608,50000000 USDT (09.12.2026 13:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78500000 USDT (09.12.2026 13:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78500000 USDT (09.12.2026 13:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78500000 USDT (09.12.2026 13:51 UTC).

## Letzte 15 Trades

- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 30,98500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 29,28507143 USDT aus 3 × ATR (0,56664286), Menge 0,11546350, Einsatz 3,58 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 13:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 32,64200000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,19 USDT, nach Gebühren 0,18 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 91,83350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,52635714 USDT aus 3 × ATR (1,21785714), Menge 6,67886211, Einsatz 613,34 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 09.12.2026 13:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,62450000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren 5,28 USDT, nach Gebühren 4,17 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 91,83350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,52635714 USDT aus 3 × ATR (1,21785714), Menge 13,32119198, Einsatz 1’223,33 USDT, geplantes Verlustrisiko 99,45 USDT, Einstiegsgebühr 1,10 USDT.
  - Ausstieg 09.12.2026 13:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,62450000 USDT, Gebühr 1,11 USDT, Ergebnis vor Gebühren 10,54 USDT, nach Gebühren 8,33 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 13:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 62,46000000, Hyperliquid-Kurs 62,38450000 USDT. Stop 64,68214286 USDT aus 3 × ATR (0,74071429), Menge 0,15135140, Einsatz 9,45 USDT, geplantes Verlustrisiko 0,36 USDT, Einstiegsgebühr 0,01 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 13:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 62,46000000, Hyperliquid-Kurs 62,38450000 USDT. Stop 64,68214286 USDT aus 3 × ATR (0,74071429), Menge 0,33012721, Einsatz 20,62 USDT, geplantes Verlustrisiko 0,78 USDT, Einstiegsgebühr 0,02 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 13:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 62,46000000, Hyperliquid-Kurs 62,38450000 USDT. Stop 66,90428571 USDT aus 3 × ATR (0,74071429), Menge 10,86821468, Einsatz 678,83 USDT, geplantes Verlustrisiko 49,71 USDT, Einstiegsgebühr 0,68 USDT.
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 251,55000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 246,38357143 USDT aus 3 × ATR (1,72214286), Menge 5,68617977, Einsatz 1’430,36 USDT, geplantes Verlustrisiko 31,93 USDT, Einstiegsgebühr 1,29 USDT.
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 251,55000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 246,38357143 USDT aus 3 × ATR (1,72214286), Menge 11,26648070, Einsatz 2’834,08 USDT, geplantes Verlustrisiko 63,26 USDT, Einstiegsgebühr 2,55 USDT.
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 251,55000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 241,21714286 USDT aus 3 × ATR (1,72214286), Menge 4,61709363, Einsatz 1’161,43 USDT, geplantes Verlustrisiko 49,76 USDT, Einstiegsgebühr 1,05 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 08.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xd1df0d…b413`). Beim Folgecheck: Binance-Kurs 60,33000000, Hyperliquid-Kurs 60,30350000 USDT. Stop 62,11285714 USDT aus 3 × ATR (0,59428571), Menge 26,27444236, Einsatz 1’585,14 USDT, geplantes Verlustrisiko 50,06 USDT, Einstiegsgebühr 1,59 USDT.
  - Ausstieg 09.12.2026 13:21 UTC. Stop erreicht. Kurs 62,25000000 USDT, Gebühr 1,64 USDT, Ergebnis vor Gebühren -50,45 USDT, nach Gebühren -53,67 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 08.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xd1df0d…b413`). Beim Folgecheck: Binance-Kurs 60,33000000, Hyperliquid-Kurs 60,30350000 USDT. Stop 62,11285714 USDT aus 3 × ATR (0,59428571), Menge 52,08018812, Einsatz 3’142,00 USDT, geplantes Verlustrisiko 99,23 USDT, Einstiegsgebühr 3,14 USDT.
  - Ausstieg 09.12.2026 13:21 UTC. Stop erreicht. Kurs 62,25000000 USDT, Gebühr 3,24 USDT, Ergebnis vor Gebühren -99,99 USDT, nach Gebühren -106,38 USDT.
- **SOL (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 08.12.2026 11:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xd1df0d…b413`). Beim Folgecheck: Binance-Kurs 60,33000000, Hyperliquid-Kurs 60,30350000 USDT. Stop 62,11285714 USDT aus 3 × ATR (0,59428571), Menge 0,10011457, Einsatz 6,04 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 13:21 UTC. Stop erreicht. Kurs 62,25000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,19 USDT, nach Gebühren -0,20 USDT.
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 3,32620000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 3,17920000 USDT aus 3 × ATR (0,02450000), Menge 325,73492770, Einsatz 1’083,46 USDT, geplantes Verlustrisiko 49,79 USDT, Einstiegsgebühr 0,98 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 02:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,12670000, Hyperliquid-Kurs 0,12663500 USDT. Stop 0,13049286 USDT aus 3 × ATR (0,00126429), Menge 7,17695624, Einsatz 0,91 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 13:01 UTC. Stop erreicht. Kurs 0,13050000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,03 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 209,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 195,58642857 USDT aus 3 × ATR (2,30642857), Menge 3,51055745, Einsatz 735,20 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,66 USDT.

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
