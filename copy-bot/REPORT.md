# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 25.12.2026 00:08 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’533,71 USDT wert (5,34 %, Kursstand 25.12.2026 00:08 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’938,21 USDT | -0,62 % | -1,94 Pp. | 13 | 26,15 USDT | -0,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’891,40 USDT | -1,09 % | -2,41 Pp. | 13 | 51,33 USDT | 0,23× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’123,37 USDT | 1,23 % | -0,09 Pp. | 13 | 72,57 USDT | 4,93× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’991,53 USDT | -0,08 % | -9,84 Pp. | 0 | 1,44 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’985,90 USDT | -0,14 % | -9,89 Pp. | 0 | 2,40 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’954,77 USDT | -0,45 % | -10,20 Pp. | 3 | 2,34 USDT | -10,74× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’924,65 USDT | -0,75 % | -10,51 Pp. | 3 | 3,90 USDT | -10,74× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -6,92 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -19,68 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -23,27 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -7,52 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -8,88 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -12,39 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -7,15 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -10,56 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -13,07 Pp. | 148 | 236,47 USDT | -3,97× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’893,39 USDT | -1,07 % | -8,40 Pp. | 4 | 8,31 USDT | -11,82× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’786,73 USDT | -2,13 % | -9,46 Pp. | 4 | 16,63 USDT | -11,83× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’773,64 USDT | -2,26 % | -9,59 Pp. | 4 | 22,55 USDT | -9,04× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. Alle eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,70283823. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/vorsichtig**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 1,02625037. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 5,45098355. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/normal**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 2,04618022. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 10,95460673. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/aggressiv**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 4,20164172. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 49’185,96000000 USDT (25.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 70,29000000 USDT (25.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 49’185,96000000 USDT (25.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/3-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,33837413. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 49’185,96000000 USDT (25.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 70,29000000 USDT (25.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 49’185,96000000 USDT (25.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/5-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,56367219. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/3-prozent**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,04587415. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/3-prozent**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 0,33742122. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/5-prozent**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 3,40837011. Letzter Kurs 157,18500000 USDT (25.12.2026 00:08 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/5-prozent**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 0,56102497. Letzter Kurs 880,72500000 USDT (25.12.2026 00:08 UTC).

## Letzte 15 Trades

- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/vorsichtig**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 1,02625037, Einsatz 909,18 USDT, geplantes Verlustrisiko 49,77 USDT, Einstiegsgebühr 0,82 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/normal**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 2,04618022, Einsatz 1’812,75 USDT, geplantes Verlustrisiko 99,24 USDT, Einstiegsgebühr 1,63 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/aggressiv**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 4,20164172, Einsatz 3’722,32 USDT, geplantes Verlustrisiko 203,77 USDT, Einstiegsgebühr 3,35 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/3-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 7,82428571), Menge 0,33837413, Einsatz 299,77 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,27 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/5-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 7,82428571), Menge 0,56367219, Einsatz 499,37 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,45 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/3-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 0,33742122, Einsatz 298,93 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,27 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/5-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 0,56102497, Einsatz 497,02 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,45 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/vorsichtig**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 2,68195042, Einsatz 393,03 USDT, geplantes Verlustrisiko 49,95 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 23.12.2026 14:58 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 147,40500000 USDT, Gebühr 0,36 USDT, Ergebnis vor Gebühren -2,31 USDT, nach Gebühren -3,02 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/normal**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 5,35817229, Einsatz 785,21 USDT, geplantes Verlustrisiko 99,79 USDT, Einstiegsgebühr 0,71 USDT.
  - Ausstieg 23.12.2026 14:58 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 147,40500000 USDT, Gebühr 0,71 USDT, Ergebnis vor Gebühren -4,61 USDT, nach Gebühren -6,03 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/aggressiv**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 10,44119290, Einsatz 1’530,10 USDT, geplantes Verlustrisiko 194,45 USDT, Einstiegsgebühr 1,38 USDT.
  - Ausstieg 23.12.2026 14:58 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 147,40500000 USDT, Gebühr 1,39 USDT, Ergebnis vor Gebühren -8,98 USDT, nach Gebühren -11,74 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 13,92209680, Einsatz 931,39 USDT, geplantes Verlustrisiko 50,38 USDT, Einstiegsgebühr 0,93 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 0,94 USDT, Ergebnis vor Gebühren 5,85 USDT, nach Gebühren 3,98 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 28,10369287, Einsatz 1’880,14 USDT, geplantes Verlustrisiko 101,70 USDT, Einstiegsgebühr 1,88 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 1,89 USDT, Ergebnis vor Gebühren 11,80 USDT, nach Gebühren 8,03 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 57,95108149, Einsatz 3’876,93 USDT, geplantes Verlustrisiko 209,72 USDT, Einstiegsgebühr 3,88 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 3,90 USDT, Ergebnis vor Gebühren 24,34 USDT, nach Gebühren 16,56 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 4,48417040, Einsatz 299,99 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren 1,88 USDT, nach Gebühren 1,28 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 7,47346786, Einsatz 499,98 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren 3,14 USDT, nach Gebühren 2,14 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-24 (UTC).

Die Auswahl für 2026-12-25 (UTC) läuft. 0 von 10 Konten bereits bestätigt.

- `0x6aa45e…2bf3` · Kontowert 333’988,26 USD · Monatsrendite 14,04 % · Schwankung 0,00 % · 35 Trades in 30 Tagen
- `0x802701…abec` · Kontowert 206’961,75 USD · Monatsrendite 3,48 % · Schwankung 0,00 % · 785 Trades in 30 Tagen
- `0x2884cc…8f3c` · Kontowert 308’786,07 USD · Monatsrendite 2,68 % · Schwankung 0,00 % · 578 Trades in 30 Tagen
- `0xa06b34…63f5` · Kontowert 304’449,16 USD · Monatsrendite 186,36 % · Schwankung 19,28 % · 40 Trades in 30 Tagen
- `0x53ff36…72e1` · Kontowert 173’017,10 USD · Monatsrendite 0,87 % · Schwankung 0,10 % · 355 Trades in 30 Tagen
- `0x823d11…4814` · Kontowert 114’870,01 USD · Monatsrendite 7,91 % · Schwankung 0,93 % · 50 Trades in 30 Tagen
- `0x1f7e31…0bc9` · Kontowert 306’696,68 USD · Monatsrendite 2,45 % · Schwankung 0,36 % · 1144 Trades in 30 Tagen
- `0xd38c86…9d0a` · Kontowert 791’963,52 USD · Monatsrendite 10,51 % · Schwankung 1,60 % · 1329 Trades in 30 Tagen
- `0x8e4387…500f` · Kontowert 100’000,59 USD · Monatsrendite 4,15 % · Schwankung 0,72 % · 38 Trades in 30 Tagen
- `0x39f5bb…9339` · Kontowert 138’194,92 USD · Monatsrendite 1,14 % · Schwankung 0,20 % · 1777 Trades in 30 Tagen
