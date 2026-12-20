# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 20.12.2026 00:33 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’046,67 USDT wert (0,47 %, Kursstand 20.12.2026 00:33 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’077,88 USDT | 0,78 % | 4,14 Pp. | 10 | 17,31 USDT | 5,50× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’173,21 USDT | 1,73 % | 5,09 Pp. | 10 | 33,51 USDT | 6,17× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’491,72 USDT | 4,92 % | 8,28 Pp. | 10 | 47,01 USDT | 11,46× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -4,68 Pp. | 0 | 0,00 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -4,68 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -4,68 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -4,68 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 10’000,00 USDT | 0,00 % | -2,37 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 10’000,00 USDT | 0,00 % | -2,37 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 10’000,00 USDT | 0,00 % | -2,37 Pp. | 0 | 0,00 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -2,05 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -14,81 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -18,40 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -2,65 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -4,01 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -7,52 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -2,46 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -5,88 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -8,39 Pp. | 148 | 236,47 USDT | -3,97× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2**: wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

Aktuell ist keine Position offen.

## Letzte 15 Trades

- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,11195714 USDT aus 6 × ATR (ATR 0,00199286), Menge 4’127,52308853, Einsatz 412,75 USDT, geplantes Verlustrisiko 50,23 USDT, Einstiegsgebühr 0,41 USDT.
  - Ausstieg 18.12.2026 18:16 UTC. Maximale Haltedauer erreicht. Kurs 0,10780000 USDT, Gebühr 0,44 USDT, Ergebnis vor Gebühren -32,19 USDT, nach Gebühren -33,05 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,11195714 USDT aus 6 × ATR (ATR 0,00199286), Menge 5’798,66880523, Einsatz 579,87 USDT, geplantes Verlustrisiko 70,56 USDT, Einstiegsgebühr 0,58 USDT.
  - Ausstieg 18.12.2026 18:16 UTC. Maximale Haltedauer erreicht. Kurs 0,10780000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren -45,23 USDT, nach Gebühren -46,43 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 12:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,04779000, Hyperliquid-Kurs 0,04781000 USDT. Stop 0,05386500 USDT aus 3 × ATR (ATR 0,00202500), Menge 8’172,20018371, Einsatz 390,55 USDT, geplantes Verlustrisiko 50,48 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 18.12.2026 12:46 UTC. Maximale Haltedauer erreicht. Kurs 0,04184000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren 48,62 USDT, nach Gebühren 47,89 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 12:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,04779000, Hyperliquid-Kurs 0,04781000 USDT. Stop 0,05386500 USDT aus 3 × ATR (ATR 0,00202500), Menge 13’978,53362590, Einsatz 668,03 USDT, geplantes Verlustrisiko 86,34 USDT, Einstiegsgebühr 0,67 USDT.
  - Ausstieg 18.12.2026 12:46 UTC. Maximale Haltedauer erreicht. Kurs 0,04184000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren 83,17 USDT, nach Gebühren 81,92 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 12:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,04779000, Hyperliquid-Kurs 0,04781000 USDT. Stop 0,05386500 USDT aus 3 × ATR (ATR 0,00202500), Menge 8’375,74624500, Einsatz 400,28 USDT, geplantes Verlustrisiko 51,73 USDT, Einstiegsgebühr 0,40 USDT.
  - Ausstieg 18.12.2026 12:46 UTC. Maximale Haltedauer erreicht. Kurs 0,04184000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren 49,84 USDT, nach Gebühren 49,08 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 12:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,04779000, Hyperliquid-Kurs 0,04781000 USDT. Stop 0,05994000 USDT aus 6 × ATR (ATR 0,00202500), Menge 4’075,72659695, Einsatz 194,78 USDT, geplantes Verlustrisiko 49,96 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 18.12.2026 12:46 UTC. Maximale Haltedauer erreicht. Kurs 0,04184000 USDT, Gebühr 0,17 USDT, Ergebnis vor Gebühren 24,25 USDT, nach Gebühren 23,89 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 12:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,04779000, Hyperliquid-Kurs 0,04781000 USDT. Stop 0,05994000 USDT aus 6 × ATR (ATR 0,00202500), Menge 7’636,47438714, Einsatz 364,95 USDT, geplantes Verlustrisiko 93,61 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 18.12.2026 12:46 UTC. Maximale Haltedauer erreicht. Kurs 0,04184000 USDT, Gebühr 0,32 USDT, Ergebnis vor Gebühren 45,44 USDT, nach Gebühren 44,75 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,59285714 USDT aus 6 × ATR (ATR 0,00864286), Menge 952,92000469, Einsatz 515,53 USDT, geplantes Verlustrisiko 50,50 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 18.12.2026 04:01 UTC. Maximale Haltedauer erreicht. Kurs 0,58100000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren -38,12 USDT, nach Gebühren -39,19 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,59285714 USDT aus 6 × ATR (ATR 0,00864286), Menge 1’805,30373293, Einsatz 976,67 USDT, geplantes Verlustrisiko 95,66 USDT, Einstiegsgebühr 0,98 USDT.
  - Ausstieg 18.12.2026 04:01 UTC. Maximale Haltedauer erreicht. Kurs 0,58100000 USDT, Gebühr 1,05 USDT, Ergebnis vor Gebühren -72,21 USDT, nach Gebühren -74,24 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,59285714 USDT aus 6 × ATR (ATR 0,00864286), Menge 1’473,78156017, Einsatz 797,32 USDT, geplantes Verlustrisiko 78,10 USDT, Einstiegsgebühr 0,80 USDT.
  - Ausstieg 18.12.2026 04:01 UTC. Maximale Haltedauer erreicht. Kurs 0,58100000 USDT, Gebühr 0,86 USDT, Ergebnis vor Gebühren -58,95 USDT, nach Gebühren -60,60 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,79514286 USDT aus 6 × ATR (ATR 0,00775714), Menge 1’049,10466159, Einsatz 785,36 USDT, geplantes Verlustrisiko 50,45 USDT, Einstiegsgebühr 0,79 USDT.
  - Ausstieg 18.12.2026 01:16 UTC. Maximale Haltedauer erreicht. Kurs 0,77370000 USDT, Gebühr 0,81 USDT, Ergebnis vor Gebühren -26,33 USDT, nach Gebühren -27,93 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,79514286 USDT aus 6 × ATR (ATR 0,00775714), Menge 1’984,30466871, Einsatz 1’485,45 USDT, geplantes Verlustrisiko 95,42 USDT, Einstiegsgebühr 1,49 USDT.
  - Ausstieg 18.12.2026 01:16 UTC. Maximale Haltedauer erreicht. Kurs 0,77370000 USDT, Gebühr 1,54 USDT, Ergebnis vor Gebühren -49,81 USDT, nach Gebühren -52,83 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,79514286 USDT aus 6 × ATR (ATR 0,00775714), Menge 3’835,91873672, Einsatz 2’871,57 USDT, geplantes Verlustrisiko 184,46 USDT, Einstiegsgebühr 2,87 USDT.
  - Ausstieg 18.12.2026 01:16 UTC. Maximale Haltedauer erreicht. Kurs 0,77370000 USDT, Gebühr 2,97 USDT, Ergebnis vor Gebühren -96,28 USDT, nach Gebühren -102,12 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 6 × ATR (ATR 497,08571429), Menge 0,01620805, Einsatz 739,24 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 18.12.2026 00:16 UTC. Maximale Haltedauer erreicht. Kurs 45’431,47000000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren 2,88 USDT, nach Gebühren 1,40 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 6 × ATR (ATR 497,08571429), Menge 0,03240045, Einsatz 1’477,76 USDT, geplantes Verlustrisiko 99,69 USDT, Einstiegsgebühr 1,48 USDT.
  - Ausstieg 18.12.2026 00:16 UTC. Maximale Haltedauer erreicht. Kurs 45’431,47000000 USDT, Gebühr 1,47 USDT, Ergebnis vor Gebühren 5,76 USDT, nach Gebühren 2,81 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-19 (UTC).

Die Auswahl für 2026-12-20 (UTC) läuft. 9 von 10 Konten bereits bestätigt.

- `0xfbba5b…8149` · Kontowert 525’380,63 USD · Monatsrendite 5,09 % · Schwankung 0,21 % · 457 Trades in 30 Tagen
- `0xc9272f…059b` · Kontowert 206’892,21 USD · Monatsrendite 54,04 % · Schwankung 3,26 % · 136 Trades in 30 Tagen
- `0xa67792…f61b` · Kontowert 153’043,48 USD · Monatsrendite 1,90 % · Schwankung 0,15 % · 1732 Trades in 30 Tagen
- `0x5c6a1d…0ec7` · Kontowert 107’628,53 USD · Monatsrendite 17,23 % · Schwankung 2,27 % · 63 Trades in 30 Tagen
- `0xce47c6…090e` · Kontowert 536’242,78 USD · Monatsrendite 17,22 % · Schwankung 2,42 % · 1276 Trades in 30 Tagen
- `0x2ed00e…b850` · Kontowert 162’540,22 USD · Monatsrendite 29,57 % · Schwankung 4,26 % · 46 Trades in 30 Tagen
- `0xc5069a…f14f` · Kontowert 101’582,96 USD · Monatsrendite 1,55 % · Schwankung 0,23 % · 1028 Trades in 30 Tagen
- `0xa8a5fc…7ae0` · Kontowert 477’558,83 USD · Monatsrendite 18,51 % · Schwankung 3,21 % · 103 Trades in 30 Tagen
- `0xa341a9…15c4` · Kontowert 143’181,45 USD · Monatsrendite 3,04 % · Schwankung 0,54 % · 34 Trades in 30 Tagen
- `0xa5a13b…5089` · Kontowert 124’774,77 USD · Monatsrendite 18,94 % · Schwankung 3,45 % · 30 Trades in 30 Tagen
