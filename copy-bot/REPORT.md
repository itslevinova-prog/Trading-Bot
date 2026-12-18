# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 18.12.2026 01:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’692,98 USDT wert (-3,07 %, Kursstand 18.12.2026 01:06 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’077,88 USDT | 0,78 % | 7,54 Pp. | 10 | 17,31 USDT | 5,50× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’173,21 USDT | 1,73 % | 8,50 Pp. | 10 | 33,51 USDT | 6,17× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’491,72 USDT | 4,92 % | 11,68 Pp. | 10 | 47,01 USDT | 11,46× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -0,99 Pp. | 0 | 0,00 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -0,99 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -0,99 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -0,99 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 10’000,00 USDT | 0,00 % | 1,24 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 10’000,00 USDT | 0,00 % | 1,24 Pp. | 0 | 0,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 10’000,00 USDT | 0,00 % | 1,24 Pp. | 0 | 0,00 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’850,71 USDT | -1,49 % | 1,58 Pp. | 398 | 400,57 USDT | 0,49× |
| a | normal | 8’580,11 USDT | -14,20 % | -11,13 Pp. | 312 | 383,42 USDT | -2,96× |
| a | aggressiv | 8’215,64 USDT | -17,84 % | -14,77 Pp. | 116 | 344,17 USDT | -4,36× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | 0,89 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -0,48 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -3,98 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’428,97 USDT | -5,71 % | 1,05 Pp. | 623 | 437,96 USDT | -0,16× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’093,65 USDT | -9,06 % | -2,30 Pp. | 334 | 245,01 USDT | -2,29× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’826,27 USDT | -11,74 % | -4,97 Pp. | 146 | 232,65 USDT | -3,42× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2**: wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’172,20018371. Letzter Kurs 0,04083000 USDT (18.12.2026 01:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 13’978,53362590. Letzter Kurs 0,04083000 USDT (18.12.2026 01:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’375,74624500. Letzter Kurs 0,04083000 USDT (18.12.2026 01:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’049,10466159. Letzter Kurs 0,77360000 USDT (18.12.2026 01:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 952,92000469. Letzter Kurs 0,58300000 USDT (18.12.2026 01:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 4’075,72659695. Letzter Kurs 0,04083000 USDT (18.12.2026 01:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 4’127,52308853. Letzter Kurs 0,10610000 USDT (18.12.2026 01:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’984,30466871. Letzter Kurs 0,77360000 USDT (18.12.2026 01:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’805,30373293. Letzter Kurs 0,58300000 USDT (18.12.2026 01:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 7’636,47438714. Letzter Kurs 0,04083000 USDT (18.12.2026 01:06 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 5’798,66880523. Letzter Kurs 0,10610000 USDT (18.12.2026 01:06 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 3’835,91873672. Letzter Kurs 0,77360000 USDT (18.12.2026 01:06 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’473,78156017. Letzter Kurs 0,58300000 USDT (18.12.2026 01:06 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 6 × ATR (ATR 497,08571429), Menge 0,01620805, Einsatz 739,24 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 18.12.2026 00:16 UTC. Maximale Haltedauer erreicht. Kurs 45’431,47000000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren 2,88 USDT, nach Gebühren 1,40 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 6 × ATR (ATR 497,08571429), Menge 0,03240045, Einsatz 1’477,76 USDT, geplantes Verlustrisiko 99,69 USDT, Einstiegsgebühr 1,48 USDT.
  - Ausstieg 18.12.2026 00:16 UTC. Maximale Haltedauer erreicht. Kurs 45’431,47000000 USDT, Gebühr 1,47 USDT, Ergebnis vor Gebühren 5,76 USDT, nach Gebühren 2,81 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 6 × ATR (ATR 497,08571429), Menge 0,05976398, Einsatz 2’725,79 USDT, geplantes Verlustrisiko 183,88 USDT, Einstiegsgebühr 2,73 USDT.
  - Ausstieg 18.12.2026 00:16 UTC. Maximale Haltedauer erreicht. Kurs 45’431,47000000 USDT, Gebühr 2,72 USDT, Ergebnis vor Gebühren 10,62 USDT, nach Gebühren 5,18 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 15.12.2026 00:11 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’791,74000000, Hyperliquid-Kurs 45’757,50000000 USDT. Stop 47’282,99714286 USDT aus 3 × ATR (ATR 497,08571429), Menge 0,03099539, Einsatz 1’419,33 USDT, geplantes Verlustrisiko 49,11 USDT, Einstiegsgebühr 1,42 USDT.
  - Ausstieg 18.12.2026 00:11 UTC. Maximale Haltedauer erreicht. Kurs 45’218,85000000 USDT, Gebühr 1,40 USDT, Ergebnis vor Gebühren 17,76 USDT, nach Gebühren 14,94 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 15.12.2026 00:11 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’791,74000000, Hyperliquid-Kurs 45’757,50000000 USDT. Stop 47’282,99714286 USDT aus 3 × ATR (ATR 497,08571429), Menge 0,06134678, Einsatz 2’809,18 USDT, geplantes Verlustrisiko 97,19 USDT, Einstiegsgebühr 2,81 USDT.
  - Ausstieg 18.12.2026 00:11 UTC. Maximale Haltedauer erreicht. Kurs 45’218,85000000 USDT, Gebühr 2,77 USDT, Ergebnis vor Gebühren 35,14 USDT, nach Gebühren 29,56 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 15.12.2026 00:11 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’791,74000000, Hyperliquid-Kurs 45’757,50000000 USDT. Stop 47’282,99714286 USDT aus 3 × ATR (ATR 497,08571429), Menge 0,11907946, Einsatz 5’452,86 USDT, geplantes Verlustrisiko 188,66 USDT, Einstiegsgebühr 5,45 USDT.
  - Ausstieg 18.12.2026 00:11 UTC. Maximale Haltedauer erreicht. Kurs 45’218,85000000 USDT, Gebühr 5,38 USDT, Ergebnis vor Gebühren 68,22 USDT, nach Gebühren 57,38 USDT.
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

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-18 (UTC).

- `0x1e0242…bf24` · Kontowert 117’517,53 USD · Monatsrendite 24,63 % · Schwankung 0,00 % · 889 Trades in 30 Tagen
- `0xfd5f30…46d6` · Kontowert 127’812,30 USD · Monatsrendite 1,88 % · Schwankung 0,00 % · 42 Trades in 30 Tagen
- `0x47f38e…8a82` · Kontowert 243’546,23 USD · Monatsrendite 3,49 % · Schwankung 0,04 % · 477 Trades in 30 Tagen
- `0x6c5387…4cd2` · Kontowert 150’030,81 USD · Monatsrendite 0,51 % · Schwankung 0,01 % · 48 Trades in 30 Tagen
- `0xbc3727…5cf1` · Kontowert 150’610,44 USD · Monatsrendite 0,43 % · Schwankung 0,00 % · 609 Trades in 30 Tagen
- `0x1ad164…e9b9` · Kontowert 13’282’174,55 USD · Monatsrendite 0,68 % · Schwankung 0,02 % · 645 Trades in 30 Tagen
- `0x99d922…1e17` · Kontowert 331’642,35 USD · Monatsrendite 13,41 % · Schwankung 0,42 % · 154 Trades in 30 Tagen
- `0x5dc31a…83e6` · Kontowert 825’409,16 USD · Monatsrendite 4,54 % · Schwankung 0,17 % · 314 Trades in 30 Tagen
- `0xad8c4c…547d` · Kontowert 243’976,85 USD · Monatsrendite 28,60 % · Schwankung 1,39 % · 41 Trades in 30 Tagen
- `0x769209…c591` · Kontowert 928’525,86 USD · Monatsrendite 23,64 % · Schwankung 1,16 % · 368 Trades in 30 Tagen
