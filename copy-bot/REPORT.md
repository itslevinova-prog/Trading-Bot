# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 30.12.2026 00:08 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’310,43 USDT wert (3,10 %, Kursstand 30.12.2026 00:08 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’226,50 USDT | 2,27 % | 3,09 Pp. | 17 | 88,94 USDT | 1,43× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’007,37 USDT | 0,07 % | -7,35 Pp. | 1 | 2,30 USDT | -25,46× |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’012,24 USDT | 0,12 % | -7,30 Pp. | 1 | 3,83 USDT | -25,46× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, f sowie d vorsichtig und normal seit 28.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -4,68 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -17,45 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -21,04 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -5,28 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -6,65 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -10,16 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -5,00 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -8,42 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -10,93 Pp. | 148 | 236,47 USDT | -3,97× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’917,06 USDT | -0,83 % | -0,01 Pp. | 17 | 29,32 USDT | -1,83× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’849,24 USDT | -1,51 % | -0,68 Pp. | 17 | 57,66 USDT | -1,61× |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’942,44 USDT | -0,58 % | -8,00 Pp. | 7 | 4,08 USDT | -13,10× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’904,15 USDT | -0,96 % | -8,38 Pp. | 7 | 6,80 USDT | -13,10× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’893,39 USDT | -1,07 % | -6,12 Pp. | 4 | 8,31 USDT | -11,82× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’786,73 USDT | -2,13 % | -7,19 Pp. | 4 | 16,63 USDT | -11,83× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’773,64 USDT | -2,26 % | -7,32 Pp. | 4 | 22,55 USDT | -9,04× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f** (stillgelegt seit 28.12.2026): kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026, f sowie d vorsichtig und normal seit 28.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. f sowie d vorsichtig und d normal waren nach 7 bzw. 17 Trades im Minus; d aggressiv läuft weiter. Alle Stillgelegten eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 29.12.2026 00:18 UTC, Stop 72,74428571 USDT aus 6 × ATR, Menge 49,98629067. Letzter Kurs 65,01000000 USDT (30.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 48’143,38000000 USDT (30.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 65,01000000 USDT (30.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 48’143,38000000 USDT (30.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 151,03500000 USDT (30.12.2026 00:08 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,37163249. Letzter Kurs 867,60000000 USDT (30.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 29.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,34767122. Letzter Kurs 65,01000000 USDT (30.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 48’143,38000000 USDT (30.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 65,01000000 USDT (30.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 48’143,38000000 USDT (30.12.2026 00:08 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 151,03500000 USDT (30.12.2026 00:08 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,61900522. Letzter Kurs 867,60000000 USDT (30.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 29.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,23684458. Letzter Kurs 65,01000000 USDT (30.12.2026 00:08 UTC).

## Letzte 15 Trades

- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 29.12.2026 00:18 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x327bee…b03d`, `0x781960…71f0`, `0xb3dda0…47ea`). Beim Folgecheck: Binance-Kurs 68,87000000, Hyperliquid-Kurs 68,80050000 USDT. Stop 72,74428571 USDT aus 6 × ATR (ATR 0,64571429), Menge 49,98629067, Einsatz 3’442,56 USDT, geplantes Verlustrisiko 200,74 USDT, Einstiegsgebühr 3,44 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · e/3-prozent**
  - Einstieg 29.12.2026 00:18 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x327bee…b03d`, `0x781960…71f0`, `0xb3dda0…47ea`). Beim Folgecheck: Binance-Kurs 68,87000000, Hyperliquid-Kurs 68,80050000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 0,64571429), Menge 4,34767122, Einsatz 299,42 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · e/5-prozent**
  - Einstieg 29.12.2026 00:18 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x327bee…b03d`, `0x781960…71f0`, `0xb3dda0…47ea`). Beim Folgecheck: Binance-Kurs 68,87000000, Hyperliquid-Kurs 68,80050000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 0,64571429), Menge 7,23684458, Einsatz 498,40 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/3-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 7,82428571), Menge 0,33837413, Einsatz 299,77 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 28.12.2026 15:43 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 846,23000000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren -13,43 USDT, nach Gebühren -13,96 USDT.
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/5-prozent**
  - Einstieg 24.12.2026 00:48 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1f7e31…0bc9`, `0x39f5bb…9339`, `0xd38c86…9d0a`). Beim Folgecheck: Hyperliquid-Kurs 885,92000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 7,82428571), Menge 0,56367219, Einsatz 499,37 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 28.12.2026 15:43 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 846,23000000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren -22,37 USDT, nach Gebühren -23,25 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,01436617, Einsatz 706,64 USDT, geplantes Verlustrisiko 49,69 USDT, Einstiegsgebühr 0,71 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 49’123,46000000 USDT, Gebühr 0,71 USDT, Ergebnis vor Gebühren -0,92 USDT, nach Gebühren -2,33 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,35931975, Einsatz 289,79 USDT, geplantes Verlustrisiko 49,69 USDT, Einstiegsgebühr 0,29 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 789,30000000 USDT, Gebühr 0,28 USDT, Ergebnis vor Gebühren -6,18 USDT, nach Gebühren -6,75 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,02859569, Einsatz 1’406,55 USDT, geplantes Verlustrisiko 98,91 USDT, Einstiegsgebühr 1,41 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 49’123,46000000 USDT, Gebühr 1,40 USDT, Ergebnis vor Gebühren -1,83 USDT, nach Gebühren -4,65 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,71517087, Einsatz 576,79 USDT, geplantes Verlustrisiko 98,89 USDT, Einstiegsgebühr 0,58 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 789,30000000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren -12,30 USDT, nach Gebühren -13,44 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,05852780, Einsatz 2’878,84 USDT, geplantes Verlustrisiko 202,43 USDT, Einstiegsgebühr 2,88 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 49’123,46000000 USDT, Gebühr 2,88 USDT, Ergebnis vor Gebühren -3,75 USDT, nach Gebühren -9,51 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 1,46355707, Einsatz 1’180,36 USDT, geplantes Verlustrisiko 202,38 USDT, Einstiegsgebühr 1,18 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 789,30000000 USDT, Gebühr 1,16 USDT, Ergebnis vor Gebühren -25,17 USDT, nach Gebühren -27,51 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,00607117, Einsatz 298,63 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 49’123,46000000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -0,39 USDT, nach Gebühren -0,99 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,37026339, Einsatz 298,62 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 789,30000000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren -6,37 USDT, nach Gebühren -6,96 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,01008761, Einsatz 496,19 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 49’123,46000000 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren -0,65 USDT, nach Gebühren -1,64 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,61520234, Einsatz 496,16 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 28.12.2026 00:33 UTC. Maximale Haltedauer erreicht. Kurs 789,30000000 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren -10,58 USDT, nach Gebühren -11,56 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-29 (UTC).

Die Auswahl für 2026-12-30 (UTC) läuft. 6 von 10 Konten bereits bestätigt.

- `0x781960…71f0` · Kontowert 755’598,90 USD · Monatsrendite 0,75 % · Schwankung 0,00 % · 43 Trades in 30 Tagen
- `0x327bee…b03d` · Kontowert 114’708,04 USD · Monatsrendite 0,39 % · Schwankung 0,00 % · 59 Trades in 30 Tagen
- `0x4337e5…26ff` · Kontowert 1’626’060,62 USD · Monatsrendite 2,76 % · Schwankung 0,08 % · 1329 Trades in 30 Tagen
- `0x043a55…9cff` · Kontowert 100’363,99 USD · Monatsrendite 0,48 % · Schwankung 0,03 % · 170 Trades in 30 Tagen
- `0xb3dda0…47ea` · Kontowert 109’882,74 USD · Monatsrendite 4,99 % · Schwankung 0,36 % · 58 Trades in 30 Tagen
- `0x1f7e31…0bc9` · Kontowert 309’062,61 USD · Monatsrendite 2,88 % · Schwankung 0,53 % · 1223 Trades in 30 Tagen
- `0x403d3b…bc16` · Kontowert 140’361,93 USD · Monatsrendite 5,14 % · Schwankung 1,05 % · 95 Trades in 30 Tagen
- `0x16f119…0cbf` · Kontowert 330’645,11 USD · Monatsrendite 1,57 % · Schwankung 0,34 % · 593 Trades in 30 Tagen
- `0x5a50c4…64bd` · Kontowert 188’967,88 USD · Monatsrendite 13,42 % · Schwankung 3,07 % · 1836 Trades in 30 Tagen
- `0xf6c545…64bd` · Kontowert 130’289,78 USD · Monatsrendite 0,13 % · Schwankung 0,03 % · 1340 Trades in 30 Tagen
