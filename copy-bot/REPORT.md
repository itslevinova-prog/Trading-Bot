# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 28.12.2026 00:28 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’548,46 USDT wert (5,48 %, Kursstand 28.12.2026 00:28 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’921,38 USDT | -0,79 % | -2,25 Pp. | 15 | 28,33 USDT | -1,70× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’857,83 USDT | -1,42 % | -2,89 Pp. | 15 | 55,69 USDT | -1,47× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’054,57 USDT | 0,55 % | -0,92 Pp. | 15 | 81,47 USDT | 1,96× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’981,16 USDT | -0,19 % | -10,09 Pp. | 0 | 1,74 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’968,63 USDT | -0,31 % | -10,22 Pp. | 0 | 2,90 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’945,31 USDT | -0,55 % | -10,45 Pp. | 5 | 3,49 USDT | -16,13× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’908,92 USDT | -0,91 % | -10,82 Pp. | 5 | 5,82 USDT | -16,13× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -7,06 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -19,83 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -23,42 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -7,66 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -9,03 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -12,54 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -7,29 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -10,71 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -13,22 Pp. | 148 | 236,47 USDT | -3,97× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’893,39 USDT | -1,07 % | -8,55 Pp. | 4 | 8,31 USDT | -11,82× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’786,73 USDT | -2,13 % | -9,61 Pp. | 4 | 16,63 USDT | -11,83× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’773,64 USDT | -2,26 % | -9,74 Pp. | 4 | 22,55 USDT | -9,04× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. Alle eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,01436617. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,35931975. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,02859569. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,71517087. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,05852780. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 1,46355707. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 69,63000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 155,99500000 USDT (28.12.2026 00:28 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/3-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,33837413. Letzter Kurs 867,01500000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,37163249. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 69,63000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 155,99500000 USDT (28.12.2026 00:28 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/5-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,56367219. Letzter Kurs 867,01500000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,61900522. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,00607117. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,37026339. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,01008761. Letzter Kurs 49’254,83000000 USDT (28.12.2026 00:28 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,61520234. Letzter Kurs 793,30000000 USDT (28.12.2026 00:28 UTC).

## Letzte 15 Trades

- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/vorsichtig**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 1,02625037, Einsatz 909,18 USDT, geplantes Verlustrisiko 49,77 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 27.12.2026 00:48 UTC. Maximale Haltedauer erreicht. Kurs 870,70500000 USDT, Gebühr 0,80 USDT, Ergebnis vor Gebühren -15,61 USDT, nach Gebühren -17,24 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/normal**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 2,04618022, Einsatz 1’812,75 USDT, geplantes Verlustrisiko 99,24 USDT, Einstiegsgebühr 1,63 USDT.
  - Ausstieg 27.12.2026 00:48 UTC. Maximale Haltedauer erreicht. Kurs 870,70500000 USDT, Gebühr 1,60 USDT, Ergebnis vor Gebühren -31,13 USDT, nach Gebühren -34,37 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/aggressiv**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 4,20164172, Einsatz 3’722,32 USDT, geplantes Verlustrisiko 203,77 USDT, Einstiegsgebühr 3,35 USDT.
  - Ausstieg 27.12.2026 00:48 UTC. Maximale Haltedauer erreicht. Kurs 870,70500000 USDT, Gebühr 3,29 USDT, Ergebnis vor Gebühren -63,93 USDT, nach Gebühren -70,57 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/3-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 0,33742122, Einsatz 298,93 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 27.12.2026 00:48 UTC. Maximale Haltedauer erreicht. Kurs 870,70500000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren -5,13 USDT, nach Gebühren -5,67 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/5-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 838,97428571 USDT aus 6 × ATR (ATR 7,82428571), Menge 0,56102497, Einsatz 497,02 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 27.12.2026 00:48 UTC. Maximale Haltedauer erreicht. Kurs 870,70500000 USDT, Gebühr 0,44 USDT, Ergebnis vor Gebühren -8,54 USDT, nach Gebühren -9,42 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,01436617, Einsatz 706,64 USDT, geplantes Verlustrisiko 49,69 USDT, Einstiegsgebühr 0,71 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,35931975, Einsatz 289,79 USDT, geplantes Verlustrisiko 49,69 USDT, Einstiegsgebühr 0,29 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,02859569, Einsatz 1’406,55 USDT, geplantes Verlustrisiko 98,91 USDT, Einstiegsgebühr 1,41 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,71517087, Einsatz 576,79 USDT, geplantes Verlustrisiko 98,89 USDT, Einstiegsgebühr 0,58 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,05852780, Einsatz 2’878,84 USDT, geplantes Verlustrisiko 202,43 USDT, Einstiegsgebühr 2,88 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 1,46355707, Einsatz 1’180,36 USDT, geplantes Verlustrisiko 202,38 USDT, Einstiegsgebühr 1,18 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · e/3-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 22,80000000), Menge 0,37163249, Einsatz 299,72 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · e/5-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 22,80000000), Menge 0,61900522, Einsatz 499,23 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,00607117, Einsatz 298,63 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,37026339, Einsatz 298,62 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-28 (UTC).

- `0x7b7c15…8695` · Kontowert 269’397,45 USD · Monatsrendite 0,66 % · Schwankung 0,00 % · 37 Trades in 30 Tagen
- `0x689e2b…b5bf` · Kontowert 107’344,30 USD · Monatsrendite 7,34 % · Schwankung 0,94 % · 1221 Trades in 30 Tagen
- `0x065250…a91f` · Kontowert 630’828,73 USD · Monatsrendite 0,07 % · Schwankung 0,01 % · 364 Trades in 30 Tagen
- `0xc7789d…fd20` · Kontowert 100’272,45 USD · Monatsrendite 0,96 % · Schwankung 0,23 % · 1634 Trades in 30 Tagen
- `0xd38c86…9d0a` · Kontowert 774’035,47 USD · Monatsrendite 8,68 % · Schwankung 2,12 % · 1406 Trades in 30 Tagen
- `0xcea1a8…d84e` · Kontowert 103’492,61 USD · Monatsrendite 8,03 % · Schwankung 1,96 % · 61 Trades in 30 Tagen
- `0x5746ff…2af1` · Kontowert 147’348,88 USD · Monatsrendite 6,47 % · Schwankung 1,58 % · 61 Trades in 30 Tagen
- `0x178f63…fb78` · Kontowert 164’592,96 USD · Monatsrendite 61,70 % · Schwankung 15,53 % · 373 Trades in 30 Tagen
- `0x3662eb…3ea7` · Kontowert 625’256,40 USD · Monatsrendite 23,05 % · Schwankung 5,93 % · 45 Trades in 30 Tagen
- `0x4a7cfe…f74f` · Kontowert 113’700,78 USD · Monatsrendite 3,32 % · Schwankung 0,90 % · 91 Trades in 30 Tagen
