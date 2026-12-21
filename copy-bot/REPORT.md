# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 21.12.2026 00:08 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’942,01 USDT wert (-0,58 %, Kursstand 21.12.2026 00:08 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’082,84 USDT | 0,83 % | 5,20 Pp. | 10 | 21,13 USDT | 5,50× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’183,24 USDT | 1,83 % | 6,20 Pp. | 10 | 41,23 USDT | 6,17× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’434,30 USDT | 4,34 % | 8,71 Pp. | 10 | 57,47 USDT | 11,46× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,81 USDT | 0,01 % | -3,58 Pp. | 0 | 0,90 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’001,35 USDT | 0,01 % | -3,57 Pp. | 0 | 1,50 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,81 USDT | 0,01 % | -3,58 Pp. | 0 | 0,90 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’001,35 USDT | 0,01 % | -3,57 Pp. | 0 | 1,50 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | vorsichtig | 10’004,92 USDT | 0,05 % | -1,25 Pp. | 0 | 3,80 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | normal | 10’009,85 USDT | 0,10 % | -1,20 Pp. | 0 | 7,59 USDT | — |
| d2 (ab 17.12.2026 12:31 UTC) | aggressiv | 9’945,27 USDT | -0,55 % | -1,85 Pp. | 0 | 9,96 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’842,11 USDT | -1,58 % | -1,00 Pp. | 399 | 400,92 USDT | 0,61× |
| a | normal | 8’565,41 USDT | -14,35 % | -13,77 Pp. | 313 | 384,00 USDT | -2,74× |
| a | aggressiv | 8’206,83 USDT | -17,93 % | -17,35 Pp. | 117 | 344,52 USDT | -4,20× |
| b | vorsichtig | 9’782,09 USDT | -2,18 % | -1,60 Pp. | 14 | 42,56 USDT | -4,12× |
| b | normal | 9’645,29 USDT | -3,55 % | -2,97 Pp. | 14 | 67,38 USDT | -4,26× |
| b | aggressiv | 9’294,50 USDT | -7,06 % | -6,48 Pp. | 12 | 111,89 USDT | -5,31× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’417,66 USDT | -5,82 % | -1,46 Pp. | 627 | 439,94 USDT | -0,32× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’075,97 USDT | -9,24 % | -4,87 Pp. | 338 | 248,54 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 8’825,01 USDT | -11,75 % | -7,38 Pp. | 148 | 236,47 USDT | -3,97× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d2**: wie d (gleicher Einstieg, gleiche Grösse), aber anderer Ausstieg aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Hälfte draussen + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,02972156. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 13,92209680. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,03180324. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,06000542. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 28,10369287. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,06423353. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,12376816. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 57,95108149. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,01627665. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00638997. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/3-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 4,48417040. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,00636425. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01064995. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · e/5-prozent**. Einstieg 20.12.2026 00:38 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 7,47346786. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**. Einstieg 20.12.2026 13:23 UTC, kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen, Menge 0,01060765. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,00638997. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · f/3-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 4,48417040. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · f/3-prozent**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,00636425. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,01064995. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · f/5-prozent**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 7,47346786. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · f/5-prozent**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,01060765. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d2/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,02949187. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/vorsichtig**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 13,81450546. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d2/vorsichtig**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,03155746. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d2/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,05898373. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/normal**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 27,62518487. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d2/normal**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,06313986. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d2/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 45’345,50142857 USDT aus 6 × ATR, Menge 0,11796747. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · d2/aggressiv**. Einstieg 20.12.2026 00:38 UTC, Stop 63,41142857 USDT aus 6 × ATR, Menge 55,23506556. Letzter Kurs 67,01000000 USDT (21.12.2026 00:08 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d2/aggressiv**. Einstieg 20.12.2026 13:23 UTC, Stop 48’631,45428571 USDT aus 6 × ATR, Menge 0,01551381. Letzter Kurs 46’423,06000000 USDT (21.12.2026 00:08 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,03180324, Einsatz 1’499,27 USDT, geplantes Verlustrisiko 50,41 USDT, Einstiegsgebühr 1,50 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,06423353, Einsatz 3’028,11 USDT, geplantes Verlustrisiko 101,81 USDT, Einstiegsgebühr 3,03 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,01627665, Einsatz 767,32 USDT, geplantes Verlustrisiko 25,80 USDT, Einstiegsgebühr 0,77 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · e/3-prozent**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 248,21071429), Menge 0,00636425, Einsatz 300,02 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · e/5-prozent**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. kein eigener Stop, Ausstieg nur, wenn alle kopierten Konten aussteigen (ATR 248,21071429), Menge 0,01060765, Einsatz 500,07 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · f/3-prozent**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,00636425, Einsatz 300,02 USDT, Einsatz 3,00 % des Kontos, Einstiegsgebühr 0,30 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · f/5-prozent**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,01060765, Einsatz 500,07 USDT, Einsatz 5,00 % des Kontos, Einstiegsgebühr 0,50 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d2/vorsichtig**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,03155746, Einsatz 1’487,69 USDT, geplantes Verlustrisiko 50,02 USDT, Einstiegsgebühr 1,49 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d2/normal**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,06313986, Einsatz 2’976,55 USDT, geplantes Verlustrisiko 100,08 USDT, Einstiegsgebühr 2,98 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d2/aggressiv**
  - Einstieg 20.12.2026 13:23 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 2 verlangt (`0x7e286a…94cd`, `0xa31205…578b`, `0xfd5f30…46d6`). Beim Folgecheck: Binance-Kurs 47’142,19000000, Hyperliquid-Kurs 47’121,50000000 USDT. Stop 48’631,45428571 USDT aus 6 × ATR (ATR 248,21071429), Menge 0,01551381, Einsatz 731,35 USDT, geplantes Verlustrisiko 24,59 USDT, Einstiegsgebühr 0,73 USDT.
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

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-20 (UTC).

Die Auswahl für 2026-12-21 (UTC) läuft. 7 von 10 Konten bereits bestätigt.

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
