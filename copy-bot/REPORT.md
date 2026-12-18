# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 18.12.2026 00:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’659,71 USDT wert (-3,40 %, Kursstand 18.12.2026 00:06 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’083,91 USDT | 0,84 % | 7,92 Pp. | 9 | 16,57 USDT | 5,83× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’185,27 USDT | 1,85 % | 8,94 Pp. | 9 | 32,03 USDT | 6,58× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’513,95 USDT | 5,14 % | 12,22 Pp. | 9 | 44,30 USDT | 12,70× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -0,65 Pp. | 0 | 0,00 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -0,65 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -0,65 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -0,65 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 10’000,00 USDT | 0,00 % | 1,58 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 10’000,00 USDT | 0,00 % | 1,58 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 10’000,00 USDT | 0,00 % | 1,58 Pp. | 0 | 0,00 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’848,66 USDT | -1,51 % | 1,89 Pp. | 398 | 400,57 USDT | 0,49× |
| a | normal | 8’576,62 USDT | -14,23 % | -10,83 Pp. | 312 | 383,42 USDT | -2,96× |
| a | aggressiv | 8’213,55 USDT | -17,86 % | -14,46 Pp. | 116 | 344,17 USDT | -4,36× |
| b | vorsichtig | 9’787,03 USDT | -2,13 % | 1,27 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’655,05 USDT | -3,45 % | -0,05 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’313,45 USDT | -6,87 % | -3,46 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’444,00 USDT | -5,56 % | 1,52 Pp. | 623 | 437,96 USDT | -0,16× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’120,32 USDT | -8,80 % | -1,71 Pp. | 334 | 245,01 USDT | -2,29× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’857,30 USDT | -11,43 % | -4,34 Pp. | 146 | 232,65 USDT | -3,42× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2**: wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’172,20018371. Letzter Kurs 0,04108000 USDT (18.12.2026 00:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 13’978,53362590. Letzter Kurs 0,04108000 USDT (18.12.2026 00:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’375,74624500. Letzter Kurs 0,04108000 USDT (18.12.2026 00:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,03099539. Letzter Kurs 45’104,92000000 USDT (18.12.2026 00:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,06134678. Letzter Kurs 45’104,92000000 USDT (18.12.2026 00:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,11907946. Letzter Kurs 45’104,92000000 USDT (18.12.2026 00:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’049,10466159. Letzter Kurs 0,76820000 USDT (18.12.2026 00:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 952,92000469. Letzter Kurs 0,57600000 USDT (18.12.2026 00:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 4’075,72659695. Letzter Kurs 0,04108000 USDT (18.12.2026 00:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 4’127,52308853. Letzter Kurs 0,10520000 USDT (18.12.2026 00:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’984,30466871. Letzter Kurs 0,76820000 USDT (18.12.2026 00:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’805,30373293. Letzter Kurs 0,57600000 USDT (18.12.2026 00:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 7’636,47438714. Letzter Kurs 0,04108000 USDT (18.12.2026 00:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 5’798,66880523. Letzter Kurs 0,10520000 USDT (18.12.2026 00:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 3’835,91873672. Letzter Kurs 0,76820000 USDT (18.12.2026 00:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’473,78156017. Letzter Kurs 0,57600000 USDT (18.12.2026 00:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,01620805. Letzter Kurs 45’104,92000000 USDT (18.12.2026 00:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,03240045. Letzter Kurs 45’104,92000000 USDT (18.12.2026 00:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,05976398. Letzter Kurs 45’104,92000000 USDT (18.12.2026 00:06 UTC).

## Letzte 15 Trades

- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (ATR 0,00775714), Menge 2’077,28503571, Einsatz 1’555,06 USDT, geplantes Verlustrisiko 51,50 USDT, Einstiegsgebühr 1,56 USDT.
  - Ausstieg 17.12.2026 14:56 UTC. Stop erreicht. Kurs 0,77390000 USDT, Gebühr 1,61 USDT, Ergebnis vor Gebühren -52,56 USDT, nach Gebühren -55,72 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,10597857 USDT aus 3 × ATR (ATR 0,00199286), Menge 8’227,21364771, Einsatz 822,72 USDT, geplantes Verlustrisiko 50,88 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 17.12.2026 14:56 UTC. Stop erreicht. Kurs 0,10670000 USDT, Gebühr 0,88 USDT, Ergebnis vor Gebühren -55,12 USDT, nach Gebühren -56,82 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (ATR 0,00775714), Menge 3’596,29532555, Einsatz 2’692,19 USDT, geplantes Verlustrisiko 89,16 USDT, Einstiegsgebühr 2,69 USDT.
  - Ausstieg 17.12.2026 14:56 UTC. Stop erreicht. Kurs 0,77390000 USDT, Gebühr 2,78 USDT, Ergebnis vor Gebühren -90,99 USDT, nach Gebühren -96,46 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,10597857 USDT aus 3 × ATR (ATR 0,00199286), Menge 860,71912676, Einsatz 86,07 USDT, geplantes Verlustrisiko 5,32 USDT, Einstiegsgebühr 0,09 USDT.
  - Ausstieg 17.12.2026 14:56 UTC. Stop erreicht. Kurs 0,10670000 USDT, Gebühr 0,09 USDT, Ergebnis vor Gebühren -5,77 USDT, nach Gebühren -5,94 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (ATR 0,00775714), Menge 6’780,30239830, Einsatz 5’075,73 USDT, geplantes Verlustrisiko 168,10 USDT, Einstiegsgebühr 5,08 USDT.
  - Ausstieg 17.12.2026 14:56 UTC. Stop erreicht. Kurs 0,77390000 USDT, Gebühr 5,25 USDT, Ergebnis vor Gebühren -171,54 USDT, nach Gebühren -181,86 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,10597857 USDT aus 3 × ATR (ATR 0,00199286), Menge 81,31249597, Einsatz 8,13 USDT, geplantes Verlustrisiko 0,50 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 17.12.2026 14:56 UTC. Stop erreicht. Kurs 0,10670000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,54 USDT, nach Gebühren -0,56 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,56692857 USDT aus 3 × ATR (ATR 0,00864286), Menge 1’908,23226797, Einsatz 1’032,35 USDT, geplantes Verlustrisiko 51,59 USDT, Einstiegsgebühr 1,03 USDT.
  - Ausstieg 17.12.2026 12:01 UTC. Stop erreicht. Kurs 0,56900000 USDT, Gebühr 1,09 USDT, Ergebnis vor Gebühren -53,43 USDT, nach Gebühren -55,55 USDT.
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,54100000, Hyperliquid-Kurs 0,54059000 USDT. Stop 0,56692857 USDT aus 3 × ATR (ATR 0,00864286), Menge 3’305,33457727, Einsatz 1’788,19 USDT, geplantes Verlustrisiko 89,36 USDT, Einstiegsgebühr 1,79 USDT.
  - Ausstieg 17.12.2026 12:01 UTC. Stop erreicht. Kurs 0,56900000 USDT, Gebühr 1,88 USDT, Ergebnis vor Gebühren -92,55 USDT, nach Gebühren -96,22 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 21:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 43’767,99000000, Hyperliquid-Kurs 43’752,50000000 USDT. Stop 47’273,31428571 USDT aus 6 × ATR (ATR 584,22071429), Menge 0,00524045, Einsatz 229,36 USDT, geplantes Verlustrisiko 18,85 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 17.12.2026 11:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 45’728,84000000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren -10,28 USDT, nach Gebühren -10,74 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12958571 USDT aus 6 × ATR (ATR 0,00121429), Menge 6’657,19098557, Einsatz 814,17 USDT, geplantes Verlustrisiko 50,18 USDT, Einstiegsgebühr 0,81 USDT.
  - Ausstieg 17.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 0,12650000 USDT, Gebühr 0,84 USDT, Ergebnis vor Gebühren -27,96 USDT, nach Gebühren -29,62 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12958571 USDT aus 6 × ATR (ATR 0,00121429), Menge 403,77384891, Einsatz 49,38 USDT, geplantes Verlustrisiko 3,04 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 17.12.2026 09:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen, d2: siehe Regel). Kurs 0,12650000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -1,70 USDT, nach Gebühren -1,80 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (ATR 0,00121429), Menge 13’044,62511696, Einsatz 1’595,36 USDT, geplantes Verlustrisiko 50,76 USDT, Einstiegsgebühr 1,60 USDT.
  - Ausstieg 17.12.2026 09:31 UTC. Stop erreicht. Kurs 0,12630000 USDT, Gebühr 1,65 USDT, Ergebnis vor Gebühren -52,18 USDT, nach Gebühren -55,42 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (ATR 0,00121429), Menge 40,30207650, Einsatz 4,93 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 09:31 UTC. Stop erreicht. Kurs 0,12630000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,16 USDT, nach Gebühren -0,17 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (ATR 0,00121429), Menge 11,05225528, Einsatz 1,35 USDT, geplantes Verlustrisiko 0,04 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 09:31 UTC. Stop erreicht. Kurs 0,12630000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,04 USDT, nach Gebühren -0,05 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 0,09990000, Hyperliquid-Kurs 0,09990700 USDT. Stop 0,11044286 USDT aus 6 × ATR (ATR 0,00175714), Menge 4’695,42283868, Einsatz 469,07 USDT, geplantes Verlustrisiko 50,49 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 17.12.2026 08:36 UTC. Stop erreicht. Kurs 0,11070000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren -50,71 USDT, nach Gebühren -51,70 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-17 (UTC).

Die Auswahl für 2026-12-18 (UTC) läuft. 3 von 10 Konten bereits bestätigt.

- `0x0d5d1c…de2a` · Kontowert 117’318,13 USD · Monatsrendite 89,18 % · Schwankung 0,00 % · 68 Trades in 30 Tagen
- `0xc6fb21…f115` · Kontowert 118’120,95 USD · Monatsrendite 18,12 % · Schwankung 0,00 % · 40 Trades in 30 Tagen
- `0xda3bb6…2e0b` · Kontowert 10’412’560,54 USD · Monatsrendite 0,41 % · Schwankung 0,00 % · 91 Trades in 30 Tagen
- `0x589e6f…0ced` · Kontowert 129’454,67 USD · Monatsrendite 52,46 % · Schwankung 2,56 % · 124 Trades in 30 Tagen
- `0x988e96…7d34` · Kontowert 201’228,42 USD · Monatsrendite 0,59 % · Schwankung 0,04 % · 121 Trades in 30 Tagen
- `0x135442…117c` · Kontowert 109’996,71 USD · Monatsrendite 1,47 % · Schwankung 0,10 % · 176 Trades in 30 Tagen
- `0x12c54c…4f53` · Kontowert 102’235,02 USD · Monatsrendite 44,70 % · Schwankung 7,17 % · 230 Trades in 30 Tagen
- `0xb2b8a3…e298` · Kontowert 105’511,50 USD · Monatsrendite 9,00 % · Schwankung 1,72 % · 1302 Trades in 30 Tagen
- `0x25a789…2c3d` · Kontowert 105’553,29 USD · Monatsrendite 6,05 % · Schwankung 1,19 % · 61 Trades in 30 Tagen
- `0x7dc57e…ce8b` · Kontowert 199’093,39 USD · Monatsrendite 33,79 % · Schwankung 7,16 % · 107 Trades in 30 Tagen
