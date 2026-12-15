# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 00:21 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’775,41 USDT wert (-2,25 %, Kursstand 15.12.2026 00:21 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’315,35 USDT | 3,15 % | 5,40 Pp. | 206 | 276,67 USDT | 0,64× |
| a | normal | 8’916,08 USDT | -10,84 % | -8,59 Pp. | 135 | 279,73 USDT | -3,31× |
| a | aggressiv | 8’418,76 USDT | -15,81 % | -13,57 Pp. | 92 | 327,97 USDT | -4,41× |
| b | vorsichtig | 9’821,90 USDT | -1,78 % | 0,46 Pp. | 12 | 39,01 USDT | -3,82× |
| b | normal | 9’724,65 USDT | -2,75 % | -0,51 Pp. | 12 | 60,35 USDT | -3,89× |
| b | aggressiv | 9’445,07 USDT | -5,55 % | -3,30 Pp. | 10 | 98,37 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’102,32 USDT | 1,02 % | 6,99 Pp. | 171 | 135,92 USDT | -0,20× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’550,78 USDT | -4,49 % | 1,48 Pp. | 137 | 175,92 USDT | -3,09× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’241,65 USDT | -7,58 % | -1,61 Pp. | 107 | 221,85 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’972,19 USDT | -0,28 % | 5,69 Pp. | 7 | 13,98 USDT | -10,44× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’966,05 USDT | -0,34 % | 5,63 Pp. | 7 | 26,83 USDT | -9,96× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’125,25 USDT | 1,25 % | 7,22 Pp. | 7 | 34,15 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,20900000 USDT (15.12.2026 00:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00779000 USDT (15.12.2026 00:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00810000 USDT (15.12.2026 00:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00770900 USDT (15.12.2026 00:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’384,05000000 USDT (15.12.2026 00:21 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,20900000 USDT (15.12.2026 00:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00779000 USDT (15.12.2026 00:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00810000 USDT (15.12.2026 00:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’384,05000000 USDT (15.12.2026 00:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’384,05000000 USDT (15.12.2026 00:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’645,17000000 USDT (15.12.2026 00:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’645,17000000 USDT (15.12.2026 00:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’645,17000000 USDT (15.12.2026 00:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00779000 USDT (15.12.2026 00:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00810000 USDT (15.12.2026 00:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00770900 USDT (15.12.2026 00:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’384,05000000 USDT (15.12.2026 00:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00810000 USDT (15.12.2026 00:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00770900 USDT (15.12.2026 00:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’384,05000000 USDT (15.12.2026 00:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’384,05000000 USDT (15.12.2026 00:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 132,31500000 USDT (15.12.2026 00:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’645,17000000 USDT (15.12.2026 00:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 132,31500000 USDT (15.12.2026 00:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’645,17000000 USDT (15.12.2026 00:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 132,31500000 USDT (15.12.2026 00:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’645,17000000 USDT (15.12.2026 00:21 UTC).

## Letzte 15 Trades

- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 78,59185714 USDT aus 3 × ATR (0,71628571), Menge 21,82607903, Einsatz 1’668,45 USDT, geplantes Verlustrisiko 49,95 USDT, Einstiegsgebühr 1,50 USDT.
  - Ausstieg 15.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 76,66900000 USDT, Gebühr 1,51 USDT, Ergebnis vor Gebühren -4,93 USDT, nach Gebühren -7,94 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 78,59185714 USDT aus 3 × ATR (0,71628571), Menge 7,48182297, Einsatz 571,93 USDT, geplantes Verlustrisiko 17,12 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 15.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 76,66900000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren -1,69 USDT, nach Gebühren -2,72 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 87,12278571 USDT aus 3 × ATR (0,69671429), Menge 11,50714351, Einsatz 954,43 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,86 USDT.
  - Ausstieg 15.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 83,05850000 USDT, Gebühr 0,86 USDT, Ergebnis vor Gebühren -1,33 USDT, nach Gebühren -3,05 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 80,74071429 USDT aus 3 × ATR (0,71628571), Menge 11,23183244, Einsatz 858,59 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,77 USDT.
  - Ausstieg 15.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 76,66900000 USDT, Gebühr 0,78 USDT, Ergebnis vor Gebühren -2,54 USDT, nach Gebühren -4,09 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 87,12278571 USDT aus 3 × ATR (0,69671429), Menge 22,95167811, Einsatz 1’903,67 USDT, geplantes Verlustrisiko 99,46 USDT, Einstiegsgebühr 1,71 USDT.
  - Ausstieg 15.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 83,05850000 USDT, Gebühr 1,72 USDT, Ergebnis vor Gebühren -2,66 USDT, nach Gebühren -6,09 USDT.
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 76,44300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 80,74071429 USDT aus 3 × ATR (0,71628571), Menge 22,40062416, Einsatz 1’712,37 USDT, geplantes Verlustrisiko 99,44 USDT, Einstiegsgebühr 1,54 USDT.
  - Ausstieg 15.12.2026 00:16 UTC. Drei Tage Haltedauer erreicht. Kurs 76,66900000 USDT, Gebühr 1,55 USDT, Ergebnis vor Gebühren -5,06 USDT, nach Gebühren -8,15 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 3 × ATR (497,08571429), Menge 0,01620805, Einsatz 739,24 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,74 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 3 × ATR (497,08571429), Menge 0,03240045, Einsatz 1’477,76 USDT, geplantes Verlustrisiko 99,69 USDT, Einstiegsgebühr 1,48 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 15.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`, `0xad4e80…67f5`, `0xfcbbdb…28a6`, `0xfff1bb…bd13`). Beim Folgecheck: Binance-Kurs 45’609,19000000, Hyperliquid-Kurs 45’632,50000000 USDT. Stop 48’591,70428571 USDT aus 3 × ATR (497,08571429), Menge 0,05976398, Einsatz 2’725,79 USDT, geplantes Verlustrisiko 183,88 USDT, Einstiegsgebühr 2,73 USDT.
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
