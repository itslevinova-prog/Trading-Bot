# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 00:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’487,34 USDT wert (-5,13 %, Kursstand 16.12.2026 00:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’356,78 USDT | 3,57 % | 8,69 Pp. | 213 | 291,49 USDT | 1,31× |
| a | normal | 8’892,42 USDT | -11,08 % | -5,95 Pp. | 141 | 295,72 USDT | -3,51× |
| a | aggressiv | 8’479,83 USDT | -15,20 % | -10,08 Pp. | 94 | 334,49 USDT | -4,49× |
| b | vorsichtig | 9’811,97 USDT | -1,88 % | 3,25 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’704,42 USDT | -2,96 % | 2,17 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’409,29 USDT | -5,91 % | -0,78 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’177,11 USDT | 1,77 % | 10,51 Pp. | 175 | 142,12 USDT | 1,27× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’670,74 USDT | -3,29 % | 5,45 Pp. | 140 | 184,91 USDT | -2,13× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’365,98 USDT | -6,34 % | 2,40 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’129,24 USDT | 1,29 % | 10,03 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’277,05 USDT | 2,77 % | 11,51 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’704,32 USDT | 7,04 % | 15,78 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’379,08000000 USDT (16.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74070000 USDT (16.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53200000 USDT (16.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00230400 USDT (16.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04369000 USDT (16.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11950000 USDT (16.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09610000 USDT (16.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’379,08000000 USDT (16.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74070000 USDT (16.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53200000 USDT (16.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00230400 USDT (16.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04369000 USDT (16.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11950000 USDT (16.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09610000 USDT (16.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’379,08000000 USDT (16.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74070000 USDT (16.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04369000 USDT (16.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11950000 USDT (16.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09610000 USDT (16.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’300,06000000 USDT (16.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’300,06000000 USDT (16.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’300,06000000 USDT (16.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’379,08000000 USDT (16.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74070000 USDT (16.12.2026 00:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09560000 USDT (16.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53200000 USDT (16.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,04000000 USDT (16.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00230400 USDT (16.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04369000 USDT (16.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11950000 USDT (16.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09610000 USDT (16.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’379,08000000 USDT (16.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74070000 USDT (16.12.2026 00:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09560000 USDT (16.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53200000 USDT (16.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,04000000 USDT (16.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00230400 USDT (16.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04369000 USDT (16.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11950000 USDT (16.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09610000 USDT (16.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’379,08000000 USDT (16.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74070000 USDT (16.12.2026 00:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09560000 USDT (16.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53200000 USDT (16.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’300,06000000 USDT (16.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,04000000 USDT (16.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’300,06000000 USDT (16.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,04000000 USDT (16.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’300,06000000 USDT (16.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,04000000 USDT (16.12.2026 00:01 UTC).

## Letzte 15 Trades

- **BTC (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 47’556,76928571 USDT aus 3 × ATR (581,35642857), Menge 0,02758707, Einsatz 1’263,84 USDT, geplantes Verlustrisiko 50,69 USDT, Einstiegsgebühr 1,26 USDT.
  - Ausstieg 15.12.2026 21:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 45’380,75000000 USDT, Gebühr 1,25 USDT, Ergebnis vor Gebühren 11,92 USDT, nach Gebühren 9,40 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 47’556,76928571 USDT aus 3 × ATR (581,35642857), Menge 0,04291830, Einsatz 1’966,20 USDT, geplantes Verlustrisiko 78,86 USDT, Einstiegsgebühr 1,97 USDT.
  - Ausstieg 15.12.2026 21:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 45’380,75000000 USDT, Gebühr 1,95 USDT, Ergebnis vor Gebühren 18,54 USDT, nach Gebühren 14,62 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 47’556,76928571 USDT aus 3 × ATR (581,35642857), Menge 0,00020699, Einsatz 9,48 USDT, geplantes Verlustrisiko 0,38 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 15.12.2026 21:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 45’380,75000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,09 USDT, nach Gebühren 0,07 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 49’300,83857143 USDT aus 3 × ATR (581,35642857), Menge 0,01398821, Einsatz 640,84 USDT, geplantes Verlustrisiko 50,12 USDT, Einstiegsgebühr 0,64 USDT.
  - Ausstieg 15.12.2026 21:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 45’380,75000000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren 6,04 USDT, nach Gebühren 4,77 USDT.
- **BTC (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 13:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xad4e80…67f5`). Beim Folgecheck: Binance-Kurs 45’812,70000000, Hyperliquid-Kurs 45’792,50000000 USDT. Stop 49’300,83857143 USDT aus 3 × ATR (581,35642857), Menge 0,02629608, Einsatz 1’204,69 USDT, geplantes Verlustrisiko 94,23 USDT, Einstiegsgebühr 1,20 USDT.
  - Ausstieg 15.12.2026 21:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 45’380,75000000 USDT, Gebühr 1,19 USDT, Ergebnis vor Gebühren 11,36 USDT, nach Gebühren 8,96 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,10597857 USDT aus 3 × ATR (0,00199286), Menge 8’227,21364771, Einsatz 822,72 USDT, geplantes Verlustrisiko 50,88 USDT, Einstiegsgebühr 0,82 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,10597857 USDT aus 3 × ATR (0,00199286), Menge 860,71912676, Einsatz 86,07 USDT, geplantes Verlustrisiko 5,32 USDT, Einstiegsgebühr 0,09 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,10597857 USDT aus 3 × ATR (0,00199286), Menge 81,31249597, Einsatz 8,13 USDT, geplantes Verlustrisiko 0,50 USDT, Einstiegsgebühr 0,01 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,11195714 USDT aus 3 × ATR (0,00199286), Menge 4’127,52308853, Einsatz 412,75 USDT, geplantes Verlustrisiko 50,23 USDT, Einstiegsgebühr 0,41 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 18:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,10000000, Hyperliquid-Kurs 0,09991000 USDT. Stop 0,11195714 USDT aus 3 × ATR (0,00199286), Menge 5’798,66880523, Einsatz 579,87 USDT, geplantes Verlustrisiko 70,56 USDT, Einstiegsgebühr 0,58 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01268643 USDT aus 3 × ATR (0,00042214), Menge 38’709,40581924, Einsatz 442,06 USDT, geplantes Verlustrisiko 49,96 USDT, Einstiegsgebühr 0,44 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren 143,22 USDT, nach Gebühren 142,48 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01268643 USDT aus 3 × ATR (0,00042214), Menge 3’992,82982360, Einsatz 45,60 USDT, geplantes Verlustrisiko 5,15 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren 14,77 USDT, nach Gebühren 14,70 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01395286 USDT aus 3 × ATR (0,00042214), Menge 19’548,35461479, Einsatz 223,24 USDT, geplantes Verlustrisiko 50,01 USDT, Einstiegsgebühr 0,22 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren 72,33 USDT, nach Gebühren 71,95 USDT.
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 12.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,01142000, Hyperliquid-Kurs 0,01124000 USDT. Stop 0,01395286 USDT aus 3 × ATR (0,00042214), Menge 37’042,74859219, Einsatz 423,03 USDT, geplantes Verlustrisiko 94,76 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 15.12.2026 14:11 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00772000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren 137,06 USDT, nach Gebühren 136,35 USDT.
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 13:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12228500 USDT. Stop 0,12594286 USDT aus 3 × ATR (0,00121429), Menge 13’044,62511696, Einsatz 1’595,36 USDT, geplantes Verlustrisiko 50,76 USDT, Einstiegsgebühr 1,60 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-15 (UTC).

Die Auswahl für 2026-12-16 (UTC) läuft. 1 von 10 Konten bereits bestätigt.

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
