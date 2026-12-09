# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 12:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’460,05 USDT wert (4,60 %, Kursstand 09.12.2026 12:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’058,33 USDT | 0,58 % | -4,02 Pp. | 58 | 114,11 USDT | 0,83× |
| a | normal | 9’842,11 USDT | -1,58 % | -6,18 Pp. | 33 | 118,46 USDT | -0,34× |
| a | aggressiv | 9’839,78 USDT | -1,60 % | -6,20 Pp. | 24 | 150,36 USDT | -0,61× |
| b | vorsichtig | 9’995,42 USDT | -0,05 % | -4,65 Pp. | 2 | 6,04 USDT | -7,27× |
| b | normal | 9’990,49 USDT | -0,10 % | -4,70 Pp. | 2 | 12,07 USDT | -7,29× |
| b | aggressiv | 9’982,47 USDT | -0,18 % | -4,78 Pp. | 2 | 23,81 USDT | -7,34× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’999,43 USDT | -0,01 % | -0,62 Pp. | 0 | 0,57 USDT | — |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’998,86 USDT | -0,01 % | -0,63 Pp. | 0 | 1,14 USDT | — |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’997,71 USDT | -0,02 % | -0,64 Pp. | 0 | 2,29 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’994,39 USDT | -0,06 % | -0,67 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’988,77 USDT | -0,11 % | -0,73 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’977,55 USDT | -0,22 % | -0,84 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 47,46400000 USDT (09.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 2’140,21160796. Letzter Kurs 0,79910000 USDT (09.12.2026 12:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 08.12.2026 11:46 UTC, Stop 62,11285714 USDT, Menge 26,27444236. Letzter Kurs 61,19000000 USDT (09.12.2026 12:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 129,12500000 USDT (09.12.2026 12:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 129,02500000 USDT (09.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10220000 USDT (09.12.2026 12:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:46 UTC, Stop 0,13049286 USDT, Menge 7,17695624. Letzter Kurs 0,12890000 USDT (09.12.2026 12:26 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 03:36 UTC, Stop 40,55607143 USDT, Menge 11,27161461. Letzter Kurs 39,30950000 USDT (09.12.2026 12:26 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 114,92500000 USDT (09.12.2026 12:26 UTC).
- **xyz:SPCX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 08:31 UTC, Stop 135,04857143 USDT, Menge 5,95472418. Letzter Kurs 132,06500000 USDT (09.12.2026 12:26 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:01 UTC, Stop 385,85785714 USDT, Menge 1,80409254. Letzter Kurs 355,06000000 USDT (09.12.2026 12:26 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 10:06 UTC, Stop 32,85921429 USDT, Menge 0,00334904. Letzter Kurs 31,00450000 USDT (09.12.2026 12:26 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 10:51 UTC, Stop 13,76871429 USDT, Menge 26,30961444. Letzter Kurs 14,93400000 USDT (09.12.2026 12:26 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 11:16 UTC, Stop 29,28507143 USDT, Menge 0,11546350. Letzter Kurs 30,98300000 USDT (09.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’242,03215708. Letzter Kurs 0,79910000 USDT (09.12.2026 12:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 08.12.2026 11:46 UTC, Stop 62,11285714 USDT, Menge 52,08018812. Letzter Kurs 61,19000000 USDT (09.12.2026 12:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 129,12500000 USDT (09.12.2026 12:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 129,02500000 USDT (09.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10220000 USDT (09.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:26 UTC, Stop 0,82077143 USDT, Menge 4’594,62657741. Letzter Kurs 0,79910000 USDT (09.12.2026 12:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 08.12.2026 11:46 UTC, Stop 62,11285714 USDT, Menge 0,10011457. Letzter Kurs 61,19000000 USDT (09.12.2026 12:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 129,12500000 USDT (09.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/vorsichtig**. Einstieg 08.12.2026 07:41 UTC, Stop 45’999,09142857 USDT, Menge 0,02970034. Letzter Kurs 48’842,01000000 USDT (09.12.2026 12:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 1’517,76863711. Letzter Kurs 0,76200000 USDT (09.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/normal**. Einstieg 08.12.2026 07:41 UTC, Stop 45’999,09142857 USDT, Menge 0,05922802. Letzter Kurs 48’842,01000000 USDT (09.12.2026 12:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 3’024,74304970. Letzter Kurs 0,76200000 USDT (09.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/aggressiv**. Einstieg 08.12.2026 07:41 UTC, Stop 45’999,09142857 USDT, Menge 0,11775719. Letzter Kurs 48’842,01000000 USDT (09.12.2026 12:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 09.12.2026 00:21 UTC, Stop 0,78628571 USDT, Menge 5’629,47571584. Letzter Kurs 0,76200000 USDT (09.12.2026 12:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 7,39052140. Letzter Kurs 85,98000000 USDT (09.12.2026 12:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 14,78104281. Letzter Kurs 85,98000000 USDT (09.12.2026 12:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 12:26 UTC, Stop 92,58471429 USDT, Menge 29,56208561. Letzter Kurs 85,98000000 USDT (09.12.2026 12:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,76200000 USDT (09.12.2026 12:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,76200000 USDT (09.12.2026 12:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,76200000 USDT (09.12.2026 12:26 UTC).

## Letzte 15 Trades

- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 12:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 85,98000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 92,58471429 USDT aus 3 × ATR (1,10078571), Menge 7,39052140, Einsatz 635,44 USDT, geplantes Verlustrisiko 50,00 USDT, Einstiegsgebühr 0,57 USDT.
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 12:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 85,98000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 92,58471429 USDT aus 3 × ATR (1,10078571), Menge 14,78104281, Einsatz 1’270,87 USDT, geplantes Verlustrisiko 100,00 USDT, Einstiegsgebühr 1,14 USDT.
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 12:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 85,98000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 92,58471429 USDT aus 3 × ATR (1,10078571), Menge 29,56208561, Einsatz 2’541,75 USDT, geplantes Verlustrisiko 200,00 USDT, Einstiegsgebühr 2,29 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 09.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75700000, Hyperliquid-Kurs 0,75729500 USDT. Stop 0,80671429 USDT aus 3 × ATR (0,00828571), Menge 975,07703109, Einsatz 738,13 USDT, geplantes Verlustrisiko 50,00 USDT, Einstiegsgebühr 0,74 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 09.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75700000, Hyperliquid-Kurs 0,75729500 USDT. Stop 0,80671429 USDT aus 3 × ATR (0,00828571), Menge 1’950,15406217, Einsatz 1’476,27 USDT, geplantes Verlustrisiko 100,00 USDT, Einstiegsgebühr 1,48 USDT.
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 09.12.2026 12:01 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x2d7db2…6730`, `0x6b8792…9898`, `0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,75700000, Hyperliquid-Kurs 0,75729500 USDT. Stop 0,80671429 USDT aus 3 × ATR (0,00828571), Menge 3’900,30812434, Einsatz 2’952,53 USDT, geplantes Verlustrisiko 200,00 USDT, Einstiegsgebühr 2,95 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 30,98500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 29,28507143 USDT aus 3 × ATR (0,56664286), Menge 0,11546350, Einsatz 3,58 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 10:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 14,93100000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 13,76871429 USDT aus 3 × ATR (0,38742857), Menge 26,30961444, Einsatz 392,83 USDT, geplantes Verlustrisiko 31,26 USDT, Einstiegsgebühr 0,35 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 01:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 15,64350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 17,45935714 USDT aus 3 × ATR (0,60528571), Menge 24,80730158, Einsatz 388,07 USDT, geplantes Verlustrisiko 45,79 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 09.12.2026 10:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 14,79000000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 21,17 USDT, nach Gebühren 20,49 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 08:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 464,84000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 480,81928571 USDT aus 3 × ATR (5,32642857), Menge 0,00058889, Einsatz 0,27 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 10:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 462,83000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 10:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 30,75450000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,85921429 USDT aus 3 × ATR (0,70157143), Menge 0,00334904, Einsatz 0,10 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 10:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 362,58000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 385,85785714 USDT aus 3 × ATR (7,75928571), Menge 1,80409254, Einsatz 654,13 USDT, geplantes Verlustrisiko 43,21 USDT, Einstiegsgebühr 0,59 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,82000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 336,64214286 USDT aus 3 × ATR (9,05928571), Menge 1,80480318, Einsatz 656,62 USDT, geplantes Verlustrisiko 50,19 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 09.12.2026 09:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 362,89500000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren -1,67 USDT, nach Gebühren -2,85 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 06:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 208,25500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 202,12214286 USDT aus 3 × ATR (2,04428571), Menge 0,00395110, Einsatz 0,82 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 09:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 208,29500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 06:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 932,58500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 900,43357143 USDT aus 3 × ATR (10,71714286), Menge 0,00057673, Einsatz 0,54 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 08:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 933,43000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.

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
