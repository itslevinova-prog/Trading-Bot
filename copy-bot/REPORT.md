# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 28.12.2026 00:18 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’538,37 USDT wert (5,38 %, Kursstand 28.12.2026 00:18 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’920,27 USDT | -0,80 % | -2,17 Pp. | 15 | 28,33 USDT | -1,70× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’855,62 USDT | -1,44 % | -2,81 Pp. | 15 | 55,69 USDT | -1,47× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’050,06 USDT | 0,50 % | -0,87 Pp. | 15 | 81,47 USDT | 1,96× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’981,99 USDT | -0,18 % | -9,98 Pp. | 0 | 1,74 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’970,01 USDT | -0,30 % | -10,10 Pp. | 0 | 2,90 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’944,58 USDT | -0,55 % | -10,35 Pp. | 5 | 3,49 USDT | -16,13× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’907,70 USDT | -0,92 % | -10,72 Pp. | 5 | 5,82 USDT | -16,13× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -6,96 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -19,73 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -23,32 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -7,56 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -8,93 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -12,44 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -7,19 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -10,61 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -13,12 Pp. | 148 | 236,47 USDT | -3,97× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’893,39 USDT | -1,07 % | -8,44 Pp. | 4 | 8,31 USDT | -11,82× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’786,73 USDT | -2,13 % | -9,51 Pp. | 4 | 16,63 USDT | -11,83× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’773,64 USDT | -2,26 % | -9,64 Pp. | 4 | 22,55 USDT | -9,04× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. Alle eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,01436617. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,35931975. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,02859569. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,71517087. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,05852780. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 1,46355707. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 69,56000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 155,89500000 USDT (28.12.2026 00:18 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/3-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,33837413. Letzter Kurs 871,11000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,37163249. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 69,56000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 155,89500000 USDT (28.12.2026 00:18 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/5-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,56367219. Letzter Kurs 871,11000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,61900522. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,00607117. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,37026339. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,01008761. Letzter Kurs 49’207,74000000 USDT (28.12.2026 00:18 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,61520234. Letzter Kurs 792,10000000 USDT (28.12.2026 00:18 UTC).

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

Letzte abgeschlossene Auswahl: 2026-12-27 (UTC).

Die Auswahl für 2026-12-28 (UTC) läuft. 6 von 10 Konten bereits bestätigt.

- `0xe22146…676d` · Kontowert 211’876,18 USD · Monatsrendite 5,94 % · Schwankung 0,00 % · 30 Trades in 30 Tagen
- `0x4a7cfe…f74f` · Kontowert 113’926,05 USD · Monatsrendite 3,52 % · Schwankung 0,00 % · 52 Trades in 30 Tagen
- `0x689e2b…b5bf` · Kontowert 102’496,33 USD · Monatsrendite 2,50 % · Schwankung 0,06 % · 1221 Trades in 30 Tagen
- `0x222e82…026f` · Kontowert 161’030,10 USD · Monatsrendite 0,64 % · Schwankung 0,03 % · 251 Trades in 30 Tagen
- `0x3b504b…05ea` · Kontowert 246’552,34 USD · Monatsrendite 7,26 % · Schwankung 0,40 % · 33 Trades in 30 Tagen
- `0xbc952f…0998` · Kontowert 356’857,11 USD · Monatsrendite 8,96 % · Schwankung 1,88 % · 904 Trades in 30 Tagen
- `0x8bfc49…d151` · Kontowert 158’374,20 USD · Monatsrendite 4,29 % · Schwankung 1,12 % · 1112 Trades in 30 Tagen
- `0x795508…da00` · Kontowert 100’778,43 USD · Monatsrendite 14,75 % · Schwankung 3,97 % · 1822 Trades in 30 Tagen
- `0x416bf0…6730` · Kontowert 654’223,77 USD · Monatsrendite 5,57 % · Schwankung 1,51 % · 278 Trades in 30 Tagen
- `0x309e4a…65f5` · Kontowert 1’115’575,12 USD · Monatsrendite 21,42 % · Schwankung 5,91 % · 135 Trades in 30 Tagen
