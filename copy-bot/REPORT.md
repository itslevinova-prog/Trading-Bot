# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 17.12.2026 01:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’579,17 USDT wert (-4,21 %, Kursstand 17.12.2026 01:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’193,83 USDT | 1,94 % | 6,15 Pp. | 390 | 391,63 USDT | 0,82× |
| a | normal | 8’901,16 USDT | -10,99 % | -6,78 Pp. | 303 | 375,55 USDT | -2,95× |
| a | aggressiv | 8’540,08 USDT | -14,60 % | -10,39 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’798,68 USDT | -2,01 % | 2,20 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’678,12 USDT | -3,22 % | 0,99 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’358,23 USDT | -6,42 % | -2,21 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’695,11 USDT | -3,05 % | 4,81 Pp. | 612 | 432,77 USDT | 0,12× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’483,77 USDT | -5,16 % | 2,70 Pp. | 326 | 239,13 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’252,07 USDT | -7,48 % | 0,38 Pp. | 144 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’094,00 USDT | 0,94 % | 8,80 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’205,57 USDT | 2,06 % | 9,91 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’562,27 USDT | 5,62 % | 13,48 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’379,49000000 USDT (17.12.2026 01:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73840000 USDT (17.12.2026 01:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53500000 USDT (17.12.2026 01:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00243400 USDT (17.12.2026 01:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03818000 USDT (17.12.2026 01:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12080000 USDT (17.12.2026 01:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,10050000 USDT (17.12.2026 01:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,35300000 USDT (17.12.2026 01:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 3’288,03772156. Letzter Kurs 0,00278000 USDT (17.12.2026 01:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’379,49000000 USDT (17.12.2026 01:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73840000 USDT (17.12.2026 01:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53500000 USDT (17.12.2026 01:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00243400 USDT (17.12.2026 01:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03818000 USDT (17.12.2026 01:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12080000 USDT (17.12.2026 01:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,10050000 USDT (17.12.2026 01:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,35300000 USDT (17.12.2026 01:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 4’195,40383249. Letzter Kurs 0,00278000 USDT (17.12.2026 01:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 21:46 UTC, Stop 0,01058643 USDT, Menge 0,00000000. Letzter Kurs 0,01130000 USDT (17.12.2026 01:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’379,49000000 USDT (17.12.2026 01:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73840000 USDT (17.12.2026 01:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03818000 USDT (17.12.2026 01:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12080000 USDT (17.12.2026 01:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,10050000 USDT (17.12.2026 01:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,35300000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’379,49000000 USDT (17.12.2026 01:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73840000 USDT (17.12.2026 01:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10240000 USDT (17.12.2026 01:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53500000 USDT (17.12.2026 01:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 65,13000000 USDT (17.12.2026 01:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00243400 USDT (17.12.2026 01:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03818000 USDT (17.12.2026 01:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12080000 USDT (17.12.2026 01:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,10050000 USDT (17.12.2026 01:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04556400 USDT (17.12.2026 01:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,35300000 USDT (17.12.2026 01:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,06028571 USDT, Menge 8’151,06337028. Letzter Kurs 0,06640000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:06 UTC, Stop 47’273,31428571 USDT, Menge 0,00524045. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 175’579,91528531. Letzter Kurs 0,00278000 USDT (17.12.2026 01:01 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 17.12.2026 00:06 UTC, Stop 0,07189143 USDT, Menge 452,51175597. Letzter Kurs 0,06306000 USDT (17.12.2026 01:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’379,49000000 USDT (17.12.2026 01:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73840000 USDT (17.12.2026 01:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10240000 USDT (17.12.2026 01:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53500000 USDT (17.12.2026 01:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 65,13000000 USDT (17.12.2026 01:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00243400 USDT (17.12.2026 01:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03818000 USDT (17.12.2026 01:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12080000 USDT (17.12.2026 01:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,10050000 USDT (17.12.2026 01:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04556400 USDT (17.12.2026 01:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,35300000 USDT (17.12.2026 01:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 5’909,16081743. Letzter Kurs 0,00278000 USDT (17.12.2026 01:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’379,49000000 USDT (17.12.2026 01:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73840000 USDT (17.12.2026 01:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10240000 USDT (17.12.2026 01:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53500000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 65,13000000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 65,13000000 USDT (17.12.2026 01:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’728,83000000 USDT (17.12.2026 01:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 65,13000000 USDT (17.12.2026 01:01 UTC).

## Letzte 15 Trades

- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10070000, Hyperliquid-Kurs 0,10074000 USDT. Stop 0,08938571 USDT aus 3 × ATR (0,00188571), Menge 3’862,75662039, Einsatz 388,98 USDT, geplantes Verlustrisiko 44,44 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 17.12.2026 01:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,10050000 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren -0,77 USDT, nach Gebühren -1,55 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07207143 USDT aus 3 × ATR (0,00095714), Menge 10’927,52649231, Einsatz 756,18 USDT, geplantes Verlustrisiko 32,92 USDT, Einstiegsgebühr 0,76 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06980000 USDT, Gebühr 0,76 USDT, Ergebnis vor Gebühren -6,56 USDT, nach Gebühren -8,08 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07207143 USDT aus 3 × ATR (0,00095714), Menge 2’237,93815304, Einsatz 154,87 USDT, geplantes Verlustrisiko 6,74 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06980000 USDT, Gebühr 0,16 USDT, Ergebnis vor Gebühren -1,34 USDT, nach Gebühren -1,65 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07494286 USDT aus 3 × ATR (0,00095714), Menge 8’308,63515761, Einsatz 574,96 USDT, geplantes Verlustrisiko 48,91 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06980000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren -4,99 USDT, nach Gebühren -6,14 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 23:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09680000, Hyperliquid-Kurs 0,09655500 USDT. Stop 0,08535714 USDT aus 3 × ATR (0,00190714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09650000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 22:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06912900 USDT. Stop 0,07494286 USDT aus 3 × ATR (0,00095714), Menge 2’320,58141107, Einsatz 160,58 USDT, geplantes Verlustrisiko 13,66 USDT, Einstiegsgebühr 0,16 USDT.
  - Ausstieg 17.12.2026 00:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06980000 USDT, Gebühr 0,16 USDT, Ergebnis vor Gebühren -1,39 USDT, nach Gebühren -1,71 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06000000, Hyperliquid-Kurs 0,05988000 USDT. Stop 0,05757857 USDT aus 3 × ATR (0,00080714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06110000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06000000, Hyperliquid-Kurs 0,05988000 USDT. Stop 0,05515714 USDT aus 3 × ATR (0,00080714), Menge 6’711,49042072, Einsatz 402,69 USDT, geplantes Verlustrisiko 33,28 USDT, Einstiegsgebühr 0,40 USDT.
  - Ausstieg 17.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06110000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren 7,38 USDT, nach Gebühren 6,57 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32610000, Hyperliquid-Kurs 0,32575000 USDT. Stop 0,30021429 USDT aus 3 × ATR (0,00431429), Menge 588,75655077, Einsatz 191,99 USDT, geplantes Verlustrisiko 15,61 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 17.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,32700000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren 0,53 USDT, nach Gebühren 0,15 USDT.
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07221700 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,06456829 USDT aus 3 × ATR (0,00127479), Menge 6’313,98181991, Einsatz 455,98 USDT, geplantes Verlustrisiko 48,68 USDT, Einstiegsgebühr 0,21 USDT.
  - Ausstieg 17.12.2026 00:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07188200 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren -2,12 USDT, nach Gebühren -2,52 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01238000, Hyperliquid-Kurs 0,01236700 USDT. Stop 0,01133857 USDT aus 3 × ATR (0,00017357), Menge 45’688,40976812, Einsatz 565,62 USDT, geplantes Verlustrisiko 48,66 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 17.12.2026 00:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01238000 USDT, Gebühr 0,57 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -1,13 USDT.
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 23:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00720700, Hyperliquid-Kurs 0,00720500 USDT. Stop 0,00630529 USDT aus 3 × ATR (0,00015029), Menge 53’330,44959251, Einsatz 384,35 USDT, geplantes Verlustrisiko 48,81 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 17.12.2026 00:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00717800 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren -1,55 USDT, nach Gebühren -2,31 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,69300000, Hyperliquid-Kurs 5,69070000 USDT. Stop 5,33257143 USDT aus 3 × ATR (0,06007143), Menge 33,90564858, Einsatz 193,02 USDT, geplantes Verlustrisiko 12,59 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 17.12.2026 00:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,69800000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren 0,17 USDT, nach Gebühren -0,22 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 17.12.2026 00:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12240000, Hyperliquid-Kurs 0,12238000 USDT. Stop 0,11352857 USDT aus 3 × ATR (0,00147857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 17.12.2026 00:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12280000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 22:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00188600, Hyperliquid-Kurs 0,00188200 USDT. Stop 0,00182750 USDT aus 3 × ATR (0,00001950), Menge 3’039,42291418, Einsatz 5,73 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 17.12.2026 00:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00188800 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren -0,01 USDT.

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
