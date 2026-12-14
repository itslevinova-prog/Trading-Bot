# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 14.12.2026 15:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’052,70 USDT wert (0,53 %, Kursstand 14.12.2026 15:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’148,38 USDT | 1,48 % | 0,96 Pp. | 202 | 272,92 USDT | 0,82× |
| a | normal | 8’900,78 USDT | -10,99 % | -11,52 Pp. | 132 | 274,74 USDT | -3,31× |
| a | aggressiv | 8’343,48 USDT | -16,57 % | -17,09 Pp. | 88 | 322,40 USDT | -4,36× |
| b | vorsichtig | 9’803,59 USDT | -1,96 % | -2,49 Pp. | 11 | 36,09 USDT | -4,01× |
| b | normal | 9’713,26 USDT | -2,87 % | -3,39 Pp. | 11 | 57,02 USDT | -3,93× |
| b | aggressiv | 9’433,07 USDT | -5,67 % | -6,20 Pp. | 10 | 92,92 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’976,10 USDT | -0,24 % | 3,06 Pp. | 167 | 134,42 USDT | -0,18× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’445,80 USDT | -5,54 % | -2,24 Pp. | 133 | 172,96 USDT | -3,20× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’106,17 USDT | -8,94 % | -5,64 Pp. | 104 | 216,53 USDT | -3,60× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’944,68 USDT | -0,55 % | 2,75 Pp. | 4 | 10,28 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’897,92 USDT | -1,02 % | 2,28 Pp. | 4 | 19,98 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’958,80 USDT | -0,41 % | 2,89 Pp. | 6 | 31,42 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06670000 USDT (14.12.2026 15:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02645000 USDT (14.12.2026 15:56 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,21500000 USDT (14.12.2026 15:56 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19430000 USDT (14.12.2026 15:56 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00818000 USDT (14.12.2026 15:56 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00879000 USDT (14.12.2026 15:56 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00823100 USDT (14.12.2026 15:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’456,82000000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 14.12.2026 15:41 UTC, Stop 45’996,21785714 USDT, Menge 0,04071799. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06670000 USDT (14.12.2026 15:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02645000 USDT (14.12.2026 15:56 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,21500000 USDT (14.12.2026 15:56 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00818000 USDT (14.12.2026 15:56 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00879000 USDT (14.12.2026 15:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’456,82000000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 14.12.2026 15:41 UTC, Stop 45’996,21785714 USDT, Menge 0,07152263. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06670000 USDT (14.12.2026 15:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02645000 USDT (14.12.2026 15:56 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19430000 USDT (14.12.2026 15:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’456,82000000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 14.12.2026 15:41 UTC, Stop 45’996,21785714 USDT, Menge 0,09135898. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 77,43400000 USDT (14.12.2026 15:56 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 77,43400000 USDT (14.12.2026 15:56 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05778000 USDT (14.12.2026 15:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06670000 USDT (14.12.2026 15:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02645000 USDT (14.12.2026 15:56 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00818000 USDT (14.12.2026 15:56 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00879000 USDT (14.12.2026 15:56 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00823100 USDT (14.12.2026 15:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’456,82000000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 14.12.2026 15:41 UTC, Stop 44’843,55571429 USDT, Menge 0,02080152. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05778000 USDT (14.12.2026 15:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06670000 USDT (14.12.2026 15:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02645000 USDT (14.12.2026 15:56 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00879000 USDT (14.12.2026 15:56 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00823100 USDT (14.12.2026 15:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’456,82000000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 14.12.2026 15:41 UTC, Stop 44’843,55571429 USDT, Menge 0,03940929. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06670000 USDT (14.12.2026 15:56 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02645000 USDT (14.12.2026 15:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’456,82000000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 14.12.2026 15:41 UTC, Stop 44’843,55571429 USDT, Menge 0,07596952. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,96500000 USDT (14.12.2026 15:56 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 77,43400000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,02891758. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 135,75500000 USDT (14.12.2026 15:56 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,96500000 USDT (14.12.2026 15:56 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 77,43400000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,04609863. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 135,75500000 USDT (14.12.2026 15:56 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,00012608. Letzter Kurs 46’939,92000000 USDT (14.12.2026 15:56 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 135,75500000 USDT (14.12.2026 15:56 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 45’996,21785714 USDT aus 3 × ATR (384,22071429), Menge 0,04071799, Einsatz 1’919,81 USDT, geplantes Verlustrisiko 50,73 USDT, Einstiegsgebühr 1,92 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 45’996,21785714 USDT aus 3 × ATR (384,22071429), Menge 0,07152263, Einsatz 3’372,21 USDT, geplantes Verlustrisiko 89,10 USDT, Einstiegsgebühr 3,37 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 45’996,21785714 USDT aus 3 × ATR (384,22071429), Menge 0,09135898, Einsatz 4’307,47 USDT, geplantes Verlustrisiko 113,82 USDT, Einstiegsgebühr 4,31 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 44’843,55571429 USDT aus 3 × ATR (384,22071429), Menge 0,02080152, Einsatz 980,77 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,98 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 44’843,55571429 USDT aus 3 × ATR (384,22071429), Menge 0,03940929, Einsatz 1’858,10 USDT, geplantes Verlustrisiko 94,48 USDT, Einstiegsgebühr 1,86 USDT.
- **BTC (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 14.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x5afbef…0d42`). Beim Folgecheck: Binance-Kurs 47’148,88000000, Hyperliquid-Kurs 47’124,50000000 USDT. Stop 44’843,55571429 USDT aus 3 × ATR (384,22071429), Menge 0,07596952, Einsatz 3’581,88 USDT, geplantes Verlustrisiko 182,12 USDT, Einstiegsgebühr 3,58 USDT.
- **ME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 13:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02882000, Hyperliquid-Kurs 0,02871000 USDT. Stop 0,03123714 USDT aus 3 × ATR (0,00040286), Menge 758,19332772, Einsatz 21,85 USDT, geplantes Verlustrisiko 1,88 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 14.12.2026 13:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,02793000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,67 USDT, nach Gebühren 0,63 USDT.
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 11.12.2026 13:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,02882000, Hyperliquid-Kurs 0,02871000 USDT. Stop 0,03123714 USDT aus 3 × ATR (0,00040286), Menge 1’240,42863329, Einsatz 35,75 USDT, geplantes Verlustrisiko 3,07 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 14.12.2026 13:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,02793000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren 1,10 USDT, nach Gebühren 1,03 USDT.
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
