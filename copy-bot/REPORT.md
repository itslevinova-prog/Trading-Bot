# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 14.12.2026 16:21 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’099,23 USDT wert (0,99 %, Kursstand 14.12.2026 16:21 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’158,97 USDT | 1,59 % | 0,60 Pp. | 203 | 273,78 USDT | 0,85× |
| a | normal | 8’912,03 USDT | -10,88 % | -11,87 Pp. | 133 | 276,40 USDT | -3,21× |
| a | aggressiv | 8’356,53 USDT | -16,43 % | -17,43 Pp. | 89 | 323,27 USDT | -4,31× |
| b | vorsichtig | 9’807,89 USDT | -1,92 % | -2,91 Pp. | 11 | 36,09 USDT | -4,01× |
| b | normal | 9’714,73 USDT | -2,85 % | -3,84 Pp. | 11 | 57,02 USDT | -3,93× |
| b | aggressiv | 9’433,07 USDT | -5,67 % | -6,66 Pp. | 10 | 92,92 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’977,26 USDT | -0,23 % | 2,63 Pp. | 169 | 134,95 USDT | -0,11× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’448,84 USDT | -5,51 % | -2,66 Pp. | 135 | 174,08 USDT | -3,00× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’110,13 USDT | -8,90 % | -6,04 Pp. | 105 | 218,31 USDT | -3,45× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’957,82 USDT | -0,42 % | 2,43 Pp. | 4 | 10,28 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’921,58 USDT | -0,78 % | 2,07 Pp. | 4 | 19,98 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’969,79 USDT | -0,30 % | 2,55 Pp. | 6 | 31,42 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02685000 USDT (14.12.2026 16:21 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,21500000 USDT (14.12.2026 16:21 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19540000 USDT (14.12.2026 16:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00821100 USDT (14.12.2026 16:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00879000 USDT (14.12.2026 16:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00820900 USDT (14.12.2026 16:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’462,43000000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 14.12.2026 15:41 UTC, Stop 45’996,21785714 USDT, Menge 0,04071799. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02685000 USDT (14.12.2026 16:21 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,21500000 USDT (14.12.2026 16:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00821100 USDT (14.12.2026 16:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00879000 USDT (14.12.2026 16:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’462,43000000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 14.12.2026 15:41 UTC, Stop 45’996,21785714 USDT, Menge 0,07152263. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02685000 USDT (14.12.2026 16:21 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19540000 USDT (14.12.2026 16:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’462,43000000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 14.12.2026 15:41 UTC, Stop 45’996,21785714 USDT, Menge 0,09135898. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 77,23700000 USDT (14.12.2026 16:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 77,23700000 USDT (14.12.2026 16:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02685000 USDT (14.12.2026 16:21 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00821100 USDT (14.12.2026 16:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00879000 USDT (14.12.2026 16:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00820900 USDT (14.12.2026 16:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’462,43000000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 14.12.2026 15:41 UTC, Stop 44’843,55571429 USDT, Menge 0,02080152. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02685000 USDT (14.12.2026 16:21 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00879000 USDT (14.12.2026 16:21 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00820900 USDT (14.12.2026 16:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’462,43000000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 14.12.2026 15:41 UTC, Stop 44’843,55571429 USDT, Menge 0,03940929. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02685000 USDT (14.12.2026 16:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’462,43000000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 14.12.2026 15:41 UTC, Stop 44’843,55571429 USDT, Menge 0,07596952. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,81550000 USDT (14.12.2026 16:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 77,23700000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,02891758. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 135,53500000 USDT (14.12.2026 16:21 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,81550000 USDT (14.12.2026 16:21 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 77,23700000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,04609863. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 135,53500000 USDT (14.12.2026 16:21 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,00012608. Letzter Kurs 47’157,18000000 USDT (14.12.2026 16:21 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 135,53500000 USDT (14.12.2026 16:21 UTC).

## Letzte 15 Trades

- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06610000, Hyperliquid-Kurs 0,06580000 USDT. Stop 0,06265000 USDT aus 3 × ATR (0,00115000), Menge 12’915,09413323, Einsatz 853,69 USDT, geplantes Verlustrisiko 46,22 USDT, Einstiegsgebühr 0,85 USDT.
  - Ausstieg 14.12.2026 16:21 UTC. Drei Tage Haltedauer erreicht. Kurs 0,06680000 USDT, Gebühr 0,86 USDT, Ergebnis vor Gebühren 9,04 USDT, nach Gebühren 7,32 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06610000, Hyperliquid-Kurs 0,06580000 USDT. Stop 0,06265000 USDT aus 3 × ATR (0,00115000), Menge 24’826,50512564, Einsatz 1’641,03 USDT, geplantes Verlustrisiko 88,85 USDT, Einstiegsgebühr 1,64 USDT.
  - Ausstieg 14.12.2026 16:21 UTC. Drei Tage Haltedauer erreicht. Kurs 0,06680000 USDT, Gebühr 1,66 USDT, Ergebnis vor Gebühren 17,38 USDT, nach Gebühren 14,08 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06610000, Hyperliquid-Kurs 0,06580000 USDT. Stop 0,06265000 USDT aus 3 × ATR (0,00115000), Menge 13’005,31653330, Einsatz 859,65 USDT, geplantes Verlustrisiko 46,54 USDT, Einstiegsgebühr 0,86 USDT.
  - Ausstieg 14.12.2026 16:21 UTC. Drei Tage Haltedauer erreicht. Kurs 0,06680000 USDT, Gebühr 0,87 USDT, Ergebnis vor Gebühren 9,10 USDT, nach Gebühren 7,38 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06610000, Hyperliquid-Kurs 0,06580000 USDT. Stop 0,05920000 USDT aus 3 × ATR (0,00115000), Menge 6’970,66557293, Einsatz 460,76 USDT, geplantes Verlustrisiko 48,97 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 14.12.2026 16:21 UTC. Drei Tage Haltedauer erreicht. Kurs 0,06680000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren 4,88 USDT, nach Gebühren 3,95 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06610000, Hyperliquid-Kurs 0,06580000 USDT. Stop 0,05920000 USDT aus 3 × ATR (0,00115000), Menge 13’378,97145102, Einsatz 884,35 USDT, geplantes Verlustrisiko 93,99 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 14.12.2026 16:21 UTC. Drei Tage Haltedauer erreicht. Kurs 0,06680000 USDT, Gebühr 0,89 USDT, Ergebnis vor Gebühren 9,37 USDT, nach Gebühren 7,59 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 11.12.2026 16:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,06610000, Hyperliquid-Kurs 0,06580000 USDT. Stop 0,05920000 USDT aus 3 × ATR (0,00115000), Menge 26’679,75752394, Einsatz 1’763,53 USDT, geplantes Verlustrisiko 187,43 USDT, Einstiegsgebühr 1,76 USDT.
  - Ausstieg 14.12.2026 16:21 UTC. Drei Tage Haltedauer erreicht. Kurs 0,06680000 USDT, Gebühr 1,78 USDT, Ergebnis vor Gebühren 18,68 USDT, nach Gebühren 15,13 USDT.
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,05572000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,05035857 USDT aus 3 × ATR (0,00089357), Menge 2’347,14836896, Einsatz 130,78 USDT, geplantes Verlustrisiko 12,70 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 14.12.2026 16:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,05788000 USDT, Gebühr 0,06 USDT, Ergebnis vor Gebühren 5,07 USDT, nach Gebühren 4,95 USDT.
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 11.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,05572000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,05035857 USDT aus 3 × ATR (0,00089357), Menge 8’456,98360132, Einsatz 471,22 USDT, geplantes Verlustrisiko 45,75 USDT, Einstiegsgebühr 0,21 USDT.
  - Ausstieg 14.12.2026 16:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,05788000 USDT, Gebühr 0,22 USDT, Ergebnis vor Gebühren 18,27 USDT, nach Gebühren 17,83 USDT.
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
