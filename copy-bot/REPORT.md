# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 23.12.2026 00:03 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’294,56 USDT wert (2,95 %, Kursstand 23.12.2026 00:03 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’008,13 USDT | 0,08 % | 1,06 Pp. | 12 | 24,39 USDT | -0,32× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’032,29 USDT | 0,32 % | 1,30 Pp. | 12 | 47,81 USDT | -0,01× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’408,74 USDT | 4,09 % | 5,06 Pp. | 12 | 65,32 USDT | 5,17× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’021,16 USDT | 0,21 % | -7,05 Pp. | 0 | 1,17 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’035,25 USDT | 0,35 % | -6,91 Pp. | 0 | 1,95 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’998,05 USDT | -0,02 % | -7,28 Pp. | 2 | 1,77 USDT | -17,70× |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’996,75 USDT | -0,03 % | -7,29 Pp. | 2 | 2,95 USDT | -17,70× |

### Stillgelegt (seit 16.12.2026, d2 seit 22.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -4,52 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -17,29 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -20,88 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -5,12 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -6,49 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -10,00 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -4,85 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -8,26 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -10,77 Pp. | 148 | 236,47 USDT | -3,97× |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’930,78 USDT | -0,69 % | -5,58 Pp. | 2 | 7,03 USDT | -17,70× |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’861,48 USDT | -1,39 % | -6,28 Pp. | 2 | 14,06 USDT | -17,70× |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’920,91 USDT | -0,79 % | -5,68 Pp. | 2 | 17,45 USDT | -17,62× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2** (stillgelegt seit 22.12.2026): wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026, d2 seit 22.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. d2 macht dieselben Einstiege wie d, sein früherer Ausstieg schnitt im Ausstiegs-Labor schlechter ab. Alle eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **HYPE (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 13,92209680. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,70283823. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 28,10369287. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 5,45098355. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 57,95108149. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 10,95460673. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 48’069,29000000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 48’069,29000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 2,04547537. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 48’069,29000000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 48’069,29000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**. Einstieg 22.12.2026 00:18 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 3,40726237. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 4,48417040. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/3-prozent**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,04587415. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 7,47346786. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/5-prozent**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 3,40837011. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 13,81450546. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/vorsichtig**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 2,68195042. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 27,62518487. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/normal**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 5,35817229. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 55,23506556. Letzter Kurs 68,41000000 USDT (23.12.2026 00:03 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d2/aggressiv**. Einstieg 22.12.2026 00:18 UTC, Stop 164,88785714 USDT aus 6 × ATR, Menge 10,44119290. Letzter Kurs 139,55500000 USDT (23.12.2026 00:03 UTC).

## Letzte 15 Trades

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
- **BTC (Krypto, Binance-Kurs), fallend · d2/aggressiv**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,01551381, Einsatz 731,35 USDT, geplantes Verlustrisiko 24,59 USDT, Einstiegsgebühr 0,73 USDT.
  - Ausstieg 22.12.2026 22:18 UTC. Stop erreicht. Kurs 48’850,63000000 USDT, Gebühr 0,76 USDT, Ergebnis vor Gebühren -26,50 USDT, nach Gebühren -27,99 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 2,70283823, Einsatz 396,09 USDT, geplantes Verlustrisiko 50,34 USDT, Einstiegsgebühr 0,36 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 5,45098355, Einsatz 798,81 USDT, geplantes Verlustrisiko 101,51 USDT, Einstiegsgebühr 0,72 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 10,95460673, Einsatz 1’605,34 USDT, geplantes Verlustrisiko 204,01 USDT, Einstiegsgebühr 1,44 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/3-prozent**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 3,05714286), Menge 2,04547537, Einsatz 299,75 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,27 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · e/5-prozent**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 3,05714286), Menge 3,40726237, Einsatz 499,32 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,45 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/3-prozent**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 2,04587415, Einsatz 299,81 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,27 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · f/5-prozent**
  - Einstieg 22.12.2026 00:18 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x237bfb…9f4b`, `0x281752…69db`, `0xbe993a…d3cf`). Beim Folgecheck: Hyperliquid-Kurs 146,54500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 164,88785714 USDT aus 6 × ATR (ATR 3,05714286), Menge 3,40837011, Einsatz 499,48 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,45 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-22 (UTC).

Die Auswahl für 2026-12-23 (UTC) läuft. 0 von 10 Konten bereits bestätigt.

- `0xbe993a…d3cf` · Kontowert 219’451,87 USD · Monatsrendite 9,72 % · Schwankung 0,01 % · 1449 Trades in 30 Tagen
- `0xb58027…7c45` · Kontowert 512’083,12 USD · Monatsrendite 2,41 % · Schwankung 0,01 % · 1770 Trades in 30 Tagen
- `0x43eadf…3eb4` · Kontowert 645’663,82 USD · Monatsrendite 13,77 % · Schwankung 0,78 % · 31 Trades in 30 Tagen
- `0x281752…69db` · Kontowert 105’950,40 USD · Monatsrendite 0,76 % · Schwankung 0,07 % · 32 Trades in 30 Tagen
- `0xc492fd…7a41` · Kontowert 1’328’442,41 USD · Monatsrendite 6,65 % · Schwankung 0,85 % · 1869 Trades in 30 Tagen
- `0x237bfb…9f4b` · Kontowert 194’758,63 USD · Monatsrendite 10,74 % · Schwankung 1,37 % · 69 Trades in 30 Tagen
- `0x0b4688…36de` · Kontowert 106’822,36 USD · Monatsrendite 39,87 % · Schwankung 5,27 % · 81 Trades in 30 Tagen
- `0xba3b5b…0a1e` · Kontowert 543’538,99 USD · Monatsrendite 20,70 % · Schwankung 4,31 % · 31 Trades in 30 Tagen
- `0xd80c11…c2a8` · Kontowert 229’813,92 USD · Monatsrendite 6,36 % · Schwankung 1,52 % · 52 Trades in 30 Tagen
- `0x4d41b5…8f4b` · Kontowert 303’773,53 USD · Monatsrendite 65,87 % · Schwankung 16,14 % · 95 Trades in 30 Tagen
