# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 06:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’440,10 USDT wert (4,40 %, Kursstand 10.12.2026 06:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’716,24 USDT | -2,84 % | -7,24 Pp. | 148 | 196,40 USDT | -0,44× |
| a | normal | 9’268,57 USDT | -7,31 % | -11,72 Pp. | 83 | 193,07 USDT | -2,69× |
| a | aggressiv | 9’129,40 USDT | -8,71 % | -13,11 Pp. | 59 | 226,60 USDT | -2,66× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -4,62 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -4,83 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -5,15 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’867,71 USDT | -1,32 % | -1,75 Pp. | 91 | 67,56 USDT | -1,75× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’818,76 USDT | -1,81 % | -2,24 Pp. | 76 | 91,40 USDT | -1,98× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’701,94 USDT | -2,98 % | -3,40 Pp. | 63 | 117,75 USDT | -1,50× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’992,44 USDT | -0,08 % | -0,50 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’984,87 USDT | -0,15 % | -0,57 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’969,75 USDT | -0,30 % | -0,73 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10070000 USDT (10.12.2026 06:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 60,97000000 USDT (10.12.2026 06:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,28000000 USDT (10.12.2026 06:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,04850000 USDT (10.12.2026 06:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,23500000 USDT (10.12.2026 06:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 449,50000000 USDT (10.12.2026 06:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 346,60000000 USDT (10.12.2026 06:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 132,91500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 321,39000000 USDT (10.12.2026 06:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 2,11362945. Letzter Kurs 305,88500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 2,22738973. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 1,89668577. Letzter Kurs 644,27500000 USDT (10.12.2026 06:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 1,27344769. Letzter Kurs 453,52500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:21 UTC, Stop 401,31928571 USDT, Menge 1,75082107. Letzter Kurs 426,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:41 UTC, Stop 248,58142857 USDT, Menge 1,71604028. Letzter Kurs 254,50500000 USDT (10.12.2026 06:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10070000 USDT (10.12.2026 06:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 60,97000000 USDT (10.12.2026 06:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,28000000 USDT (10.12.2026 06:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,04850000 USDT (10.12.2026 06:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,23500000 USDT (10.12.2026 06:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 449,50000000 USDT (10.12.2026 06:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 346,60000000 USDT (10.12.2026 06:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 132,91500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 321,39000000 USDT (10.12.2026 06:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 4,02030451. Letzter Kurs 305,88500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 3,09820450. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 0,02262782. Letzter Kurs 644,27500000 USDT (10.12.2026 06:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,01921910. Letzter Kurs 453,52500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:21 UTC, Stop 401,31928571 USDT, Menge 3,22190268. Letzter Kurs 426,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:41 UTC, Stop 248,58142857 USDT, Menge 0,03065998. Letzter Kurs 254,50500000 USDT (10.12.2026 06:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 132,91500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 321,39000000 USDT (10.12.2026 06:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 4,32022109. Letzter Kurs 305,88500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 0,01059722. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 0,02757314. Letzter Kurs 644,27500000 USDT (10.12.2026 06:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,02136582. Letzter Kurs 453,52500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:21 UTC, Stop 401,31928571 USDT, Menge 6,31084193. Letzter Kurs 426,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:41 UTC, Stop 248,58142857 USDT, Menge 0,03105032. Letzter Kurs 254,50500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,34610000 USDT (10.12.2026 06:06 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 244,00500000 USDT (10.12.2026 06:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 60,97000000 USDT (10.12.2026 06:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,28000000 USDT (10.12.2026 06:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,84400000 USDT (10.12.2026 06:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,04850000 USDT (10.12.2026 06:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 90,67400000 USDT (10.12.2026 06:06 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,94180000 USDT (10.12.2026 06:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,23500000 USDT (10.12.2026 06:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 449,50000000 USDT (10.12.2026 06:06 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 132,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 346,60000000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 321,39000000 USDT (10.12.2026 06:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 45,47400000 USDT (10.12.2026 06:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’829,00000000 USDT (10.12.2026 06:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 1,08557864. Letzter Kurs 305,88500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 1,14650528. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 1,18775194. Letzter Kurs 644,27500000 USDT (10.12.2026 06:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,07162032. Letzter Kurs 453,52500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:21 UTC, Stop 374,32357143 USDT, Menge 0,90212207. Letzter Kurs 426,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:41 UTC, Stop 242,87285714 USDT, Menge 0,74541789. Letzter Kurs 254,50500000 USDT (10.12.2026 06:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,28000000 USDT (10.12.2026 06:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,84400000 USDT (10.12.2026 06:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,04850000 USDT (10.12.2026 06:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 90,67400000 USDT (10.12.2026 06:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,23500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 321,39000000 USDT (10.12.2026 06:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 45,47400000 USDT (10.12.2026 06:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’829,00000000 USDT (10.12.2026 06:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 2,15968086. Letzter Kurs 305,88500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 2,28079077. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 1,25556519. Letzter Kurs 644,27500000 USDT (10.12.2026 06:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 1,30270415. Letzter Kurs 453,52500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:21 UTC, Stop 374,32357143 USDT, Menge 1,79486417. Letzter Kurs 426,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:41 UTC, Stop 242,87285714 USDT, Menge 1,57294370. Letzter Kurs 254,50500000 USDT (10.12.2026 06:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,04850000 USDT (10.12.2026 06:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 90,67400000 USDT (10.12.2026 06:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 45,47400000 USDT (10.12.2026 06:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’829,00000000 USDT (10.12.2026 06:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 4,26720753. Letzter Kurs 305,88500000 USDT (10.12.2026 06:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 2,39359981. Letzter Kurs 344,25000000 USDT (10.12.2026 06:06 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 0,02658965. Letzter Kurs 644,27500000 USDT (10.12.2026 06:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,53281945. Letzter Kurs 453,52500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:21 UTC, Stop 374,32357143 USDT, Menge 3,54617078. Letzter Kurs 426,86500000 USDT (10.12.2026 06:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:41 UTC, Stop 242,87285714 USDT, Menge 3,37996836. Letzter Kurs 254,50500000 USDT (10.12.2026 06:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,76400000 USDT (10.12.2026 06:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,76400000 USDT (10.12.2026 06:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,76400000 USDT (10.12.2026 06:06 UTC).

## Letzte 15 Trades

- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 248,58142857 USDT aus 3 × ATR (1,90285714), Menge 1,71604028, Einsatz 436,37 USDT, geplantes Verlustrisiko 10,57 USDT, Einstiegsgebühr 0,39 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 248,58142857 USDT aus 3 × ATR (1,90285714), Menge 0,03065998, Einsatz 7,80 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 248,58142857 USDT aus 3 × ATR (1,90285714), Menge 0,03105032, Einsatz 7,90 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 242,87285714 USDT aus 3 × ATR (1,90285714), Menge 0,74541789, Einsatz 189,55 USDT, geplantes Verlustrisiko 8,84 USDT, Einstiegsgebühr 0,17 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 242,87285714 USDT aus 3 × ATR (1,90285714), Menge 1,57294370, Einsatz 399,98 USDT, geplantes Verlustrisiko 18,66 USDT, Einstiegsgebühr 0,36 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 242,87285714 USDT aus 3 × ATR (1,90285714), Menge 3,37996836, Einsatz 859,49 USDT, geplantes Verlustrisiko 40,10 USDT, Einstiegsgebühr 0,77 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 20:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 744,94000000, Hyperliquid-Kurs 744,28000000 USDT. Stop 693,56500000 USDT aus 3 × ATR (17,12500000), Menge 0,56605913, Einsatz 421,68 USDT, geplantes Verlustrisiko 29,90 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 10.12.2026 05:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 789,94000000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren 25,47 USDT, nach Gebühren 24,60 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 09.12.2026 20:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 744,94000000, Hyperliquid-Kurs 744,28000000 USDT. Stop 693,56500000 USDT aus 3 × ATR (17,12500000), Menge 0,08698696, Einsatz 64,80 USDT, geplantes Verlustrisiko 4,59 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 10.12.2026 05:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 789,94000000 USDT, Gebühr 0,07 USDT, Ergebnis vor Gebühren 3,91 USDT, nach Gebühren 3,78 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 09.12.2026 20:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 744,94000000, Hyperliquid-Kurs 744,28000000 USDT. Stop 693,56500000 USDT aus 3 × ATR (17,12500000), Menge 0,14729028, Einsatz 109,72 USDT, geplantes Verlustrisiko 7,78 USDT, Einstiegsgebühr 0,11 USDT.
  - Ausstieg 10.12.2026 05:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 789,94000000 USDT, Gebühr 0,12 USDT, Ergebnis vor Gebühren 6,63 USDT, nach Gebühren 6,40 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 20:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 744,94000000, Hyperliquid-Kurs 744,28000000 USDT. Stop 642,19000000 USDT aus 3 × ATR (17,12500000), Menge 0,24286239, Einsatz 180,92 USDT, geplantes Verlustrisiko 25,29 USDT, Einstiegsgebühr 0,18 USDT.
  - Ausstieg 10.12.2026 05:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 789,94000000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren 10,93 USDT, nach Gebühren 10,56 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 09.12.2026 20:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 744,94000000, Hyperliquid-Kurs 744,28000000 USDT. Stop 642,19000000 USDT aus 3 × ATR (17,12500000), Menge 0,51633840, Einsatz 384,64 USDT, geplantes Verlustrisiko 53,77 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 10.12.2026 05:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 789,94000000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren 23,24 USDT, nach Gebühren 22,44 USDT.
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 09.12.2026 20:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 744,94000000, Hyperliquid-Kurs 744,28000000 USDT. Stop 642,19000000 USDT aus 3 × ATR (17,12500000), Menge 1,17494766, Einsatz 875,27 USDT, geplantes Verlustrisiko 122,36 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 10.12.2026 05:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 789,94000000 USDT, Gebühr 0,93 USDT, Ergebnis vor Gebühren 52,87 USDT, nach Gebühren 51,07 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 05:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 428,31500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 401,31928571 USDT aus 3 × ATR (8,99857143), Menge 1,75082107, Einsatz 749,90 USDT, geplantes Verlustrisiko 48,57 USDT, Einstiegsgebühr 0,67 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 05:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 428,31500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 401,31928571 USDT aus 3 × ATR (8,99857143), Menge 3,22190268, Einsatz 1’379,99 USDT, geplantes Verlustrisiko 89,38 USDT, Einstiegsgebühr 1,24 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 05:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 428,31500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 401,31928571 USDT aus 3 × ATR (8,99857143), Menge 6,31084193, Einsatz 2’703,03 USDT, geplantes Verlustrisiko 175,08 USDT, Einstiegsgebühr 2,43 USDT.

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
