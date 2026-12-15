# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 15.12.2026 12:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’745,26 USDT wert (-2,55 %, Kursstand 15.12.2026 12:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’179,41 USDT | 1,79 % | 4,34 Pp. | 209 | 283,72 USDT | 1,19× |
| a | normal | 8’738,31 USDT | -12,62 % | -10,07 Pp. | 137 | 288,06 USDT | -3,20× |
| a | aggressiv | 8’348,40 USDT | -16,52 % | -13,97 Pp. | 92 | 333,54 USDT | -4,41× |
| b | vorsichtig | 9’802,92 USDT | -1,97 % | 0,58 Pp. | 12 | 40,06 USDT | -3,82× |
| b | normal | 9’686,82 USDT | -3,13 % | -0,58 Pp. | 12 | 62,43 USDT | -3,89× |
| b | aggressiv | 9’373,21 USDT | -6,27 % | -3,72 Pp. | 10 | 102,35 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’030,15 USDT | 0,30 % | 6,56 Pp. | 173 | 139,27 USDT | 0,71× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’433,16 USDT | -5,67 % | 0,59 Pp. | 138 | 181,23 USDT | -3,02× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’099,02 USDT | -9,01 % | -2,75 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’116,32 USDT | 1,16 % | 7,42 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’251,45 USDT | 2,51 % | 8,77 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’659,47 USDT | 6,59 % | 12,85 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00788000 USDT (15.12.2026 12:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’391,65000000 USDT (15.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,75250000 USDT (15.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 9’418,61290465. Letzter Kurs 0,10490000 USDT (15.12.2026 12:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,55300000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 62,66071429 USDT, Menge 18,23895869. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00236100 USDT (15.12.2026 12:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00788000 USDT (15.12.2026 12:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’391,65000000 USDT (15.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,75250000 USDT (15.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 16’316,04133051. Letzter Kurs 0,10490000 USDT (15.12.2026 12:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,55300000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 62,66071429 USDT, Menge 19,60727294. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00236100 USDT (15.12.2026 12:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’391,65000000 USDT (15.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,75250000 USDT (15.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,10517143 USDT, Menge 4’944,17028647. Letzter Kurs 0,10490000 USDT (15.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 45’504,39000000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 62,75071429 USDT, Menge 17,42180851. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 45’504,39000000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 62,75071429 USDT, Menge 34,67683891. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 45’504,39000000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 07:06 UTC, Stop 62,75071429 USDT, Menge 66,13574265. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00788000 USDT (15.12.2026 12:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’391,65000000 USDT (15.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,75250000 USDT (15.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10490000 USDT (15.12.2026 12:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,55300000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00236100 USDT (15.12.2026 12:26 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00788000 USDT (15.12.2026 12:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’391,65000000 USDT (15.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,75250000 USDT (15.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10490000 USDT (15.12.2026 12:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,55300000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00236100 USDT (15.12.2026 12:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’391,65000000 USDT (15.12.2026 12:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,75250000 USDT (15.12.2026 12:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10490000 USDT (15.12.2026 12:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,55300000 USDT (15.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 45’504,39000000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 45’504,39000000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 45’504,39000000 USDT (15.12.2026 12:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,32000000 USDT (15.12.2026 12:26 UTC).

## Letzte 15 Trades

- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,00232900, Hyperliquid-Kurs 0,00232700 USDT. Stop 0,00245307 USDT aus 3 × ATR (0,00004136), Menge 398’510,63128578, Einsatz 928,13 USDT, geplantes Verlustrisiko 51,35 USDT, Einstiegsgebühr 0,93 USDT.
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,00232900, Hyperliquid-Kurs 0,00232700 USDT. Stop 0,00245307 USDT aus 3 × ATR (0,00004136), Menge 127’919,00613848, Einsatz 297,92 USDT, geplantes Verlustrisiko 16,48 USDT, Einstiegsgebühr 0,30 USDT.
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,00232900, Hyperliquid-Kurs 0,00232700 USDT. Stop 0,00257714 USDT aus 3 × ATR (0,00004136), Menge 199’083,48217175, Einsatz 463,67 USDT, geplantes Verlustrisiko 50,38 USDT, Einstiegsgebühr 0,46 USDT.
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,00232900, Hyperliquid-Kurs 0,00232700 USDT. Stop 0,00257714 USDT aus 3 × ATR (0,00004136), Menge 376’179,61895756, Einsatz 876,12 USDT, geplantes Verlustrisiko 95,19 USDT, Einstiegsgebühr 0,88 USDT.
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 11:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00867300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00897171 USDT aus 3 × ATR (0,00009957), Menge 44’004,92463727, Einsatz 381,65 USDT, geplantes Verlustrisiko 13,49 USDT, Einstiegsgebühr 0,17 USDT.
  - Ausstieg 15.12.2026 11:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00782700 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren 37,23 USDT, nach Gebühren 36,90 USDT.
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**
  - Einstieg 12.12.2026 11:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00867300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00897171 USDT aus 3 × ATR (0,00009957), Menge 34’070,14227589, Einsatz 295,49 USDT, geplantes Verlustrisiko 10,45 USDT, Einstiegsgebühr 0,13 USDT.
  - Ausstieg 15.12.2026 11:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00782700 USDT, Gebühr 0,12 USDT, Ergebnis vor Gebühren 28,82 USDT, nach Gebühren 28,57 USDT.
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 11:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,00867300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,00927043 USDT aus 3 × ATR (0,00009957), Menge 70’977,03604095, Einsatz 615,58 USDT, geplantes Verlustrisiko 42,98 USDT, Einstiegsgebühr 0,28 USDT.
  - Ausstieg 15.12.2026 11:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00782700 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren 60,05 USDT, nach Gebühren 59,52 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 13,29576057, Einsatz 1’866,72 USDT, geplantes Verlustrisiko 49,61 USDT, Einstiegsgebühr 1,68 USDT.
  - Ausstieg 15.12.2026 08:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 120,61500000 USDT, Gebühr 1,44 USDT, Ergebnis vor Gebühren 263,06 USDT, nach Gebühren 259,93 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 26,38281531, Einsatz 3’704,15 USDT, geplantes Verlustrisiko 98,45 USDT, Einstiegsgebühr 3,33 USDT.
  - Ausstieg 15.12.2026 08:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 120,61500000 USDT, Gebühr 2,86 USDT, Ergebnis vor Gebühren 521,98 USDT, nach Gebühren 515,79 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,87571429 USDT aus 3 × ATR (0,57928571), Menge 49,84755459, Einsatz 6’998,60 USDT, geplantes Verlustrisiko 186,01 USDT, Einstiegsgebühr 6,30 USDT.
  - Ausstieg 15.12.2026 08:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 120,61500000 USDT, Gebühr 5,41 USDT, Ergebnis vor Gebühren 986,23 USDT, nach Gebühren 974,52 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 15.12.2026 08:51 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,00000000, Hyperliquid-Kurs 59,90550000 USDT. Stop 65,58857143 USDT aus 3 × ATR (0,93142857), Menge 37,67904191, Einsatz 2’260,74 USDT, geplantes Verlustrisiko 215,30 USDT, Einstiegsgebühr 2,26 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 62,66071429 USDT aus 3 × ATR (0,90357143), Menge 18,23895869, Einsatz 1’093,43 USDT, geplantes Verlustrisiko 51,68 USDT, Einstiegsgebühr 1,09 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 62,66071429 USDT aus 3 × ATR (0,90357143), Menge 19,60727294, Einsatz 1’175,46 USDT, geplantes Verlustrisiko 55,55 USDT, Einstiegsgebühr 1,18 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 65,37142857 USDT aus 3 × ATR (0,90357143), Menge 9,11796215, Einsatz 546,62 USDT, geplantes Verlustrisiko 50,58 USDT, Einstiegsgebühr 0,55 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 65,37142857 USDT aus 3 × ATR (0,90357143), Menge 17,26894327, Einsatz 1’035,27 USDT, geplantes Verlustrisiko 95,79 USDT, Einstiegsgebühr 1,04 USDT.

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
