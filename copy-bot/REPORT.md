# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 14.12.2026 12:21 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’037,08 USDT wert (0,37 %, Kursstand 14.12.2026 12:21 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’171,47 USDT | 1,71 % | 1,34 Pp. | 202 | 271,00 USDT | 0,82× |
| a | normal | 8’923,32 USDT | -10,77 % | -11,14 Pp. | 132 | 271,37 USDT | -3,31× |
| a | aggressiv | 8’367,00 USDT | -16,33 % | -16,70 Pp. | 88 | 318,10 USDT | -4,36× |
| b | vorsichtig | 9’809,02 USDT | -1,91 % | -2,28 Pp. | 11 | 36,09 USDT | -4,01× |
| b | normal | 9’715,12 USDT | -2,85 % | -3,22 Pp. | 11 | 57,02 USDT | -3,93× |
| b | aggressiv | 9’433,07 USDT | -5,67 % | -6,04 Pp. | 10 | 92,92 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’975,72 USDT | -0,24 % | 3,21 Pp. | 167 | 133,44 USDT | -0,18× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’449,95 USDT | -5,50 % | -2,05 Pp. | 132 | 171,08 USDT | -3,21× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’117,30 USDT | -8,83 % | -5,37 Pp. | 103 | 212,91 USDT | -3,61× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’945,93 USDT | -0,54 % | 2,91 Pp. | 4 | 10,28 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’901,28 USDT | -0,99 % | 2,47 Pp. | 4 | 19,98 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’956,55 USDT | -0,43 % | 3,02 Pp. | 6 | 31,42 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06600000 USDT (14.12.2026 12:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02593000 USDT (14.12.2026 12:21 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,22100000 USDT (14.12.2026 12:21 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19530000 USDT (14.12.2026 12:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00814600 USDT (14.12.2026 12:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00883000 USDT (14.12.2026 12:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00828700 USDT (14.12.2026 12:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’452,70000000 USDT (14.12.2026 12:21 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06600000 USDT (14.12.2026 12:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02593000 USDT (14.12.2026 12:21 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,22100000 USDT (14.12.2026 12:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00814600 USDT (14.12.2026 12:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00883000 USDT (14.12.2026 12:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’452,70000000 USDT (14.12.2026 12:21 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06600000 USDT (14.12.2026 12:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02593000 USDT (14.12.2026 12:21 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19530000 USDT (14.12.2026 12:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’452,70000000 USDT (14.12.2026 12:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 77,18500000 USDT (14.12.2026 12:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 77,18500000 USDT (14.12.2026 12:21 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05783000 USDT (14.12.2026 12:21 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06600000 USDT (14.12.2026 12:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02593000 USDT (14.12.2026 12:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00814600 USDT (14.12.2026 12:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00883000 USDT (14.12.2026 12:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00828700 USDT (14.12.2026 12:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’452,70000000 USDT (14.12.2026 12:21 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02749000 USDT (14.12.2026 12:21 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05783000 USDT (14.12.2026 12:21 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06600000 USDT (14.12.2026 12:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02593000 USDT (14.12.2026 12:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00883000 USDT (14.12.2026 12:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00828700 USDT (14.12.2026 12:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’452,70000000 USDT (14.12.2026 12:21 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02749000 USDT (14.12.2026 12:21 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06600000 USDT (14.12.2026 12:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02593000 USDT (14.12.2026 12:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’452,70000000 USDT (14.12.2026 12:21 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,86350000 USDT (14.12.2026 12:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 77,18500000 USDT (14.12.2026 12:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,02891758. Letzter Kurs 46’867,02000000 USDT (14.12.2026 12:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 135,80000000 USDT (14.12.2026 12:21 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,86350000 USDT (14.12.2026 12:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 77,18500000 USDT (14.12.2026 12:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,04609863. Letzter Kurs 46’867,02000000 USDT (14.12.2026 12:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 135,80000000 USDT (14.12.2026 12:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,00012608. Letzter Kurs 46’867,02000000 USDT (14.12.2026 12:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 135,80000000 USDT (14.12.2026 12:21 UTC).

## Letzte 15 Trades

- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09780000, Hyperliquid-Kurs 0,09763200 USDT. Stop 0,08817857 USDT aus 3 × ATR (0,00320714), Menge 4’843,71969064, Einsatz 473,72 USDT, geplantes Verlustrisiko 47,50 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09430000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren -16,95 USDT, nach Gebühren -17,88 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,90500000, Hyperliquid-Kurs 1,90280000 USDT. Stop 1,97464286 USDT aus 3 × ATR (0,02321429), Menge 646,08742240, Einsatz 1’230,80 USDT, geplantes Verlustrisiko 47,50 USDT, Einstiegsgebühr 1,23 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 1,91900000 USDT, Gebühr 1,24 USDT, Ergebnis vor Gebühren -9,05 USDT, nach Gebühren -11,52 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 5,55300000, Hyperliquid-Kurs 5,55000000 USDT. Stop 5,37021429 USDT aus 3 × ATR (0,06092857), Menge 245,19163304, Einsatz 1’361,55 USDT, geplantes Verlustrisiko 47,50 USDT, Einstiegsgebühr 1,36 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 5,71100000 USDT, Gebühr 1,40 USDT, Ergebnis vor Gebühren 38,74 USDT, nach Gebühren 35,98 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09780000, Hyperliquid-Kurs 0,09763200 USDT. Stop 0,08817857 USDT aus 3 × ATR (0,00320714), Menge 8’992,08228509, Einsatz 879,43 USDT, geplantes Verlustrisiko 88,19 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09430000 USDT, Gebühr 0,85 USDT, Ergebnis vor Gebühren -31,47 USDT, nach Gebühren -33,20 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,90500000, Hyperliquid-Kurs 1,90280000 USDT. Stop 1,97464286 USDT aus 3 × ATR (0,02321429), Menge 1’199,36370193, Einsatz 2’284,79 USDT, geplantes Verlustrisiko 88,18 USDT, Einstiegsgebühr 2,28 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 1,91900000 USDT, Gebühr 2,30 USDT, Ergebnis vor Gebühren -16,79 USDT, nach Gebühren -21,38 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 5,55300000, Hyperliquid-Kurs 5,55000000 USDT. Stop 5,37021429 USDT aus 3 × ATR (0,06092857), Menge 323,09296369, Einsatz 1’794,14 USDT, geplantes Verlustrisiko 62,59 USDT, Einstiegsgebühr 1,79 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 5,71100000 USDT, Gebühr 1,85 USDT, Ergebnis vor Gebühren 51,05 USDT, nach Gebühren 47,41 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09780000, Hyperliquid-Kurs 0,09763200 USDT. Stop 0,08817857 USDT aus 3 × ATR (0,00320714), Menge 17’404,64306531, Einsatz 1’702,17 USDT, geplantes Verlustrisiko 170,69 USDT, Einstiegsgebühr 1,70 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09430000 USDT, Gebühr 1,64 USDT, Ergebnis vor Gebühren -60,92 USDT, nach Gebühren -64,26 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,90500000, Hyperliquid-Kurs 1,90280000 USDT. Stop 1,97464286 USDT aus 3 × ATR (0,02321429), Menge 1’367,07517158, Einsatz 2’604,28 USDT, geplantes Verlustrisiko 100,51 USDT, Einstiegsgebühr 2,60 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 1,91900000 USDT, Gebühr 2,62 USDT, Ergebnis vor Gebühren -19,14 USDT, nach Gebühren -24,37 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 5,55300000, Hyperliquid-Kurs 5,55000000 USDT. Stop 5,37021429 USDT aus 3 × ATR (0,06092857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 5,71100000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09780000, Hyperliquid-Kurs 0,09763200 USDT. Stop 0,07855714 USDT aus 3 × ATR (0,00320714), Menge 2’502,78828564, Einsatz 244,77 USDT, geplantes Verlustrisiko 48,60 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09430000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren -8,76 USDT, nach Gebühren -9,24 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,90500000, Hyperliquid-Kurs 1,90280000 USDT. Stop 2,04428571 USDT aus 3 × ATR (0,02321429), Menge 339,30923424, Einsatz 646,38 USDT, geplantes Verlustrisiko 48,60 USDT, Einstiegsgebühr 0,65 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 1,91900000 USDT, Gebühr 0,65 USDT, Ergebnis vor Gebühren -4,75 USDT, nach Gebühren -6,05 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 5,55300000, Hyperliquid-Kurs 5,55000000 USDT. Stop 5,18742857 USDT aus 3 × ATR (0,06092857), Menge 129,14216048, Einsatz 717,13 USDT, geplantes Verlustrisiko 48,60 USDT, Einstiegsgebühr 0,72 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 5,71100000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren 20,40 USDT, nach Gebühren 18,95 USDT.
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,08510000, Hyperliquid-Kurs 0,08526000 USDT. Stop 0,07648571 USDT aus 3 × ATR (0,00143571), Menge 5’536,61417275, Einsatz 471,17 USDT, geplantes Verlustrisiko 48,59 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,08550000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren 2,21 USDT, nach Gebühren 1,27 USDT.
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00572000, Hyperliquid-Kurs 0,00571400 USDT. Stop 0,00525714 USDT aus 3 × ATR (0,00007714), Menge 102’536,27328565, Einsatz 586,51 USDT, geplantes Verlustrisiko 48,59 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00580000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 8,20 USDT, nach Gebühren 7,02 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 11.12.2026 09:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09780000, Hyperliquid-Kurs 0,09763200 USDT. Stop 0,07855714 USDT aus 3 × ATR (0,00320714), Menge 4’814,18939411, Einsatz 470,83 USDT, geplantes Verlustrisiko 93,49 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 14.12.2026 09:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,09430000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren -16,85 USDT, nach Gebühren -17,77 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-14 (UTC).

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
