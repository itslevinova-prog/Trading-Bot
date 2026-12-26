# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 26.12.2026 00:03 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’682,43 USDT wert (6,82 %, Kursstand 26.12.2026 00:03 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’938,11 USDT | -0,62 % | -3,37 Pp. | 14 | 27,53 USDT | -1,20× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’891,14 USDT | -1,09 % | -3,84 Pp. | 14 | 54,09 USDT | -0,95× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’122,78 USDT | 1,23 % | -1,53 Pp. | 14 | 78,18 USDT | 3,04× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’986,21 USDT | -0,14 % | -11,44 Pp. | 0 | 1,74 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’977,04 USDT | -0,23 % | -11,53 Pp. | 0 | 2,90 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’955,92 USDT | -0,44 % | -11,74 Pp. | 4 | 3,23 USDT | -17,60× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’926,54 USDT | -0,73 % | -12,04 Pp. | 4 | 5,38 USDT | -17,60× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -8,40 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -21,17 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -24,76 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -9,00 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -10,37 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -13,88 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -8,58 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -11,99 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -14,50 Pp. | 148 | 236,47 USDT | -3,97× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’893,39 USDT | -1,07 % | -9,91 Pp. | 4 | 8,31 USDT | -11,82× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’786,73 USDT | -2,13 % | -10,98 Pp. | 4 | 16,63 USDT | -11,83× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’773,64 USDT | -2,26 % | -11,11 Pp. | 4 | 22,55 USDT | -9,04× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. Alle eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/vorsichtig**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 1,02625037. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,01436617. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,35931975. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/normal**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 2,04618022. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,02859569. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,71517087. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · d/aggressiv**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 4,20164172. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,05852780. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 1,46355707. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 69,93000000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 158,01500000 USDT (26.12.2026 00:03 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/3-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,33837413. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,37163249. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 69,93000000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 158,01500000 USDT (26.12.2026 00:03 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · e/5-prozent**. Einstieg 24.12.2026 00:48 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,56367219. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 25.12.2026 00:33 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,61900522. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/3-prozent**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 0,33742122. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,00607117. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,37026339. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).
- **xyz:SKHX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · f/5-prozent**. Einstieg 24.12.2026 00:48 UTC, Stop 838,97428571 USDT aus 6 × ATR, Menge 0,56102497. Letzter Kurs 871,55500000 USDT (26.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 45’823,87714286 USDT aus 6 × ATR, Menge 0,01008761. Letzter Kurs 49’880,40000000 USDT (26.12.2026 00:03 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 25.12.2026 00:33 UTC, Stop 669,70000000 USDT aus 6 × ATR, Menge 0,61520234. Letzter Kurs 810,20000000 USDT (26.12.2026 00:03 UTC).

## Letzte 15 Trades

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
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x282b57…992c`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 49’187,61000000, Hyperliquid-Kurs 49’153,50000000 USDT. Stop 45’823,87714286 USDT aus 6 × ATR (ATR 560,62214286), Menge 0,01008761, Einsatz 496,19 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 25.12.2026 00:33 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x0b4688…36de`, `0x316aa4…9532`, `0x7c913b…26bb`). Beim Folgecheck: Binance-Kurs 806,50000000, Hyperliquid-Kurs 807,05000000 USDT. Stop 669,70000000 USDT aus 6 × ATR (ATR 22,80000000), Menge 0,61520234, Einsatz 496,16 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 2,70283823, Einsatz 396,09 USDT, geplantes Verlustrisiko 50,34 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 25.12.2026 00:18 UTC. Maximale Haltedauer erreicht. Kurs 157,40500000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren -29,35 USDT, nach Gebühren -30,09 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 5,45098355, Einsatz 798,81 USDT, geplantes Verlustrisiko 101,51 USDT, Einstiegsgebühr 0,72 USDT.
  - Ausstieg 25.12.2026 00:18 UTC. Maximale Haltedauer erreicht. Kurs 157,40500000 USDT, Gebühr 0,77 USDT, Ergebnis vor Gebühren -59,20 USDT, nach Gebühren -60,69 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 10,95460673, Einsatz 1’605,34 USDT, geplantes Verlustrisiko 204,01 USDT, Einstiegsgebühr 1,44 USDT.
  - Ausstieg 25.12.2026 00:18 UTC. Maximale Haltedauer erreicht. Kurs 157,40500000 USDT, Gebühr 1,55 USDT, Ergebnis vor Gebühren -118,97 USDT, nach Gebühren -121,96 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-25 (UTC).

Die Auswahl für 2026-12-26 (UTC) läuft. 0 von 10 Konten bereits bestätigt.

- `0x3ba064…33c7` · Kontowert 102’314,41 USD · Monatsrendite 2,89 % · Schwankung 0,19 % · 36 Trades in 30 Tagen
- `0x0b4688…36de` · Kontowert 240’181,28 USD · Monatsrendite 79,81 % · Schwankung 5,78 % · 137 Trades in 30 Tagen
- `0x316aa4…9532` · Kontowert 119’617,53 USD · Monatsrendite 101,33 % · Schwankung 12,40 % · 115 Trades in 30 Tagen
- `0x012396…50af` · Kontowert 175’782,25 USD · Monatsrendite 15,59 % · Schwankung 1,99 % · 160 Trades in 30 Tagen
- `0x282b57…992c` · Kontowert 242’088,97 USD · Monatsrendite 15,73 % · Schwankung 2,27 % · 66 Trades in 30 Tagen
- `0xbf53e4…d3a1` · Kontowert 319’479,86 USD · Monatsrendite 6,68 % · Schwankung 0,97 % · 31 Trades in 30 Tagen
- `0x76f114…beaa` · Kontowert 1’591’042,25 USD · Monatsrendite 6,09 % · Schwankung 0,98 % · 1770 Trades in 30 Tagen
- `0x7c913b…26bb` · Kontowert 926’050,23 USD · Monatsrendite 7,75 % · Schwankung 1,27 % · 417 Trades in 30 Tagen
- `0x4c3d48…17fc` · Kontowert 7’724’950,22 USD · Monatsrendite 4,83 % · Schwankung 0,83 % · 80 Trades in 30 Tagen
- `0xbe58e6…3455` · Kontowert 793’456,06 USD · Monatsrendite 30,41 % · Schwankung 5,28 % · 35 Trades in 30 Tagen
