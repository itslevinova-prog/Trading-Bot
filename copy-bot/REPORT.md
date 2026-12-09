# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 14:21 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’593,75 USDT wert (5,94 %, Kursstand 09.12.2026 14:21 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’926,24 USDT | -0,74 % | -6,68 Pp. | 62 | 117,05 USDT | 0,34× |
| a | normal | 9’643,57 USDT | -3,56 % | -9,50 Pp. | 35 | 124,30 USDT | -1,18× |
| a | aggressiv | 9’681,40 USDT | -3,19 % | -9,12 Pp. | 25 | 150,36 USDT | -0,61× |
| b | vorsichtig | 9’990,25 USDT | -0,10 % | -6,04 Pp. | 3 | 7,51 USDT | 5,61× |
| b | normal | 9’980,20 USDT | -0,20 % | -6,14 Pp. | 3 | 15,01 USDT | 5,57× |
| b | aggressiv | 9’968,94 USDT | -0,31 % | -6,25 Pp. | 3 | 29,66 USDT | 5,48× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’942,47 USDT | -0,58 % | -2,48 Pp. | 2 | 11,18 USDT | 3,00× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’895,03 USDT | -1,05 % | -2,95 Pp. | 2 | 13,09 USDT | 3,05× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’884,56 USDT | -1,15 % | -3,06 Pp. | 0 | 8,99 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’976,84 USDT | -0,23 % | -2,13 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’953,67 USDT | -0,46 % | -2,36 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’907,34 USDT | -0,93 % | -2,83 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 48,58100000 USDT (09.12.2026 14:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 2’140,21160796. Letzter Kurs 0,80690000 USDT (09.12.2026 14:21 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 131,75500000 USDT (09.12.2026 14:21 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 131,62500000 USDT (09.12.2026 14:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10520000 USDT (09.12.2026 14:21 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 03:36 UTC, Stop 40,55607143 USDT, Menge 11,27161461. Letzter Kurs 39,94500000 USDT (09.12.2026 14:21 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 115,78500000 USDT (09.12.2026 14:21 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 133,07000000 USDT (09.12.2026 14:21 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:01 UTC, Stop 385,85785714 USDT, Menge 1,80409254. Letzter Kurs 363,47000000 USDT (09.12.2026 14:21 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:06 UTC, Stop 32,85921429 USDT, Menge 0,00334904. Letzter Kurs 32,51300000 USDT (09.12.2026 14:21 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 15,56650000 USDT (09.12.2026 14:21 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 248,18500000 USDT (09.12.2026 14:21 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,86000000 USDT (09.12.2026 14:21 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:56 UTC, Stop 34,42492857 USDT, Menge 0,00000000. Letzter Kurs 32,53250000 USDT (09.12.2026 14:21 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 92,09950000 USDT (09.12.2026 14:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’242,03215708. Letzter Kurs 0,80690000 USDT (09.12.2026 14:21 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 131,75500000 USDT (09.12.2026 14:21 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 131,62500000 USDT (09.12.2026 14:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10520000 USDT (09.12.2026 14:21 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 248,18500000 USDT (09.12.2026 14:21 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,86000000 USDT (09.12.2026 14:21 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 92,09950000 USDT (09.12.2026 14:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’594,62657741. Letzter Kurs 0,80690000 USDT (09.12.2026 14:21 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 131,75500000 USDT (09.12.2026 14:21 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 1’517,76863711. Letzter Kurs 0,78000000 USDT (09.12.2026 14:21 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 3’024,74304970. Letzter Kurs 0,78000000 USDT (09.12.2026 14:21 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 5’629,47571584. Letzter Kurs 0,78000000 USDT (09.12.2026 14:21 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 7,39052140. Letzter Kurs 87,78900000 USDT (09.12.2026 14:21 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,08156697. Letzter Kurs 26’612,50000000 USDT (09.12.2026 14:21 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 93,89179883. Letzter Kurs 7,66325000 USDT (09.12.2026 14:21 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 3,51055745. Letzter Kurs 210,01000000 USDT (09.12.2026 14:21 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 131,62500000 USDT (09.12.2026 14:21 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,36945000 USDT (09.12.2026 14:21 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,18500000 USDT (09.12.2026 14:21 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,86000000 USDT (09.12.2026 14:21 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:56 UTC, Stop 36,42335714 USDT, Menge 12,27203513. Letzter Kurs 32,53250000 USDT (09.12.2026 14:21 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 92,09950000 USDT (09.12.2026 14:21 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:11 UTC, Stop 442,18142857 USDT, Menge 1,99467261. Letzter Kurs 461,24500000 USDT (09.12.2026 14:21 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 14,78104281. Letzter Kurs 87,78900000 USDT (09.12.2026 14:21 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,16311702. Letzter Kurs 26’612,50000000 USDT (09.12.2026 14:21 UTC).
- **xyz:PURRDAT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:41 UTC, Stop 7,92892857 USDT, Menge 187,39738814. Letzter Kurs 7,66325000 USDT (09.12.2026 14:21 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 195,58642857 USDT, Menge 7,00152516. Letzter Kurs 210,01000000 USDT (09.12.2026 14:21 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 131,62500000 USDT (09.12.2026 14:21 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 92,09950000 USDT (09.12.2026 14:21 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 14:11 UTC, Stop 442,18142857 USDT, Menge 0,00568402. Letzter Kurs 461,24500000 USDT (09.12.2026 14:21 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 29,56208561. Letzter Kurs 87,78900000 USDT (09.12.2026 14:21 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:31 UTC, Stop 26’989,35714286 USDT, Menge 0,28176649. Letzter Kurs 26’612,50000000 USDT (09.12.2026 14:21 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78000000 USDT (09.12.2026 14:21 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78000000 USDT (09.12.2026 14:21 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78000000 USDT (09.12.2026 14:21 UTC).

## Letzte 15 Trades

- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 14:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 462,14000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 442,18142857 USDT aus 3 × ATR (3,32642857), Menge 1,99467261, Einsatz 921,82 USDT, geplantes Verlustrisiko 41,43 USDT, Einstiegsgebühr 0,83 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 14:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 462,14000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 442,18142857 USDT aus 3 × ATR (3,32642857), Menge 0,00568402, Einsatz 2,63 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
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
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 13:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 32,42650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 36,42335714 USDT aus 3 × ATR (0,66614286), Menge 12,27203513, Einsatz 397,94 USDT, geplantes Verlustrisiko 49,81 USDT, Einstiegsgebühr 0,36 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 30,98500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 29,28507143 USDT aus 3 × ATR (0,56664286), Menge 0,11546350, Einsatz 3,58 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 13:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 32,64200000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,19 USDT, nach Gebühren 0,18 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 91,83350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,52635714 USDT aus 3 × ATR (1,21785714), Menge 6,67886211, Einsatz 613,34 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 09.12.2026 13:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,62450000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren 5,28 USDT, nach Gebühren 4,17 USDT.
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 91,83350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,52635714 USDT aus 3 × ATR (1,21785714), Menge 13,32119198, Einsatz 1’223,33 USDT, geplantes Verlustrisiko 99,45 USDT, Einstiegsgebühr 1,10 USDT.
  - Ausstieg 09.12.2026 13:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 92,62450000 USDT, Gebühr 1,11 USDT, Ergebnis vor Gebühren 10,54 USDT, nach Gebühren 8,33 USDT.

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
