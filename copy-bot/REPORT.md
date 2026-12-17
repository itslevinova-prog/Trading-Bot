# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 17.12.2026 01:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’597,77 USDT wert (-4,02 %, Kursstand 17.12.2026 01:31 UTC).

### Aktive Varianten

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’091,58 USDT | 0,92 % | 8,59 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’200,71 USDT | 2,01 % | 9,69 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’552,93 USDT | 5,53 % | 13,21 Pp. | 8 | 41,82 USDT | 20,22× |
| e (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | 0,00 Pp. | 0 | 0,00 USDT | — |
| e (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | 0,00 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 3-prozent | 10’000,00 USDT | 0,00 % | 0,00 Pp. | 0 | 0,00 USDT | — |
| f (ab 17.12.2026 01:31 UTC) | 5-prozent | 10’000,00 USDT | 0,00 % | 0,00 Pp. | 0 | 0,00 USDT | — |

### Stillgelegt (seit 16.12.2026, keine neuen Trades)

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’190,00 USDT | 1,90 % | 5,92 Pp. | 391 | 392,63 USDT | 0,96× |
| a | normal | 8’901,01 USDT | -10,99 % | -6,97 Pp. | 304 | 377,26 USDT | -2,66× |
| a | aggressiv | 8’536,43 USDT | -14,64 % | -10,61 Pp. | 112 | 336,39 USDT | -4,46× |
| b | vorsichtig | 9’795,99 USDT | -2,04 % | 1,98 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’672,79 USDT | -3,27 % | 0,75 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’347,89 USDT | -6,52 % | -2,50 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’688,08 USDT | -3,12 % | 4,56 Pp. | 614 | 433,80 USDT | 0,18× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’472,05 USDT | -5,28 % | 2,40 Pp. | 327 | 240,08 USDT | -1,57× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’236,16 USDT | -7,64 % | 0,04 Pp. | 144 | 227,32 USDT | -3,58× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b, d, e und f kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

**e**: kauft wie d (mindestens drei der ausgewählten Konten halten gerade dieselbe Position). Kein eigener Stop, kein Zeitlimit: e verkauft erst, wenn alle kopierten Konten ausgestiegen sind. Einsatz 3 % bzw. 5 % des Kontos pro Position.

**f**: kauft wie d und e, Einsatz 3 % bzw. 5 %. Ausstieg nach der Regel aus dem [Ausstiegs-Labor](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-lab/copy-bot/EXIT_LAB.md): Trader + Stop 6× ATR + max. 3 Tage.

**d**: kauft per Mehrheit wie e, setzt den Stop beim 6-Fachen der Stundenschwankung (ATR), höchstens drei Tage, verkauft spätestens, wenn keines seiner kopierten Konten die Position mehr hält. Grösse über das Risiko bis zum Stop.

**Stillgelegt seit 16.12.2026**: a (jede neue Position eines Kontos, Stop 3× ATR), b (Mehrheit, Stop 3× ATR) und c (wie a, Stop 6× ATR) machten Minus, vor allem durch die eigenen Stops. Sie eröffnen keine neuen Trades mehr; offene laufen nach den alten Regeln aus.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT aus 3 × ATR, Menge 1,23192734. Letzter Kurs 1’385,14000000 USDT (17.12.2026 01:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT aus 3 × ATR, Menge 2’077,28503571. Letzter Kurs 0,73750000 USDT (17.12.2026 01:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT aus 3 × ATR, Menge 1’908,23226797. Letzter Kurs 0,53300000 USDT (17.12.2026 01:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT aus 3 × ATR, Menge 398’510,63128578. Letzter Kurs 0,00244600 USDT (17.12.2026 01:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’172,20018371. Letzter Kurs 0,03812000 USDT (17.12.2026 01:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT aus 3 × ATR, Menge 13’044,62511696. Letzter Kurs 0,12080000 USDT (17.12.2026 01:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT aus 3 × ATR, Menge 8’227,21364771. Letzter Kurs 0,09990000 USDT (17.12.2026 01:31 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT aus 3 × ATR, Menge 3’288,03772156. Letzter Kurs 0,00278000 USDT (17.12.2026 01:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT aus 3 × ATR, Menge 0,76274517. Letzter Kurs 1’385,14000000 USDT (17.12.2026 01:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT aus 3 × ATR, Menge 3’596,29532555. Letzter Kurs 0,73750000 USDT (17.12.2026 01:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT aus 3 × ATR, Menge 3’305,33457727. Letzter Kurs 0,53300000 USDT (17.12.2026 01:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT aus 3 × ATR, Menge 127’919,00613848. Letzter Kurs 0,00244600 USDT (17.12.2026 01:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 13’978,53362590. Letzter Kurs 0,03812000 USDT (17.12.2026 01:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT aus 3 × ATR, Menge 40,30207650. Letzter Kurs 0,12080000 USDT (17.12.2026 01:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT aus 3 × ATR, Menge 860,71912676. Letzter Kurs 0,09990000 USDT (17.12.2026 01:31 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT aus 3 × ATR, Menge 4’195,40383249. Letzter Kurs 0,00278000 USDT (17.12.2026 01:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 21:46 UTC, Stop 0,01058643 USDT aus 3 × ATR, Menge 0,00000000. Letzter Kurs 0,01128000 USDT (17.12.2026 01:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT aus 3 × ATR, Menge 1,79299828. Letzter Kurs 1’385,14000000 USDT (17.12.2026 01:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT aus 3 × ATR, Menge 6’780,30239830. Letzter Kurs 0,73750000 USDT (17.12.2026 01:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT aus 3 × ATR, Menge 8’375,74624500. Letzter Kurs 0,03812000 USDT (17.12.2026 01:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT aus 3 × ATR, Menge 11,05225528. Letzter Kurs 0,12080000 USDT (17.12.2026 01:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT aus 3 × ATR, Menge 81,31249597. Letzter Kurs 0,09990000 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,03099539. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,06134678. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT aus 3 × ATR, Menge 0,11907946. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT aus 6 × ATR, Menge 0,66483013. Letzter Kurs 1’385,14000000 USDT (17.12.2026 01:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’049,10466159. Letzter Kurs 0,73750000 USDT (17.12.2026 01:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT aus 6 × ATR, Menge 4’695,42283868. Letzter Kurs 0,10290000 USDT (17.12.2026 01:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 952,92000469. Letzter Kurs 0,53300000 USDT (17.12.2026 01:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT aus 6 × ATR, Menge 9,11796215. Letzter Kurs 65,24000000 USDT (17.12.2026 01:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT aus 6 × ATR, Menge 199’083,48217175. Letzter Kurs 0,00244600 USDT (17.12.2026 01:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 4’075,72659695. Letzter Kurs 0,03812000 USDT (17.12.2026 01:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT aus 6 × ATR, Menge 6’657,19098557. Letzter Kurs 0,12080000 USDT (17.12.2026 01:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 4’127,52308853. Letzter Kurs 0,09990000 USDT (17.12.2026 01:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT aus 6 × ATR, Menge 140,91249783. Letzter Kurs 0,04535200 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:06 UTC, Stop 47’273,31428571 USDT aus 6 × ATR, Menge 0,00524045. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT aus 6 × ATR, Menge 175’579,91528531. Letzter Kurs 0,00278000 USDT (17.12.2026 01:31 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 17.12.2026 00:06 UTC, Stop 0,07189143 USDT aus 6 × ATR, Menge 452,51175597. Letzter Kurs 0,06242000 USDT (17.12.2026 01:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT aus 6 × ATR, Menge 1,26258382. Letzter Kurs 1’385,14000000 USDT (17.12.2026 01:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 1’984,30466871. Letzter Kurs 0,73750000 USDT (17.12.2026 01:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT aus 6 × ATR, Menge 8’894,39495889. Letzter Kurs 0,10290000 USDT (17.12.2026 01:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’805,30373293. Letzter Kurs 0,53300000 USDT (17.12.2026 01:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT aus 6 × ATR, Menge 17,26894327. Letzter Kurs 65,24000000 USDT (17.12.2026 01:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT aus 6 × ATR, Menge 376’179,61895756. Letzter Kurs 0,00244600 USDT (17.12.2026 01:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT aus 6 × ATR, Menge 7’636,47438714. Letzter Kurs 0,03812000 USDT (17.12.2026 01:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT aus 6 × ATR, Menge 403,77384891. Letzter Kurs 0,12080000 USDT (17.12.2026 01:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT aus 6 × ATR, Menge 5’798,66880523. Letzter Kurs 0,09990000 USDT (17.12.2026 01:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT aus 6 × ATR, Menge 69,85211788. Letzter Kurs 0,04535200 USDT (17.12.2026 01:31 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT aus 6 × ATR, Menge 5’909,16081743. Letzter Kurs 0,00278000 USDT (17.12.2026 01:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT aus 6 × ATR, Menge 2,42382170. Letzter Kurs 1’385,14000000 USDT (17.12.2026 01:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT aus 6 × ATR, Menge 3’835,91873672. Letzter Kurs 0,73750000 USDT (17.12.2026 01:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT aus 6 × ATR, Menge 17’234,09362474. Letzter Kurs 0,10290000 USDT (17.12.2026 01:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT aus 6 × ATR, Menge 1’473,78156017. Letzter Kurs 0,53300000 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,01620805. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT aus 6 × ATR, Menge 9,15794896. Letzter Kurs 65,24000000 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,03240045. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT aus 6 × ATR, Menge 18,63827703. Letzter Kurs 65,24000000 USDT (17.12.2026 01:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT aus 6 × ATR, Menge 0,05976398. Letzter Kurs 44’815,67000000 USDT (17.12.2026 01:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT aus 6 × ATR, Menge 37,67904191. Letzter Kurs 65,24000000 USDT (17.12.2026 01:31 UTC).

## Letzte 15 Trades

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
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06620000, Hyperliquid-Kurs 0,06600000 USDT. Stop 0,06028571 USDT aus 6 × ATR (ATR 0,00098571), Menge 8’151,06337028, Einsatz 539,60 USDT, geplantes Verlustrisiko 49,24 USDT, Einstiegsgebühr 0,54 USDT.
  - Ausstieg 17.12.2026 01:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06630000 USDT, Gebühr 0,54 USDT, Ergebnis vor Gebühren 0,82 USDT, nach Gebühren -0,26 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10070000, Hyperliquid-Kurs 0,10074000 USDT. Stop 0,08938571 USDT aus 6 × ATR (ATR 0,00188571), Menge 3’862,75662039, Einsatz 388,98 USDT, geplantes Verlustrisiko 44,44 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 17.12.2026 01:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,10050000 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren -0,77 USDT, nach Gebühren -1,55 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07207143 USDT aus 3 × ATR (ATR 0,00095714), Menge 10’927,52649231, Einsatz 756,18 USDT, geplantes Verlustrisiko 32,92 USDT, Einstiegsgebühr 0,76 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06980000 USDT, Gebühr 0,76 USDT, Ergebnis vor Gebühren -6,56 USDT, nach Gebühren -8,08 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07207143 USDT aus 3 × ATR (ATR 0,00095714), Menge 2’237,93815304, Einsatz 154,87 USDT, geplantes Verlustrisiko 6,74 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06980000 USDT, Gebühr 0,16 USDT, Ergebnis vor Gebühren -1,34 USDT, nach Gebühren -1,65 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07494286 USDT aus 6 × ATR (ATR 0,00095714), Menge 8’308,63515761, Einsatz 574,96 USDT, geplantes Verlustrisiko 48,91 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06980000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren -4,99 USDT, nach Gebühren -6,14 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 23:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09680000, Hyperliquid-Kurs 0,09655500 USDT. Stop 0,08535714 USDT aus 6 × ATR (ATR 0,00190714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,09650000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07494286 USDT aus 6 × ATR (ATR 0,00095714), Menge 2’320,58141107, Einsatz 160,58 USDT, geplantes Verlustrisiko 13,66 USDT, Einstiegsgebühr 0,16 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06980000 USDT, Gebühr 0,16 USDT, Ergebnis vor Gebühren -1,39 USDT, nach Gebühren -1,71 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06000000, Hyperliquid-Kurs 0,05988000 USDT. Stop 0,05757857 USDT aus 3 × ATR (ATR 0,00080714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06110000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06000000, Hyperliquid-Kurs 0,05988000 USDT. Stop 0,05515714 USDT aus 6 × ATR (ATR 0,00080714), Menge 6’711,49042072, Einsatz 402,69 USDT, geplantes Verlustrisiko 33,28 USDT, Einstiegsgebühr 0,40 USDT.
  - Ausstieg 17.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,06110000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren 7,38 USDT, nach Gebühren 6,57 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32610000, Hyperliquid-Kurs 0,32575000 USDT. Stop 0,30021429 USDT aus 6 × ATR (ATR 0,00431429), Menge 588,75655077, Einsatz 191,99 USDT, geplantes Verlustrisiko 15,61 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 17.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d/e/f: alle kopierten Konten draussen). Kurs 0,32700000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren 0,53 USDT, nach Gebühren 0,15 USDT.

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
