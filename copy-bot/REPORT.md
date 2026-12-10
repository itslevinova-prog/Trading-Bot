# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 07:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’394,20 USDT wert (3,94 %, Kursstand 10.12.2026 07:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’732,16 USDT | -2,68 % | -6,62 Pp. | 151 | 200,12 USDT | -0,43× |
| a | normal | 9’296,07 USDT | -7,04 % | -10,98 Pp. | 87 | 198,20 USDT | -2,54× |
| a | aggressiv | 9’163,11 USDT | -8,37 % | -12,31 Pp. | 63 | 229,04 USDT | -2,63× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -4,16 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -4,38 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -4,69 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’859,04 USDT | -1,41 % | -1,39 Pp. | 94 | 69,48 USDT | -1,69× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’835,81 USDT | -1,64 % | -1,62 Pp. | 79 | 94,72 USDT | -1,79× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’726,24 USDT | -2,74 % | -2,72 Pp. | 67 | 122,33 USDT | -1,35× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’984,64 USDT | -0,15 % | -0,14 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’969,27 USDT | -0,31 % | -0,29 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’938,54 USDT | -0,61 % | -0,60 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10000000 USDT (10.12.2026 07:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 60,71000000 USDT (10.12.2026 07:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 98,24700000 USDT (10.12.2026 07:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,26850000 USDT (10.12.2026 07:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,26200000 USDT (10.12.2026 07:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 450,57000000 USDT (10.12.2026 07:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 350,15000000 USDT (10.12.2026 07:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 133,55500000 USDT (10.12.2026 07:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 346,98000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 324,29500000 USDT (10.12.2026 07:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 1,89668577. Letzter Kurs 645,66000000 USDT (10.12.2026 07:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 1,27344769. Letzter Kurs 454,69000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:21 UTC, Stop 401,31928571 USDT, Menge 1,75082107. Letzter Kurs 429,61000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:41 UTC, Stop 248,58142857 USDT, Menge 1,71604028. Letzter Kurs 255,29000000 USDT (10.12.2026 07:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 2,47521961. Letzter Kurs 307,04500000 USDT (10.12.2026 07:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 07:11 UTC, Stop 94,95142857 USDT, Menge 6,46433237. Letzter Kurs 98,58800000 USDT (10.12.2026 07:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10000000 USDT (10.12.2026 07:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 60,71000000 USDT (10.12.2026 07:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 98,24700000 USDT (10.12.2026 07:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,26850000 USDT (10.12.2026 07:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,26200000 USDT (10.12.2026 07:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 450,57000000 USDT (10.12.2026 07:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 350,15000000 USDT (10.12.2026 07:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 133,55500000 USDT (10.12.2026 07:46 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 324,29500000 USDT (10.12.2026 07:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 0,02262782. Letzter Kurs 645,66000000 USDT (10.12.2026 07:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,01921910. Letzter Kurs 454,69000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:21 UTC, Stop 401,31928571 USDT, Menge 3,22190268. Letzter Kurs 429,61000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:41 UTC, Stop 248,58142857 USDT, Menge 0,03065998. Letzter Kurs 255,29000000 USDT (10.12.2026 07:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,01586914. Letzter Kurs 307,04500000 USDT (10.12.2026 07:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 07:11 UTC, Stop 94,95142857 USDT, Menge 0,19555821. Letzter Kurs 98,58800000 USDT (10.12.2026 07:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 133,55500000 USDT (10.12.2026 07:46 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 324,29500000 USDT (10.12.2026 07:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 04:56 UTC, Stop 624,33857143 USDT, Menge 0,02757314. Letzter Kurs 645,66000000 USDT (10.12.2026 07:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,02136582. Letzter Kurs 454,69000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:21 UTC, Stop 401,31928571 USDT, Menge 6,31084193. Letzter Kurs 429,61000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:41 UTC, Stop 248,58142857 USDT, Menge 0,03105032. Letzter Kurs 255,29000000 USDT (10.12.2026 07:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,30116855. Letzter Kurs 307,04500000 USDT (10.12.2026 07:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 07:11 UTC, Stop 94,95142857 USDT, Menge 0,38900509. Letzter Kurs 98,58800000 USDT (10.12.2026 07:46 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,28675000 USDT (10.12.2026 07:46 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 244,77500000 USDT (10.12.2026 07:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 60,71000000 USDT (10.12.2026 07:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 98,24700000 USDT (10.12.2026 07:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,79900000 USDT (10.12.2026 07:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,26850000 USDT (10.12.2026 07:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 91,06600000 USDT (10.12.2026 07:46 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,95250000 USDT (10.12.2026 07:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,26200000 USDT (10.12.2026 07:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 450,57000000 USDT (10.12.2026 07:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 133,53500000 USDT (10.12.2026 07:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 350,15000000 USDT (10.12.2026 07:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 346,98000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 324,29500000 USDT (10.12.2026 07:46 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 45,31100000 USDT (10.12.2026 07:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’874,50000000 USDT (10.12.2026 07:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 1,18775194. Letzter Kurs 645,66000000 USDT (10.12.2026 07:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,07162032. Letzter Kurs 454,69000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:21 UTC, Stop 374,32357143 USDT, Menge 0,90212207. Letzter Kurs 429,61000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:41 UTC, Stop 242,87285714 USDT, Menge 0,74541789. Letzter Kurs 255,29000000 USDT (10.12.2026 07:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 1,27406152. Letzter Kurs 307,04500000 USDT (10.12.2026 07:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 07:11 UTC, Stop 91,00685714 USDT, Menge 3,27483328. Letzter Kurs 98,58800000 USDT (10.12.2026 07:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 98,24700000 USDT (10.12.2026 07:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,79900000 USDT (10.12.2026 07:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,26850000 USDT (10.12.2026 07:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 91,06600000 USDT (10.12.2026 07:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,26200000 USDT (10.12.2026 07:46 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 324,29500000 USDT (10.12.2026 07:46 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 45,31100000 USDT (10.12.2026 07:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’874,50000000 USDT (10.12.2026 07:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 1,25556519. Letzter Kurs 645,66000000 USDT (10.12.2026 07:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 1,30270415. Letzter Kurs 454,69000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:21 UTC, Stop 374,32357143 USDT, Menge 1,79486417. Letzter Kurs 429,61000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:41 UTC, Stop 242,87285714 USDT, Menge 1,57294370. Letzter Kurs 255,29000000 USDT (10.12.2026 07:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 2,18239661. Letzter Kurs 307,04500000 USDT (10.12.2026 07:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,26850000 USDT (10.12.2026 07:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 91,06600000 USDT (10.12.2026 07:46 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 45,31100000 USDT (10.12.2026 07:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’874,50000000 USDT (10.12.2026 07:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 04:56 UTC, Stop 604,11214286 USDT, Menge 0,02658965. Letzter Kurs 645,66000000 USDT (10.12.2026 07:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,53281945. Letzter Kurs 454,69000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:21 UTC, Stop 374,32357143 USDT, Menge 3,54617078. Letzter Kurs 429,61000000 USDT (10.12.2026 07:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:41 UTC, Stop 242,87285714 USDT, Menge 3,37996836. Letzter Kurs 255,29000000 USDT (10.12.2026 07:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 4,28473310. Letzter Kurs 307,04500000 USDT (10.12.2026 07:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77200000 USDT (10.12.2026 07:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77200000 USDT (10.12.2026 07:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77200000 USDT (10.12.2026 07:46 UTC).

## Letzte 15 Trades

- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 06:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 344,61000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 328,08000000 USDT aus 3 × ATR (5,51000000), Menge 3,10503466, Einsatz 1’070,03 USDT, geplantes Verlustrisiko 53,21 USDT, Einstiegsgebühr 0,96 USDT.
  - Ausstieg 10.12.2026 07:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 346,98000000 USDT, Gebühr 0,97 USDT, Ergebnis vor Gebühren 7,36 USDT, nach Gebühren 5,43 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 06:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 344,61000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 328,08000000 USDT aus 3 × ATR (5,51000000), Menge 0,01004964, Einsatz 3,46 USDT, geplantes Verlustrisiko 0,17 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 07:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 346,98000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,02 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 06:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 344,61000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 311,55000000 USDT aus 3 × ATR (5,51000000), Menge 2,28698856, Einsatz 788,12 USDT, geplantes Verlustrisiko 76,96 USDT, Einstiegsgebühr 0,71 USDT.
  - Ausstieg 10.12.2026 07:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 346,98000000 USDT, Gebühr 0,71 USDT, Ergebnis vor Gebühren 5,42 USDT, nach Gebühren 4,00 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 10.12.2026 06:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 344,61000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 311,55000000 USDT aus 3 × ATR (5,51000000), Menge 2,38536604, Einsatz 822,02 USDT, geplantes Verlustrisiko 80,27 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 10.12.2026 07:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 346,98000000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren 5,65 USDT, nach Gebühren 4,17 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 94,95142857 USDT aus 3 × ATR (1,31485714), Menge 6,46433237, Einsatz 639,30 USDT, geplantes Verlustrisiko 26,63 USDT, Einstiegsgebühr 0,58 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 94,95142857 USDT aus 3 × ATR (1,31485714), Menge 0,19555821, Einsatz 19,34 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 94,95142857 USDT aus 3 × ATR (1,31485714), Menge 0,38900509, Einsatz 38,47 USDT, geplantes Verlustrisiko 1,60 USDT, Einstiegsgebühr 0,03 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 91,00685714 USDT aus 3 × ATR (1,31485714), Menge 3,27483328, Einsatz 323,87 USDT, geplantes Verlustrisiko 26,40 USDT, Einstiegsgebühr 0,29 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 06:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,42400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 102,41978571 USDT aus 3 × ATR (1,33192857), Menge 6,70903776, Einsatz 660,33 USDT, geplantes Verlustrisiko 28,02 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 10.12.2026 07:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 98,89000000 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren -3,13 USDT, nach Gebühren -4,32 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 06:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,42400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 102,41978571 USDT aus 3 × ATR (1,33192857), Menge 0,04891873, Einsatz 4,81 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 07:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 98,89000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,03 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 06:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,42400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 102,41978571 USDT aus 3 × ATR (1,33192857), Menge 0,12889050, Einsatz 12,69 USDT, geplantes Verlustrisiko 0,54 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 07:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 98,89000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,06 USDT, nach Gebühren -0,08 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 06:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,42400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 106,41557143 USDT aus 3 × ATR (1,33192857), Menge 3,47845749, Einsatz 342,36 USDT, geplantes Verlustrisiko 28,44 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 10.12.2026 07:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 98,89000000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren -1,62 USDT, nach Gebühren -2,24 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 06:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,42400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 106,41557143 USDT aus 3 × ATR (1,33192857), Menge 0,00494262, Einsatz 0,49 USDT, geplantes Verlustrisiko 0,04 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 07:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 98,89000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 06:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 304,75000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 285,65285714 USDT aus 3 × ATR (6,36571429), Menge 2,47521961, Einsatz 754,32 USDT, geplantes Verlustrisiko 48,58 USDT, Einstiegsgebühr 0,68 USDT.
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 06:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 304,75000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 285,65285714 USDT aus 3 × ATR (6,36571429), Menge 4,01586914, Einsatz 1’223,84 USDT, geplantes Verlustrisiko 78,83 USDT, Einstiegsgebühr 1,10 USDT.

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
