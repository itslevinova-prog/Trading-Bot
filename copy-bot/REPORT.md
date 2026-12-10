# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 05:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’452,42 USDT wert (4,52 %, Kursstand 10.12.2026 05:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’722,73 USDT | -2,77 % | -7,30 Pp. | 146 | 194,26 USDT | -0,61× |
| a | normal | 9’273,81 USDT | -7,26 % | -11,79 Pp. | 81 | 190,58 USDT | -2,80× |
| a | aggressiv | 9’140,11 USDT | -8,60 % | -13,12 Pp. | 57 | 221,73 USDT | -2,84× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -4,74 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -4,96 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -5,27 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’872,60 USDT | -1,27 % | -1,82 Pp. | 89 | 66,53 USDT | -2,02× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’823,24 USDT | -1,77 % | -2,31 Pp. | 74 | 89,29 USDT | -2,39× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’704,32 USDT | -2,96 % | -3,50 Pp. | 61 | 113,44 USDT | -2,17× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’990,49 USDT | -0,10 % | -0,64 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’980,97 USDT | -0,19 % | -0,73 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’961,94 USDT | -0,38 % | -0,92 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10040000 USDT (10.12.2026 05:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 60,95000000 USDT (10.12.2026 05:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,89300000 USDT (10.12.2026 05:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,35450000 USDT (10.12.2026 05:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 793,34000000 USDT (10.12.2026 05:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,26800000 USDT (10.12.2026 05:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 450,22000000 USDT (10.12.2026 05:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 347,91500000 USDT (10.12.2026 05:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 133,18500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 321,80500000 USDT (10.12.2026 05:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 2,11362945. Letzter Kurs 307,49500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 2,22738973. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 04:46 UTC, Stop 460,86000000 USDT, Menge 1,63570692. Letzter Kurs 429,31500000 USDT (10.12.2026 05:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 1,89668577. Letzter Kurs 643,70000000 USDT (10.12.2026 05:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 1,27344769. Letzter Kurs 453,42500000 USDT (10.12.2026 05:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10040000 USDT (10.12.2026 05:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 60,95000000 USDT (10.12.2026 05:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,89300000 USDT (10.12.2026 05:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,35450000 USDT (10.12.2026 05:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 793,34000000 USDT (10.12.2026 05:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,26800000 USDT (10.12.2026 05:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 450,22000000 USDT (10.12.2026 05:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 347,91500000 USDT (10.12.2026 05:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 133,18500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 321,80500000 USDT (10.12.2026 05:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 4,02030451. Letzter Kurs 307,49500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 3,09820450. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 04:46 UTC, Stop 460,86000000 USDT, Menge 3,04581511. Letzter Kurs 429,31500000 USDT (10.12.2026 05:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 0,02262782. Letzter Kurs 643,70000000 USDT (10.12.2026 05:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,01921910. Letzter Kurs 453,42500000 USDT (10.12.2026 05:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 793,34000000 USDT (10.12.2026 05:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 133,18500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 321,80500000 USDT (10.12.2026 05:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 4,32022109. Letzter Kurs 307,49500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 0,01059722. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 04:46 UTC, Stop 460,86000000 USDT, Menge 6,01645125. Letzter Kurs 429,31500000 USDT (10.12.2026 05:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 0,02757314. Letzter Kurs 643,70000000 USDT (10.12.2026 05:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,02136582. Letzter Kurs 453,42500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,35025000 USDT (10.12.2026 05:06 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 244,53000000 USDT (10.12.2026 05:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 60,95000000 USDT (10.12.2026 05:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,89300000 USDT (10.12.2026 05:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,88100000 USDT (10.12.2026 05:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,35450000 USDT (10.12.2026 05:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 91,21000000 USDT (10.12.2026 05:06 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,98460000 USDT (10.12.2026 05:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 793,34000000 USDT (10.12.2026 05:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,26800000 USDT (10.12.2026 05:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 450,22000000 USDT (10.12.2026 05:06 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 133,10500000 USDT (10.12.2026 05:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 347,91500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 321,80500000 USDT (10.12.2026 05:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 45,88650000 USDT (10.12.2026 05:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’795,00000000 USDT (10.12.2026 05:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 1,08557864. Letzter Kurs 307,49500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 1,14650528. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 04:46 UTC, Stop 489,76500000 USDT, Menge 0,84170756. Letzter Kurs 429,31500000 USDT (10.12.2026 05:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 1,18775194. Letzter Kurs 643,70000000 USDT (10.12.2026 05:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,07162032. Letzter Kurs 453,42500000 USDT (10.12.2026 05:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,89300000 USDT (10.12.2026 05:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,88100000 USDT (10.12.2026 05:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,35450000 USDT (10.12.2026 05:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 91,21000000 USDT (10.12.2026 05:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 793,34000000 USDT (10.12.2026 05:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,26800000 USDT (10.12.2026 05:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 321,80500000 USDT (10.12.2026 05:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 45,88650000 USDT (10.12.2026 05:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’795,00000000 USDT (10.12.2026 05:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 2,15968086. Letzter Kurs 307,49500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 2,28079077. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 04:46 UTC, Stop 489,76500000 USDT, Menge 1,67400239. Letzter Kurs 429,31500000 USDT (10.12.2026 05:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 1,25556519. Letzter Kurs 643,70000000 USDT (10.12.2026 05:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 1,30270415. Letzter Kurs 453,42500000 USDT (10.12.2026 05:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,35450000 USDT (10.12.2026 05:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 91,21000000 USDT (10.12.2026 05:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 793,34000000 USDT (10.12.2026 05:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 45,88650000 USDT (10.12.2026 05:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’795,00000000 USDT (10.12.2026 05:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 4,26720753. Letzter Kurs 307,49500000 USDT (10.12.2026 05:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 2,39359981. Letzter Kurs 344,36500000 USDT (10.12.2026 05:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 04:46 UTC, Stop 489,76500000 USDT, Menge 3,23491721. Letzter Kurs 429,31500000 USDT (10.12.2026 05:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 0,02658965. Letzter Kurs 643,70000000 USDT (10.12.2026 05:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,53281945. Letzter Kurs 453,42500000 USDT (10.12.2026 05:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,76600000 USDT (10.12.2026 05:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,76600000 USDT (10.12.2026 05:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,76600000 USDT (10.12.2026 05:06 UTC).

## Letzte 15 Trades

- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 23:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 102,30500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 111,17728571 USDT aus 3 × ATR (2,95742857), Menge 5,39410741, Einsatz 551,84 USDT, geplantes Verlustrisiko 48,89 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 10.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 97,91250000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren 23,69 USDT, nach Gebühren 22,72 USDT.
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 23:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 102,30500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 120,04957143 USDT aus 3 × ATR (2,95742857), Menge 2,75018784, Einsatz 281,36 USDT, geplantes Verlustrisiko 49,35 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 10.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 97,91250000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren 12,08 USDT, nach Gebühren 11,58 USDT.
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 23:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 102,30500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 120,04957143 USDT aus 3 × ATR (2,95742857), Menge 5,46837562, Einsatz 559,44 USDT, geplantes Verlustrisiko 98,13 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 10.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 97,91250000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren 24,02 USDT, nach Gebühren 23,03 USDT.
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 23:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 102,30500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 120,04957143 USDT aus 3 × ATR (2,95742857), Menge 10,73370899, Einsatz 1’098,11 USDT, geplantes Verlustrisiko 192,61 USDT, Einstiegsgebühr 0,99 USDT.
  - Ausstieg 10.12.2026 05:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 97,91250000 USDT, Gebühr 0,95 USDT, Ergebnis vor Gebühren 47,15 USDT, nach Gebühren 45,21 USDT.
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 453,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,04285714 USDT aus 3 × ATR (3,46071429), Menge 1,27344769, Einsatz 577,41 USDT, geplantes Verlustrisiko 14,25 USDT, Einstiegsgebühr 0,52 USDT.
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 453,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,04285714 USDT aus 3 × ATR (3,46071429), Menge 0,01921910, Einsatz 8,71 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 453,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,04285714 USDT aus 3 × ATR (3,46071429), Menge 0,02136582, Einsatz 9,69 USDT, geplantes Verlustrisiko 0,24 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 453,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 432,66071429 USDT aus 3 × ATR (3,46071429), Menge 2,07162032, Einsatz 939,32 USDT, geplantes Verlustrisiko 44,67 USDT, Einstiegsgebühr 0,85 USDT.
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 453,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 432,66071429 USDT aus 3 × ATR (3,46071429), Menge 1,30270415, Einsatz 590,68 USDT, geplantes Verlustrisiko 28,09 USDT, Einstiegsgebühr 0,53 USDT.
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 10.12.2026 05:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 453,42500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 432,66071429 USDT aus 3 × ATR (3,46071429), Menge 2,53281945, Einsatz 1’148,44 USDT, geplantes Verlustrisiko 54,61 USDT, Einstiegsgebühr 1,03 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 04:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 644,56500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 624,33857143 USDT aus 3 × ATR (6,74214286), Menge 1,89668577, Einsatz 1’222,54 USDT, geplantes Verlustrisiko 40,53 USDT, Einstiegsgebühr 1,10 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 04:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 644,56500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 624,33857143 USDT aus 3 × ATR (6,74214286), Menge 0,02262782, Einsatz 14,59 USDT, geplantes Verlustrisiko 0,48 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 04:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 644,56500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 624,33857143 USDT aus 3 × ATR (6,74214286), Menge 0,02757314, Einsatz 17,77 USDT, geplantes Verlustrisiko 0,59 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 04:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 644,56500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 604,11214286 USDT aus 3 × ATR (6,74214286), Menge 1,18775194, Einsatz 765,58 USDT, geplantes Verlustrisiko 49,38 USDT, Einstiegsgebühr 0,69 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 04:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 644,56500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 604,11214286 USDT aus 3 × ATR (6,74214286), Menge 1,25556519, Einsatz 809,29 USDT, geplantes Verlustrisiko 52,20 USDT, Einstiegsgebühr 0,73 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-10 (UTC).

- `0x3b378b…d70e` · Kontowert 125’394,45 USD · Monatsrendite 0,42 % · Schwankung 0,00 % · 31 Trades in 30 Tagen
- `0xffd43c…251a` · Kontowert 115’755,90 USD · Monatsrendite 52,46 % · Schwankung 1,48 % · 43 Trades in 30 Tagen
- `0x02fdcf…15b6` · Kontowert 259’202,26 USD · Monatsrendite 3,68 % · Schwankung 0,12 % · 100 Trades in 30 Tagen
- `0xbab3fd…b7fd` · Kontowert 250’593,09 USD · Monatsrendite 0,24 % · Schwankung 0,00 % · 525 Trades in 30 Tagen
- `0x76f114…beaa` · Kontowert 735’235,05 USD · Monatsrendite 5,04 % · Schwankung 0,23 % · 1277 Trades in 30 Tagen
- `0x12cfd1…dfed` · Kontowert 304’833,30 USD · Monatsrendite 52,40 % · Schwankung 2,37 % · 736 Trades in 30 Tagen
- `0xbdc24f…20e9` · Kontowert 202’459,45 USD · Monatsrendite 6,88 % · Schwankung 0,33 % · 50 Trades in 30 Tagen
- `0x1468bc…36ed` · Kontowert 107’527,96 USD · Monatsrendite 10,80 % · Schwankung 0,64 % · 38 Trades in 30 Tagen
- `0xc22e88…67ff` · Kontowert 136’044,01 USD · Monatsrendite 12,21 % · Schwankung 0,73 % · 1464 Trades in 30 Tagen
- `0x18f857…b1df` · Kontowert 502’124,80 USD · Monatsrendite 7,19 % · Schwankung 0,45 % · 80 Trades in 30 Tagen
