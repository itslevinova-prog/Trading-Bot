# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 23.12.2026 09:18 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’144,04 USDT wert (1,44 %, Kursstand 23.12.2026 09:18 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’991,95 USDT | -0,08 % | 2,34 Pp. | 13 | 25,33 USDT | -0,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’999,63 USDT | -0,00 % | 2,42 Pp. | 13 | 49,70 USDT | 0,23× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’341,40 USDT | 3,41 % | 5,84 Pp. | 13 | 69,22 USDT | 4,93× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’012,44 USDT | 0,12 % | -5,57 Pp. | 0 | 1,17 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’020,71 USDT | 0,21 % | -5,48 Pp. | 0 | 1,95 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’992,81 USDT | -0,07 % | -5,76 Pp. | 3 | 2,07 USDT | -10,74× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’988,01 USDT | -0,12 % | -5,81 Pp. | 3 | 3,45 USDT | -10,74× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -3,02 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -15,79 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -19,37 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -3,62 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -4,99 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -8,50 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -3,40 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -6,82 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -9,33 Pp. | 148 | 236,47 USDT | -3,97× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’914,73 USDT | -0,85 % | -4,21 Pp. | 3 | 7,96 USDT | -12,62× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’829,37 USDT | -1,71 % | -5,07 Pp. | 3 | 15,92 USDT | -12,62× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’856,73 USDT | -1,43 % | -4,79 Pp. | 3 | 21,17 USDT | -9,85× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. Alle eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,70283823. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 5,45098355. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 10,95460673. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 47’366,45000000 USDT (23.12.2026 09:18 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 66,48000000 USDT (23.12.2026 09:18 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 47’366,45000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 47’366,45000000 USDT (23.12.2026 09:18 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 66,48000000 USDT (23.12.2026 09:18 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 47’366,45000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/3-prozent**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,04587415. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/5-prozent**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 3,40837011. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/vorsichtig**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,68195042. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/normal**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 5,35817229. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/aggressiv**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 10,44119290. Letzter Kurs 139,58000000 USDT (23.12.2026 09:18 UTC).

## Letzte 15 Trades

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
- **HYPE (Krypto, Binance-Kurs), steigend · d2/vorsichtig**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 2 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 13,81450546, Einsatz 924,19 USDT, geplantes Verlustrisiko 49,99 USDT, Einstiegsgebühr 0,92 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 0,93 USDT, Ergebnis vor Gebühren 5,80 USDT, nach Gebühren 3,95 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d2/normal**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 2 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 27,62518487, Einsatz 1’848,12 USDT, geplantes Verlustrisiko 99,97 USDT, Einstiegsgebühr 1,85 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 1,86 USDT, Ergebnis vor Gebühren 11,60 USDT, nach Gebühren 7,89 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d2/aggressiv**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 2 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 55,23506556, Einsatz 3’695,23 USDT, geplantes Verlustrisiko 199,89 USDT, Einstiegsgebühr 3,70 USDT.
  - Ausstieg 23.12.2026 00:38 UTC. Maximale Haltedauer erreicht. Kurs 67,32000000 USDT, Gebühr 3,72 USDT, Ergebnis vor Gebühren 23,20 USDT, nach Gebühren 15,79 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,03180324, Einsatz 1’499,27 USDT, geplantes Verlustrisiko 50,41 USDT, Einstiegsgebühr 1,50 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 1,55 USDT, Ergebnis vor Gebühren -54,33 USDT, nach Gebühren -57,39 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,06423353, Einsatz 3’028,11 USDT, geplantes Verlustrisiko 101,81 USDT, Einstiegsgebühr 3,03 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 3,14 USDT, Ergebnis vor Gebühren -109,74 USDT, nach Gebühren -115,91 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,01627665, Einsatz 767,32 USDT, geplantes Verlustrisiko 25,80 USDT, Einstiegsgebühr 0,77 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 0,80 USDT, Ergebnis vor Gebühren -27,81 USDT, nach Gebühren -29,37 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · f/3-prozent**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,00636425, Einsatz 300,02 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren -10,87 USDT, nach Gebühren -11,48 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · f/5-prozent**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,01060765, Einsatz 500,07 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren -18,12 USDT, nach Gebühren -19,14 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d2/vorsichtig**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,03155746, Einsatz 1’487,69 USDT, geplantes Verlustrisiko 50,02 USDT, Einstiegsgebühr 1,49 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 1,54 USDT, Ergebnis vor Gebühren -53,91 USDT, nach Gebühren -56,94 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d2/normal**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,06313986, Einsatz 2’976,55 USDT, geplantes Verlustrisiko 100,08 USDT, Einstiegsgebühr 2,98 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 3,08 USDT, Ergebnis vor Gebühren -107,87 USDT, nach Gebühren -113,93 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-23 (UTC).

- `0xea8d61…6059` · Kontowert 252’740,84 USD · Monatsrendite 1,09 % · Schwankung 0,00 % · 91 Trades in 30 Tagen
- `0x1c1473…6cc1` · Kontowert 297’030,16 USD · Monatsrendite 1,07 % · Schwankung 0,00 % · 42 Trades in 30 Tagen
- `0x175587…7070` · Kontowert 146’870,26 USD · Monatsrendite 57,78 % · Schwankung 0,58 % · 328 Trades in 30 Tagen
- `0xf58442…6bc8` · Kontowert 116’100,14 USD · Monatsrendite 0,89 % · Schwankung 0,00 % · 801 Trades in 30 Tagen
- `0xde5b4c…af92` · Kontowert 135’712,24 USD · Monatsrendite 35,70 % · Schwankung 0,49 % · 36 Trades in 30 Tagen
- `0x53ff36…72e1` · Kontowert 172’610,33 USD · Monatsrendite 0,63 % · Schwankung 0,01 % · 278 Trades in 30 Tagen
- `0x3662eb…3ea7` · Kontowert 642’773,13 USD · Monatsrendite 26,50 % · Schwankung 0,68 % · 33 Trades in 30 Tagen
- `0x28c029…2341` · Kontowert 242’723,86 USD · Monatsrendite 7,64 % · Schwankung 0,25 % · 100 Trades in 30 Tagen
- `0x4971b0…0cd0` · Kontowert 1’803’497,03 USD · Monatsrendite 5,87 % · Schwankung 0,29 % · 524 Trades in 30 Tagen
- `0xf65926…a9ff` · Kontowert 131’453,65 USD · Monatsrendite 2,16 % · Schwankung 0,15 % · 76 Trades in 30 Tagen
