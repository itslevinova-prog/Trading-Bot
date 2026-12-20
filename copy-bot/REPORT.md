# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 20.12.2026 05:53 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’940,57 USDT wert (-0,59 %, Kursstand 20.12.2026 05:53 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’044,84 USDT | 0,45 % | 4,83 Pp. | 10 | 19,64 USDT | 5,50× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’106,51 USDT | 1,07 % | 5,45 Pp. | 10 | 38,20 USDT | 6,17× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’354,15 USDT | 3,54 % | 7,92 Pp. | 10 | 56,70 USDT | 11,46× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’991,20 USDT | -0,09 % | -3,66 Pp. | 0 | 0,60 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’985,34 USDT | -0,15 % | -3,72 Pp. | 0 | 1,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 9’991,20 USDT | -0,09 % | -3,66 Pp. | 0 | 0,60 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 9’985,34 USDT | -0,15 % | -3,72 Pp. | 0 | 1,00 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 9’967,21 USDT | -0,33 % | -1,61 Pp. | 0 | 2,31 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 9’934,43 USDT | -0,66 % | -1,94 Pp. | 0 | 4,62 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’868,88 USDT | -1,31 % | -2,60 Pp. | 0 | 9,23 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -0,98 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -13,75 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -17,34 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -1,58 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -2,95 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -6,46 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -1,44 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -4,86 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -7,37 Pp. | 148 | 236,47 USDT | -3,97× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2**: wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,02972156. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 13,92209680. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,06000542. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 28,10369287. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,12376816. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 57,95108149. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,00638997. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 4,48417040. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,01064995. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 7,47346786. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d2/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,02949187. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 13,81450546. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d2/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,05898373. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 27,62518487. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d2/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,11796747. Letzter Kurs 46’416,37000000 USDT (20.12.2026 05:53 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 55,23506556. Letzter Kurs 65,83000000 USDT (20.12.2026 05:53 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. Stop 45’345,50142857 USDT aus 6 × ATR (ATR 267,18142857), Menge 0,02972156, Einsatz 1’395,39 USDT, geplantes Verlustrisiko 50,39 USDT, Einstiegsgebühr 1,40 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 13,92209680, Einsatz 931,39 USDT, geplantes Verlustrisiko 50,38 USDT, Einstiegsgebühr 0,93 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. Stop 45’345,50142857 USDT aus 6 × ATR (ATR 267,18142857), Menge 0,06000542, Einsatz 2’817,17 USDT, geplantes Verlustrisiko 101,73 USDT, Einstiegsgebühr 2,82 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 28,10369287, Einsatz 1’880,14 USDT, geplantes Verlustrisiko 101,70 USDT, Einstiegsgebühr 1,88 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. Stop 45’345,50142857 USDT aus 6 × ATR (ATR 267,18142857), Menge 0,12376816, Einsatz 5’810,74 USDT, geplantes Verlustrisiko 209,83 USDT, Einstiegsgebühr 5,81 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 57,95108149, Einsatz 3’876,93 USDT, geplantes Verlustrisiko 209,72 USDT, Einstiegsgebühr 3,88 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 267,18142857), Menge 0,00638997, Einsatz 300,00 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 0,58142857), Menge 4,48417040, Einsatz 299,99 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 267,18142857), Menge 0,01064995, Einsatz 500,00 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 0,58142857), Menge 7,47346786, Einsatz 499,98 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. Stop 45’345,50142857 USDT aus 6 × ATR (ATR 267,18142857), Menge 0,00638997, Einsatz 300,00 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · f/3-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 4,48417040, Einsatz 299,99 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. Stop 45’345,50142857 USDT aus 6 × ATR (ATR 267,18142857), Menge 0,01064995, Einsatz 500,00 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **HYPE (Krypto, Binance-Kurs), steigend · f/5-prozent**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x183d8f…9935`, `0x7c913b…26bb`, `0xa31205…578b`). Beim Folgecheck: Binance-Kurs 66,90000000, Hyperliquid-Kurs 66,85250000 USDT. Stop 63,41142857 USDT aus 6 × ATR (ATR 0,58142857), Menge 7,47346786, Einsatz 499,98 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d2/vorsichtig**
  - Einstieg 20.12.2026 00:38 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 2 verlangt (`0x7c913b…26bb`, `0x9a12c7…ebad`, `0xdf19d8…859f`). Beim Folgecheck: Binance-Kurs 46’948,59000000, Hyperliquid-Kurs 46’934,50000000 USDT. Stop 45’345,50142857 USDT aus 6 × ATR (ATR 267,18142857), Menge 0,02949187, Einsatz 1’384,60 USDT, geplantes Verlustrisiko 50,00 USDT, Einstiegsgebühr 1,38 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-20 (UTC).

- `0xdf19d8…859f` · Kontowert 1’081’181,52 USD · Monatsrendite 79,08 % · Schwankung 1,28 % · 44 Trades in 30 Tagen
- `0x183d8f…9935` · Kontowert 207’178,03 USD · Monatsrendite 0,84 % · Schwankung 0,02 % · 71 Trades in 30 Tagen
- `0x76f114…beaa` · Kontowert 1’393’311,01 USD · Monatsrendite 3,22 % · Schwankung 0,35 % · 1823 Trades in 30 Tagen
- `0xa31205…578b` · Kontowert 524’228,36 USD · Monatsrendite 2,38 % · Schwankung 0,48 % · 1729 Trades in 30 Tagen
- `0x7c913b…26bb` · Kontowert 872’956,72 USD · Monatsrendite 3,76 % · Schwankung 0,77 % · 680 Trades in 30 Tagen
- `0x7e286a…94cd` · Kontowert 631’947,50 USD · Monatsrendite 1,61 % · Schwankung 0,37 % · 1019 Trades in 30 Tagen
- `0x1e0242…bf24` · Kontowert 122’102,24 USD · Monatsrendite 8,64 % · Schwankung 2,02 % · 978 Trades in 30 Tagen
- `0x9a12c7…ebad` · Kontowert 1’029’819,49 USD · Monatsrendite 11,32 % · Schwankung 2,66 % · 58 Trades in 30 Tagen
- `0xfd5f30…46d6` · Kontowert 135’067,96 USD · Monatsrendite 7,66 % · Schwankung 1,84 % · 67 Trades in 30 Tagen
- `0xf65926…a9ff` · Kontowert 130’197,53 USD · Monatsrendite 1,80 % · Schwankung 0,44 % · 76 Trades in 30 Tagen
