# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 17.12.2026 01:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’666,36 USDT wert (-3,34 %, Kursstand 17.12.2026 01:46 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’083,41 USDT | 0,83 % | 7,85 Pp. | 9 | 16,57 USDT | 5,83× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’184,26 USDT | 1,84 % | 8,86 Pp. | 9 | 32,03 USDT | 6,58× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’512,09 USDT | 5,12 % | 12,14 Pp. | 9 | 44,30 USDT | 12,70× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -0,71 Pp. | 0 | 0,00 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -0,71 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | -0,71 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | -0,71 Pp. | 0 | 0,00 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’126,15 USDT | 1,26 % | 4,60 Pp. | 392 | 393,61 USDT | 0,81× |
| a | normal | 8’842,78 USDT | -11,57 % | -8,24 Pp. | 306 | 377,57 USDT | -2,70× |
| a | aggressiv | 8’495,94 USDT | -15,04 % | -11,70 Pp. | 112 | 336,39 USDT | -4,46× |
| b | vorsichtig | 9’786,06 USDT | -2,14 % | 1,20 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’653,14 USDT | -3,47 % | -0,13 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’309,75 USDT | -6,90 % | -3,57 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’642,28 USDT | -3,58 % | 3,44 Pp. | 616 | 434,39 USDT | 0,07× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’407,63 USDT | -5,92 % | 1,10 Pp. | 329 | 241,21 USDT | -1,95× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’172,90 USDT | -8,27 % | -1,25 Pp. | 144 | 227,32 USDT | -3,58× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT aus 3 × ATR, Menge 1,23192734. Letzter Kurs 1’391,56000000 USDT (17.12.2026 01:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT aus 3 × ATR, Menge 2’077,28503571. Letzter Kurs 0,74160000 USDT (17.12.2026 01:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT aus 3 × ATR, Menge 1’908,23226797. Letzter Kurs 0,54300000 USDT (17.12.2026 01:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’172,20018371. Letzter Kurs 0,03825000 USDT (17.12.2026 01:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT aus 3 × ATR, Menge 13’044,62511696. Letzter Kurs 0,12160000 USDT (17.12.2026 01:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT aus 3 × ATR, Menge 8’227,21364771. Letzter Kurs 0,10090000 USDT (17.12.2026 01:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT aus 3 × ATR, Menge 3’288,03772156. Letzter Kurs 0,00280000 USDT (17.12.2026 01:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT aus 3 × ATR, Menge 0,76274517. Letzter Kurs 1’391,56000000 USDT (17.12.2026 01:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT aus 3 × ATR, Menge 3’596,29532555. Letzter Kurs 0,74160000 USDT (17.12.2026 01:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT aus 3 × ATR, Menge 3’305,33457727. Letzter Kurs 0,54300000 USDT (17.12.2026 01:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 13’978,53362590. Letzter Kurs 0,03825000 USDT (17.12.2026 01:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT aus 3 × ATR, Menge 40,30207650. Letzter Kurs 0,12160000 USDT (17.12.2026 01:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT aus 3 × ATR, Menge 860,71912676. Letzter Kurs 0,10090000 USDT (17.12.2026 01:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT aus 3 × ATR, Menge 4’195,40383249. Letzter Kurs 0,00280000 USDT (17.12.2026 01:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT aus 3 × ATR, Menge 1,79299828. Letzter Kurs 1’391,56000000 USDT (17.12.2026 01:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT aus 3 × ATR, Menge 6’780,30239830. Letzter Kurs 0,74160000 USDT (17.12.2026 01:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’375,74624500. Letzter Kurs 0,03825000 USDT (17.12.2026 01:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT aus 3 × ATR, Menge 11,05225528. Letzter Kurs 0,12160000 USDT (17.12.2026 01:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT aus 3 × ATR, Menge 81,31249597. Letzter Kurs 0,10090000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,03099539. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,06134678. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,11907946. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT aus 6 × ATR, Menge 0,66483013. Letzter Kurs 1’391,56000000 USDT (17.12.2026 01:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’049,10466159. Letzter Kurs 0,74160000 USDT (17.12.2026 01:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT aus 6 × ATR, Menge 4’695,42283868. Letzter Kurs 0,10390000 USDT (17.12.2026 01:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 952,92000469. Letzter Kurs 0,54300000 USDT (17.12.2026 01:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT aus 6 × ATR, Menge 199’083,48217175. Letzter Kurs 0,00247300 USDT (17.12.2026 01:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 4’075,72659695. Letzter Kurs 0,03825000 USDT (17.12.2026 01:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT aus 6 × ATR, Menge 6’657,19098557. Letzter Kurs 0,12160000 USDT (17.12.2026 01:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 4’127,52308853. Letzter Kurs 0,10090000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:06 UTC, Stop 47’273,31428571 USDT aus 6 × ATR, Menge 0,00524045. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT aus 6 × ATR, Menge 175’579,91528531. Letzter Kurs 0,00280000 USDT (17.12.2026 01:46 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 17.12.2026 00:06 UTC, Stop 0,07189143 USDT aus 6 × ATR, Menge 452,51175597. Letzter Kurs 0,06355000 USDT (17.12.2026 01:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT aus 6 × ATR, Menge 1,26258382. Letzter Kurs 1’391,56000000 USDT (17.12.2026 01:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’984,30466871. Letzter Kurs 0,74160000 USDT (17.12.2026 01:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT aus 6 × ATR, Menge 8’894,39495889. Letzter Kurs 0,10390000 USDT (17.12.2026 01:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’805,30373293. Letzter Kurs 0,54300000 USDT (17.12.2026 01:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT aus 6 × ATR, Menge 376’179,61895756. Letzter Kurs 0,00247300 USDT (17.12.2026 01:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 7’636,47438714. Letzter Kurs 0,03825000 USDT (17.12.2026 01:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT aus 6 × ATR, Menge 403,77384891. Letzter Kurs 0,12160000 USDT (17.12.2026 01:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 5’798,66880523. Letzter Kurs 0,10090000 USDT (17.12.2026 01:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT aus 6 × ATR, Menge 5’909,16081743. Letzter Kurs 0,00280000 USDT (17.12.2026 01:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT aus 6 × ATR, Menge 2,42382170. Letzter Kurs 1’391,56000000 USDT (17.12.2026 01:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 3’835,91873672. Letzter Kurs 0,74160000 USDT (17.12.2026 01:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT aus 6 × ATR, Menge 17’234,09362474. Letzter Kurs 0,10390000 USDT (17.12.2026 01:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’473,78156017. Letzter Kurs 0,54300000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,01620805. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,03240045. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,05976398. Letzter Kurs 45’135,97000000 USDT (17.12.2026 01:46 UTC).

## Letzte 15 Trades

- **BIO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01106000, Hyperliquid-Kurs 0,01104100 USDT. Stop 0,01058643 USDT aus 3 × ATR (ATR 0,00015786), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 01:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,01138000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 13:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04586000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04109386 USDT aus 6 × ATR (ATR 0,00079436), Menge 140,91249783, Einsatz 6,46 USDT, geplantes Verlustrisiko 0,68 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 01:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,04614000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,04 USDT, nach Gebühren 0,03 USDT.
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 16.12.2026 13:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04586000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04109386 USDT aus 6 × ATR (ATR 0,00079436), Menge 69,85211788, Einsatz 3,20 USDT, geplantes Verlustrisiko 0,34 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 01:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,04614000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,02 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**
  - Einstieg 15.12.2026 08:51 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,00000000, Hyperliquid-Kurs 59,90550000 USDT. Stop 65,58857143 USDT aus 6 × ATR (ATR 0,93142857), Menge 37,67904191, Einsatz 2’260,74 USDT, geplantes Verlustrisiko 215,30 USDT, Einstiegsgebühr 2,26 USDT.
  - Ausstieg 17.12.2026 01:46 UTC. Stop erreicht. Kurs 65,75000000 USDT, Gebühr 2,48 USDT, Ergebnis vor Gebühren -216,65 USDT, nach Gebühren -221,39 USDT.
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 15.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,00232900, Hyperliquid-Kurs 0,00232700 USDT. Stop 0,00245307 USDT aus 3 × ATR (ATR 0,00004136), Menge 398’510,63128578, Einsatz 928,13 USDT, geplantes Verlustrisiko 51,35 USDT, Einstiegsgebühr 0,93 USDT.
  - Ausstieg 17.12.2026 01:41 UTC. Stop erreicht. Kurs 0,00246500 USDT, Gebühr 0,98 USDT, Ergebnis vor Gebühren -54,20 USDT, nach Gebühren -56,11 USDT.
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 15.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 0,00232900, Hyperliquid-Kurs 0,00232700 USDT. Stop 0,00245307 USDT aus 3 × ATR (ATR 0,00004136), Menge 127’919,00613848, Einsatz 297,92 USDT, geplantes Verlustrisiko 16,48 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 17.12.2026 01:41 UTC. Stop erreicht. Kurs 0,00246500 USDT, Gebühr 0,32 USDT, Ergebnis vor Gebühren -17,40 USDT, nach Gebühren -18,01 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 65,46142857 USDT aus 6 × ATR (ATR 0,90357143), Menge 9,15794896, Einsatz 549,84 USDT, geplantes Verlustrisiko 50,80 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 17.12.2026 01:41 UTC. Stop erreicht. Kurs 65,50000000 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren -50,00 USDT, nach Gebühren -51,15 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**
  - Einstieg 15.12.2026 07:06 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`, `0x8717fc…6a97`, `0xfcbbdb…28a6`). Beim Folgecheck: Binance-Kurs 60,04000000, Hyperliquid-Kurs 59,96750000 USDT. Stop 65,46142857 USDT aus 6 × ATR (ATR 0,90357143), Menge 18,63827703, Einsatz 1’119,04 USDT, geplantes Verlustrisiko 103,39 USDT, Einstiegsgebühr 1,12 USDT.
  - Ausstieg 17.12.2026 01:41 UTC. Stop erreicht. Kurs 65,50000000 USDT, Gebühr 1,22 USDT, Ergebnis vor Gebühren -101,76 USDT, nach Gebühren -104,10 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 65,37142857 USDT aus 6 × ATR (ATR 0,90357143), Menge 9,11796215, Einsatz 546,62 USDT, geplantes Verlustrisiko 50,58 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 17.12.2026 01:36 UTC. Stop erreicht. Kurs 65,40000000 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren -49,69 USDT, nach Gebühren -50,84 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 15.12.2026 07:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x4ff65e…88d0`). Beim Folgecheck: Binance-Kurs 59,95000000, Hyperliquid-Kurs 59,89450000 USDT. Stop 65,37142857 USDT aus 6 × ATR (ATR 0,90357143), Menge 17,26894327, Einsatz 1’035,27 USDT, geplantes Verlustrisiko 95,79 USDT, Einstiegsgebühr 1,04 USDT.
  - Ausstieg 17.12.2026 01:36 UTC. Stop erreicht. Kurs 65,40000000 USDT, Gebühr 1,13 USDT, Ergebnis vor Gebühren -94,12 USDT, nach Gebühren -96,28 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,20485714 USDT aus 3 × ATR (ATR 0,02271429), Menge 735,21691356, Einsatz 935,93 USDT, geplantes Verlustrisiko 51,92 USDT, Einstiegsgebühr 0,94 USDT.
  - Ausstieg 17.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 1,35000000 USDT, Gebühr 0,99 USDT, Ergebnis vor Gebühren 56,61 USDT, nach Gebühren 54,68 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,20485714 USDT aus 3 × ATR (ATR 0,02271429), Menge 1’265,64875355, Einsatz 1’611,17 USDT, geplantes Verlustrisiko 89,38 USDT, Einstiegsgebühr 1,61 USDT.
  - Ausstieg 17.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 1,35000000 USDT, Gebühr 1,71 USDT, Ergebnis vor Gebühren 97,45 USDT, nach Gebühren 94,14 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,20485714 USDT aus 3 × ATR (ATR 0,02271429), Menge 39,35707858, Einsatz 50,10 USDT, geplantes Verlustrisiko 2,78 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 17.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 1,35000000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 3,03 USDT, nach Gebühren 2,93 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,13671429 USDT aus 6 × ATR (ATR 0,02271429), Menge 358,06251764, Einsatz 455,81 USDT, geplantes Verlustrisiko 49,66 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 17.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 1,35000000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren 27,57 USDT, nach Gebühren 26,63 USDT.
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 16:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,27300000, Hyperliquid-Kurs 1,27125000 USDT. Stop 1,13671429 USDT aus 6 × ATR (ATR 0,02271429), Menge 700,87950785, Einsatz 892,22 USDT, geplantes Verlustrisiko 97,21 USDT, Einstiegsgebühr 0,89 USDT.
  - Ausstieg 17.12.2026 01:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 1,35000000 USDT, Gebühr 0,95 USDT, Ergebnis vor Gebühren 53,97 USDT, nach Gebühren 52,13 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-17 (UTC).

- `0x0d5d1c…de2a` · Kontowert 117’318,13 USD · Monatsrendite 89,18 % · Schwankung 0,00 % · 68 Trades in 30 Tagen
- `0xc6fb21…f115` · Kontowert 118’120,95 USD · Monatsrendite 18,12 % · Schwankung 0,00 % · 40 Trades in 30 Tagen
- `0xda3bb6…2e0b` · Kontowert 10’412’560,54 USD · Monatsrendite 0,41 % · Schwankung 0,00 % · 91 Trades in 30 Tagen
- `0x589e6f…0ced` · Kontowert 129’454,67 USD · Monatsrendite 52,46 % · Schwankung 2,56 % · 124 Trades in 30 Tagen
- `0x988e96…7d34` · Kontowert 201’228,42 USD · Monatsrendite 0,59 % · Schwankung 0,04 % · 121 Trades in 30 Tagen
- `0x135442…117c` · Kontowert 109’996,71 USD · Monatsrendite 1,47 % · Schwankung 0,10 % · 176 Trades in 30 Tagen
- `0x12c54c…4f53` · Kontowert 102’235,02 USD · Monatsrendite 44,70 % · Schwankung 7,17 % · 230 Trades in 30 Tagen
- `0xb2b8a3…e298` · Kontowert 105’511,50 USD · Monatsrendite 9,00 % · Schwankung 1,72 % · 1302 Trades in 30 Tagen
- `0x25a789…2c3d` · Kontowert 105’553,29 USD · Monatsrendite 6,05 % · Schwankung 1,19 % · 61 Trades in 30 Tagen
- `0x7dc57e…ce8b` · Kontowert 199’093,39 USD · Monatsrendite 33,79 % · Schwankung 7,16 % · 107 Trades in 30 Tagen
