# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 00:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’806,80 USDT wert (-1,93 %, Kursstand 15.12.2026 00:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’284,18 USDT | 2,84 % | 4,77 Pp. | 206 | 276,67 USDT | 0,64× |
| a | normal | 8’914,40 USDT | -10,86 % | -8,92 Pp. | 135 | 279,73 USDT | -3,31× |
| a | aggressiv | 8’411,61 USDT | -15,88 % | -13,95 Pp. | 92 | 327,97 USDT | -4,41× |
| b | vorsichtig | 9’819,98 USDT | -1,80 % | 0,13 Pp. | 11 | 37,51 USDT | -4,01× |
| b | normal | 9’716,56 USDT | -2,83 % | -0,90 Pp. | 11 | 59,83 USDT | -3,93× |
| b | aggressiv | 9’427,62 USDT | -5,72 % | -3,79 Pp. | 10 | 98,37 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’081,81 USDT | 0,82 % | 6,49 Pp. | 171 | 135,92 USDT | -0,20× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’541,51 USDT | -4,58 % | 1,08 Pp. | 137 | 175,92 USDT | -3,09× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’231,98 USDT | -7,68 % | -2,01 Pp. | 107 | 221,85 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’976,15 USDT | -0,24 % | 5,43 Pp. | 5 | 11,60 USDT | -14,09× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’973,95 USDT | -0,26 % | 5,41 Pp. | 5 | 22,09 USDT | -13,64× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’130,13 USDT | 1,30 % | 6,97 Pp. | 7 | 31,42 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,21000000 USDT (15.12.2026 00:11 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00783100 USDT (15.12.2026 00:11 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00815000 USDT (15.12.2026 00:11 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00786200 USDT (15.12.2026 00:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’388,04000000 USDT (15.12.2026 00:11 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,21000000 USDT (15.12.2026 00:11 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00783100 USDT (15.12.2026 00:11 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00815000 USDT (15.12.2026 00:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’388,04000000 USDT (15.12.2026 00:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’388,04000000 USDT (15.12.2026 00:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,61800000 USDT (15.12.2026 00:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’791,74000000 USDT (15.12.2026 00:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,61800000 USDT (15.12.2026 00:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’791,74000000 USDT (15.12.2026 00:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’791,74000000 USDT (15.12.2026 00:11 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00783100 USDT (15.12.2026 00:11 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00815000 USDT (15.12.2026 00:11 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00786200 USDT (15.12.2026 00:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’388,04000000 USDT (15.12.2026 00:11 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00815000 USDT (15.12.2026 00:11 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00786200 USDT (15.12.2026 00:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’388,04000000 USDT (15.12.2026 00:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’388,04000000 USDT (15.12.2026 00:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,02150000 USDT (15.12.2026 00:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,61800000 USDT (15.12.2026 00:11 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 132,31500000 USDT (15.12.2026 00:11 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,02150000 USDT (15.12.2026 00:11 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,61800000 USDT (15.12.2026 00:11 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 132,31500000 USDT (15.12.2026 00:11 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 132,31500000 USDT (15.12.2026 00:11 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 15.12.2026 00:11 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’791,74000000, Hyperliquid-Kurs 45’757,50000000 USDT. Stop 47’282,99714286 USDT aus 3 × ATR (497,08571429), Menge 0,03099539, Einsatz 1’419,33 USDT, geplantes Verlustrisiko 49,11 USDT, Einstiegsgebühr 1,42 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 15.12.2026 00:11 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’791,74000000, Hyperliquid-Kurs 45’757,50000000 USDT. Stop 47’282,99714286 USDT aus 3 × ATR (497,08571429), Menge 0,06134678, Einsatz 2’809,18 USDT, geplantes Verlustrisiko 97,19 USDT, Einstiegsgebühr 2,81 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**
  - Einstieg 15.12.2026 00:11 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’791,74000000, Hyperliquid-Kurs 45’757,50000000 USDT. Stop 47’282,99714286 USDT aus 3 × ATR (497,08571429), Menge 0,11907946, Einsatz 5’452,86 USDT, geplantes Verlustrisiko 188,66 USDT, Einstiegsgebühr 5,45 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’075,99142857 USDT aus 3 × ATR (271,31642857), Menge 0,02891758, Einsatz 1’379,48 USDT, geplantes Verlustrisiko 49,79 USDT, Einstiegsgebühr 1,38 USDT.
  - Ausstieg 14.12.2026 22:36 UTC. Stop erreicht. Kurs 45’800,00000000 USDT, Gebühr 1,32 USDT, Ergebnis vor Gebühren -55,06 USDT, nach Gebühren -57,76 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’075,99142857 USDT aus 3 × ATR (271,31642857), Menge 0,04609863, Einsatz 2’199,08 USDT, geplantes Verlustrisiko 79,37 USDT, Einstiegsgebühr 2,20 USDT.
  - Ausstieg 14.12.2026 22:36 UTC. Stop erreicht. Kurs 45’800,00000000 USDT, Gebühr 2,11 USDT, Ergebnis vor Gebühren -87,77 USDT, nach Gebühren -92,08 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**
  - Einstieg 13.12.2026 00:31 UTC. 3 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x282b57…992c`, `0xb7267e…c0d4`, `0xfd7777…45fc`). Beim Folgecheck: Binance-Kurs 47’703,89000000, Hyperliquid-Kurs 47’682,50000000 USDT. Stop 46’075,99142857 USDT aus 3 × ATR (271,31642857), Menge 0,00012608, Einsatz 6,01 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 14.12.2026 22:36 UTC. Stop erreicht. Kurs 45’800,00000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,24 USDT, nach Gebühren -0,25 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 45’996,21785714 USDT aus 3 × ATR (384,22071429), Menge 0,04071799, Einsatz 1’919,81 USDT, geplantes Verlustrisiko 50,73 USDT, Einstiegsgebühr 1,92 USDT.
  - Ausstieg 14.12.2026 21:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46’435,45000000 USDT, Gebühr 1,89 USDT, Ergebnis vor Gebühren -29,05 USDT, nach Gebühren -32,86 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 45’996,21785714 USDT aus 3 × ATR (384,22071429), Menge 0,07152263, Einsatz 3’372,21 USDT, geplantes Verlustrisiko 89,10 USDT, Einstiegsgebühr 3,37 USDT.
  - Ausstieg 14.12.2026 21:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46’435,45000000 USDT, Gebühr 3,32 USDT, Ergebnis vor Gebühren -51,03 USDT, nach Gebühren -57,72 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 45’996,21785714 USDT aus 3 × ATR (384,22071429), Menge 0,09135898, Einsatz 4’307,47 USDT, geplantes Verlustrisiko 113,82 USDT, Einstiegsgebühr 4,31 USDT.
  - Ausstieg 14.12.2026 21:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46’435,45000000 USDT, Gebühr 4,24 USDT, Ergebnis vor Gebühren -65,18 USDT, nach Gebühren -73,73 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 44’843,55571429 USDT aus 3 × ATR (384,22071429), Menge 0,02080152, Einsatz 980,77 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,98 USDT.
  - Ausstieg 14.12.2026 21:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46’435,45000000 USDT, Gebühr 0,97 USDT, Ergebnis vor Gebühren -14,84 USDT, nach Gebühren -16,79 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 44’843,55571429 USDT aus 3 × ATR (384,22071429), Menge 0,03940929, Einsatz 1’858,10 USDT, geplantes Verlustrisiko 94,48 USDT, Einstiegsgebühr 1,86 USDT.
  - Ausstieg 14.12.2026 21:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46’435,45000000 USDT, Gebühr 1,83 USDT, Ergebnis vor Gebühren -28,12 USDT, nach Gebühren -31,80 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 44’843,55571429 USDT aus 3 × ATR (384,22071429), Menge 0,07596952, Einsatz 3’581,88 USDT, geplantes Verlustrisiko 182,12 USDT, Einstiegsgebühr 3,58 USDT.
  - Ausstieg 14.12.2026 21:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46’435,45000000 USDT, Gebühr 3,53 USDT, Ergebnis vor Gebühren -54,20 USDT, nach Gebühren -61,31 USDT.
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 12.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,19720000, Hyperliquid-Kurs 0,19687000 USDT. Stop 0,19261429 USDT aus 3 × ATR (0,00152857), Menge 5’095,24585442, Einsatz 1’004,78 USDT, geplantes Verlustrisiko 25,35 USDT, Einstiegsgebühr 1,00 USDT.
  - Ausstieg 14.12.2026 16:46 UTC. Stop erreicht. Kurs 0,19210000 USDT, Gebühr 0,98 USDT, Ergebnis vor Gebühren -25,99 USDT, nach Gebühren -27,97 USDT.
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 12.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,19720000, Hyperliquid-Kurs 0,19687000 USDT. Stop 0,19261429 USDT aus 3 × ATR (0,00152857), Menge 2’268,41361156, Einsatz 447,33 USDT, geplantes Verlustrisiko 11,29 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 14.12.2026 16:46 UTC. Stop erreicht. Kurs 0,19210000 USDT, Gebühr 0,44 USDT, Ergebnis vor Gebühren -11,57 USDT, nach Gebühren -12,45 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,02122929 USDT aus 3 × ATR (0,00052357), Menge 581,71999584, Einsatz 13,26 USDT, geplantes Verlustrisiko 0,94 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 14.12.2026 16:31 UTC. Drei Tage Haltedauer erreicht. Kurs 0,02663000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 2,23 USDT, nach Gebühren 2,20 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-15 (UTC).

- `0x4ff65e…88d0` · Kontowert 434’057,91 USD · Monatsrendite 2,11 % · Schwankung 0,02 % · 61 Trades in 30 Tagen
- `0x8717fc…6a97` · Kontowert 2’381’288,32 USD · Monatsrendite 71,05 % · Schwankung 1,68 % · 1060 Trades in 30 Tagen
- `0x6a9c6c…4ebb` · Kontowert 755’687,16 USD · Monatsrendite 7,96 % · Schwankung 0,53 % · 910 Trades in 30 Tagen
- `0xa84b92…ce55` · Kontowert 391’098,44 USD · Monatsrendite 3,15 % · Schwankung 0,24 % · 462 Trades in 30 Tagen
- `0x8432d9…63ec` · Kontowert 152’686,55 USD · Monatsrendite 2,18 % · Schwankung 0,18 % · 674 Trades in 30 Tagen
- `0xfcbbdb…28a6` · Kontowert 234’068,49 USD · Monatsrendite 16,98 % · Schwankung 1,55 % · 62 Trades in 30 Tagen
- `0xfff1bb…bd13` · Kontowert 120’914,64 USD · Monatsrendite 47,24 % · Schwankung 4,79 % · 33 Trades in 30 Tagen
- `0xb7935b…993e` · Kontowert 258’178,16 USD · Monatsrendite 19,53 % · Schwankung 3,62 % · 32 Trades in 30 Tagen
- `0xc5069a…f14f` · Kontowert 101’893,07 USD · Monatsrendite 1,73 % · Schwankung 0,33 % · 1070 Trades in 30 Tagen
- `0xad4e80…67f5` · Kontowert 880’203,91 USD · Monatsrendite 3,92 % · Schwankung 0,78 % · 84 Trades in 30 Tagen
