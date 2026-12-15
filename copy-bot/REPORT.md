# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 00:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’820,32 USDT wert (-1,80 %, Kursstand 15.12.2026 00:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’285,56 USDT | 2,86 % | 4,65 Pp. | 206 | 276,67 USDT | 0,64× |
| a | normal | 8’915,24 USDT | -10,85 % | -9,05 Pp. | 135 | 279,73 USDT | -3,31× |
| a | aggressiv | 8’413,74 USDT | -15,86 % | -14,07 Pp. | 92 | 327,97 USDT | -4,41× |
| b | vorsichtig | 9’821,99 USDT | -1,78 % | 0,02 Pp. | 11 | 36,09 USDT | -4,01× |
| b | normal | 9’719,57 USDT | -2,80 % | -1,01 Pp. | 11 | 57,02 USDT | -3,93× |
| b | aggressiv | 9’433,07 USDT | -5,67 % | -3,87 Pp. | 10 | 92,92 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’082,46 USDT | 0,82 % | 6,36 Pp. | 171 | 135,92 USDT | -0,20× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’543,01 USDT | -4,57 % | 0,97 Pp. | 137 | 175,92 USDT | -3,09× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’234,86 USDT | -7,65 % | -2,11 Pp. | 107 | 221,85 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’977,07 USDT | -0,23 % | 5,31 Pp. | 5 | 11,60 USDT | -14,09× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’975,78 USDT | -0,24 % | 5,30 Pp. | 5 | 22,09 USDT | -13,64× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’130,13 USDT | 1,30 % | 6,84 Pp. | 7 | 31,42 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,21000000 USDT (15.12.2026 00:06 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00783300 USDT (15.12.2026 00:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00815000 USDT (15.12.2026 00:06 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00786200 USDT (15.12.2026 00:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’386,85000000 USDT (15.12.2026 00:06 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,21000000 USDT (15.12.2026 00:06 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00783300 USDT (15.12.2026 00:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00815000 USDT (15.12.2026 00:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’386,85000000 USDT (15.12.2026 00:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’386,85000000 USDT (15.12.2026 00:06 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 76,59100000 USDT (15.12.2026 00:06 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 76,59100000 USDT (15.12.2026 00:06 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00783300 USDT (15.12.2026 00:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00815000 USDT (15.12.2026 00:06 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00786200 USDT (15.12.2026 00:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’386,85000000 USDT (15.12.2026 00:06 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00815000 USDT (15.12.2026 00:06 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00786200 USDT (15.12.2026 00:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’386,85000000 USDT (15.12.2026 00:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’386,85000000 USDT (15.12.2026 00:06 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 82,96800000 USDT (15.12.2026 00:06 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 76,59100000 USDT (15.12.2026 00:06 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 132,31500000 USDT (15.12.2026 00:06 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 82,96800000 USDT (15.12.2026 00:06 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 76,59100000 USDT (15.12.2026 00:06 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 132,31500000 USDT (15.12.2026 00:06 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 132,31500000 USDT (15.12.2026 00:06 UTC).

## Letzte 15 Trades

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
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,02122929 USDT aus 3 × ATR (0,00052357), Menge 565,28508437, Einsatz 12,89 USDT, geplantes Verlustrisiko 0,91 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 14.12.2026 16:31 UTC. Drei Tage Haltedauer erreicht. Kurs 0,02663000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 2,17 USDT, nach Gebühren 2,14 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,02122929 USDT aus 3 × ATR (0,00052357), Menge 833,75955842, Einsatz 19,01 USDT, geplantes Verlustrisiko 1,35 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 14.12.2026 16:31 UTC. Drei Tage Haltedauer erreicht. Kurs 0,02663000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 3,19 USDT, nach Gebühren 3,15 USDT.
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 16:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02280000, Hyperliquid-Kurs 0,02277100 USDT. Stop 0,01965857 USDT aus 3 × ATR (0,00052357), Menge 391,43128124, Einsatz 8,92 USDT, geplantes Verlustrisiko 1,25 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 14.12.2026 16:31 UTC. Drei Tage Haltedauer erreicht. Kurs 0,02663000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 1,50 USDT, nach Gebühren 1,48 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-14 (UTC).

Die Auswahl für 2026-12-15 (UTC) läuft. 7 von 10 Konten bereits bestätigt.

- `0xbdc24f…20e9` · Kontowert 195’481,90 USD · Monatsrendite 3,19 % · Schwankung 0,01 % · 50 Trades in 30 Tagen
- `0x34808c…1b18` · Kontowert 190’222,32 USD · Monatsrendite 1,42 % · Schwankung 0,00 % · 32 Trades in 30 Tagen
- `0x6a9c6c…4ebb` · Kontowert 707’836,09 USD · Monatsrendite 1,12 % · Schwankung 0,00 % · 953 Trades in 30 Tagen
- `0xb2b8a3…e298` · Kontowert 150’377,72 USD · Monatsrendite 0,89 % · Schwankung 0,00 % · 673 Trades in 30 Tagen
- `0x6cb748…ea08` · Kontowert 111’198,99 USD · Monatsrendite 0,18 % · Schwankung 0,01 % · 424 Trades in 30 Tagen
- `0xe9e282…80a5` · Kontowert 231’802,38 USD · Monatsrendite 29,08 % · Schwankung 2,55 % · 719 Trades in 30 Tagen
- `0x6a336e…af3a` · Kontowert 211’954,98 USD · Monatsrendite 0,20 % · Schwankung 0,02 % · 34 Trades in 30 Tagen
- `0xbe94f0…4a50` · Kontowert 209’552,18 USD · Monatsrendite 4,72 % · Schwankung 0,75 % · 42 Trades in 30 Tagen
- `0x5afbef…0d42` · Kontowert 205’126,77 USD · Monatsrendite 1,63 % · Schwankung 0,28 % · 179 Trades in 30 Tagen
- `0x8c4933…8e9b` · Kontowert 228’181,56 USD · Monatsrendite 5,04 % · Schwankung 0,88 % · 36 Trades in 30 Tagen
