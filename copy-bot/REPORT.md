# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 01:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’768,16 USDT wert (-2,32 %, Kursstand 15.12.2026 01:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’294,53 USDT | 2,95 % | 5,26 Pp. | 207 | 278,82 USDT | 1,07× |
| a | normal | 8’909,69 USDT | -10,90 % | -8,58 Pp. | 135 | 282,43 USDT | -3,31× |
| a | aggressiv | 8’399,94 USDT | -16,00 % | -13,68 Pp. | 92 | 333,05 USDT | -4,41× |
| b | vorsichtig | 9’822,95 USDT | -1,77 % | 0,55 Pp. | 12 | 39,01 USDT | -3,82× |
| b | normal | 9’726,73 USDT | -2,73 % | -0,41 Pp. | 12 | 60,35 USDT | -3,89× |
| b | aggressiv | 9’449,10 USDT | -5,51 % | -3,19 Pp. | 10 | 98,37 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’088,20 USDT | 0,88 % | 6,92 Pp. | 172 | 137,03 USDT | 0,27× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’540,59 USDT | -4,59 % | 1,45 Pp. | 138 | 177,46 USDT | -3,02× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’221,80 USDT | -7,78 % | -1,74 Pp. | 107 | 224,72 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’134,15 USDT | 1,34 % | 7,38 Pp. | 7 | 13,98 USDT | -10,44× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’287,44 USDT | 2,87 % | 8,91 Pp. | 7 | 26,83 USDT | -9,96× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’732,42 USDT | 7,32 % | 13,36 Pp. | 7 | 34,15 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,21000000 USDT (15.12.2026 01:36 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00781200 USDT (15.12.2026 01:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00806000 USDT (15.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’390,58000000 USDT (15.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74890000 USDT (15.12.2026 01:36 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,21000000 USDT (15.12.2026 01:36 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00781200 USDT (15.12.2026 01:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00806000 USDT (15.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’390,58000000 USDT (15.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74890000 USDT (15.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’390,58000000 USDT (15.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74890000 USDT (15.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’611,30000000 USDT (15.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’611,30000000 USDT (15.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’611,30000000 USDT (15.12.2026 01:36 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00781200 USDT (15.12.2026 01:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00806000 USDT (15.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’390,58000000 USDT (15.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74890000 USDT (15.12.2026 01:36 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00806000 USDT (15.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’390,58000000 USDT (15.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74890000 USDT (15.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’390,58000000 USDT (15.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74890000 USDT (15.12.2026 01:36 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 120,17500000 USDT (15.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’611,30000000 USDT (15.12.2026 01:36 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 120,17500000 USDT (15.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’611,30000000 USDT (15.12.2026 01:36 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 120,17500000 USDT (15.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’611,30000000 USDT (15.12.2026 01:36 UTC).

## Letzte 15 Trades

- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (0,00775714), Menge 2’077,28503571, Einsatz 1’555,06 USDT, geplantes Verlustrisiko 51,50 USDT, Einstiegsgebühr 1,56 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (0,00775714), Menge 3’596,29532555, Einsatz 2’692,19 USDT, geplantes Verlustrisiko 89,16 USDT, Einstiegsgebühr 2,69 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,77187143 USDT aus 3 × ATR (0,00775714), Menge 6’780,30239830, Einsatz 5’075,73 USDT, geplantes Verlustrisiko 168,10 USDT, Einstiegsgebühr 5,08 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,79514286 USDT aus 3 × ATR (0,00775714), Menge 1’049,10466159, Einsatz 785,36 USDT, geplantes Verlustrisiko 50,45 USDT, Einstiegsgebühr 0,79 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,79514286 USDT aus 3 × ATR (0,00775714), Menge 1’984,30466871, Einsatz 1’485,45 USDT, geplantes Verlustrisiko 95,42 USDT, Einstiegsgebühr 1,49 USDT.
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 15.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x8717fc…6a97`). Beim Folgecheck: Binance-Kurs 0,74860000, Hyperliquid-Kurs 0,74819500 USDT. Stop 0,79514286 USDT aus 3 × ATR (0,00775714), Menge 3’835,91873672, Einsatz 2’871,57 USDT, geplantes Verlustrisiko 184,46 USDT, Einstiegsgebühr 2,87 USDT.
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00848600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00875600 USDT aus 3 × ATR (0,00009000), Menge 170’474,57255846, Einsatz 1’446,65 USDT, geplantes Verlustrisiko 47,35 USDT, Einstiegsgebühr 0,65 USDT.
  - Ausstieg 15.12.2026 01:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00779200 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren 118,31 USDT, nach Gebühren 117,06 USDT.
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00848600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00902600 USDT aus 3 × ATR (0,00009000), Menge 91’308,75336724, Einsatz 774,85 USDT, geplantes Verlustrisiko 50,03 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 15.12.2026 01:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00779200 USDT, Gebühr 0,32 USDT, Ergebnis vor Gebühren 63,37 USDT, nach Gebühren 62,70 USDT.
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**
  - Einstieg 12.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00848600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00902600 USDT aus 3 × ATR (0,00009000), Menge 15’575,76937971, Einsatz 132,18 USDT, geplantes Verlustrisiko 8,53 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 15.12.2026 01:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00779200 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 10,81 USDT, nach Gebühren 10,70 USDT.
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
