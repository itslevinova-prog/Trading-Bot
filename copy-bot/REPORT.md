# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 04:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’484,07 USDT wert (4,84 %, Kursstand 10.12.2026 04:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’720,30 USDT | -2,80 % | -7,64 Pp. | 145 | 192,16 USDT | -0,74× |
| a | normal | 9’260,68 USDT | -7,39 % | -12,23 Pp. | 81 | 190,56 USDT | -2,80× |
| a | aggressiv | 9’124,26 USDT | -8,76 % | -13,60 Pp. | 57 | 221,70 USDT | -2,84× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -5,06 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -5,27 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -5,59 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’875,22 USDT | -1,25 % | -2,09 Pp. | 88 | 64,75 USDT | -2,24× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’818,58 USDT | -1,81 % | -2,66 Pp. | 73 | 87,55 USDT | -2,72× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’689,60 USDT | -3,10 % | -3,95 Pp. | 60 | 111,44 USDT | -2,67× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’984,64 USDT | -0,15 % | -1,00 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’969,27 USDT | -0,31 % | -1,15 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’938,54 USDT | -0,61 % | -1,46 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10030000 USDT (10.12.2026 04:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,09000000 USDT (10.12.2026 04:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 98,44250000 USDT (10.12.2026 04:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,52700000 USDT (10.12.2026 04:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 797,59000000 USDT (10.12.2026 04:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,27850000 USDT (10.12.2026 04:51 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 451,37000000 USDT (10.12.2026 04:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 349,84000000 USDT (10.12.2026 04:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 133,31500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 323,12500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 111,17728571 USDT, Menge 5,39410741. Letzter Kurs 98,48850000 USDT (10.12.2026 04:51 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 2,11362945. Letzter Kurs 308,64500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 2,22738973. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 04:46 UTC, Stop 460,86000000 USDT, Menge 1,63570692. Letzter Kurs 431,16000000 USDT (10.12.2026 04:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10030000 USDT (10.12.2026 04:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,09000000 USDT (10.12.2026 04:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 98,44250000 USDT (10.12.2026 04:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,52700000 USDT (10.12.2026 04:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 797,59000000 USDT (10.12.2026 04:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,27850000 USDT (10.12.2026 04:51 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 451,37000000 USDT (10.12.2026 04:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 349,84000000 USDT (10.12.2026 04:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 133,31500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 323,12500000 USDT (10.12.2026 04:51 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 4,02030451. Letzter Kurs 308,64500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 3,09820450. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 04:46 UTC, Stop 460,86000000 USDT, Menge 3,04581511. Letzter Kurs 431,16000000 USDT (10.12.2026 04:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 797,59000000 USDT (10.12.2026 04:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 133,31500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 323,12500000 USDT (10.12.2026 04:51 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 03:31 UTC, Stop 328,66642857 USDT, Menge 4,32022109. Letzter Kurs 308,64500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 03:46 UTC, Stop 366,50500000 USDT, Menge 0,01059722. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 04:46 UTC, Stop 460,86000000 USDT, Menge 6,01645125. Letzter Kurs 431,16000000 USDT (10.12.2026 04:51 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,35580000 USDT (10.12.2026 04:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 245,54000000 USDT (10.12.2026 04:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,09000000 USDT (10.12.2026 04:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 98,44250000 USDT (10.12.2026 04:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 48,05600000 USDT (10.12.2026 04:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,52700000 USDT (10.12.2026 04:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 91,50100000 USDT (10.12.2026 04:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,99940000 USDT (10.12.2026 04:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 797,59000000 USDT (10.12.2026 04:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,27850000 USDT (10.12.2026 04:51 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 451,37000000 USDT (10.12.2026 04:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 133,24500000 USDT (10.12.2026 04:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 349,84000000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 323,12500000 USDT (10.12.2026 04:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 45,91950000 USDT (10.12.2026 04:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’948,50000000 USDT (10.12.2026 04:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 2,75018784. Letzter Kurs 98,48850000 USDT (10.12.2026 04:51 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 1,08557864. Letzter Kurs 308,64500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 1,14650528. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 04:46 UTC, Stop 489,76500000 USDT, Menge 0,84170756. Letzter Kurs 431,16000000 USDT (10.12.2026 04:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 98,44250000 USDT (10.12.2026 04:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 48,05600000 USDT (10.12.2026 04:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,52700000 USDT (10.12.2026 04:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 91,50100000 USDT (10.12.2026 04:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 797,59000000 USDT (10.12.2026 04:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,27850000 USDT (10.12.2026 04:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 323,12500000 USDT (10.12.2026 04:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 45,91950000 USDT (10.12.2026 04:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’948,50000000 USDT (10.12.2026 04:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 5,46837562. Letzter Kurs 98,48850000 USDT (10.12.2026 04:51 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 2,15968086. Letzter Kurs 308,64500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 2,28079077. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 04:46 UTC, Stop 489,76500000 USDT, Menge 1,67400239. Letzter Kurs 431,16000000 USDT (10.12.2026 04:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,52700000 USDT (10.12.2026 04:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 91,50100000 USDT (10.12.2026 04:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 797,59000000 USDT (10.12.2026 04:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 45,91950000 USDT (10.12.2026 04:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’948,50000000 USDT (10.12.2026 04:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 10,73370899. Letzter Kurs 98,48850000 USDT (10.12.2026 04:51 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 03:31 UTC, Stop 351,08285714 USDT, Menge 4,26720753. Letzter Kurs 308,64500000 USDT (10.12.2026 04:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 03:46 UTC, Stop 387,68500000 USDT, Menge 2,39359981. Letzter Kurs 346,04500000 USDT (10.12.2026 04:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 04:46 UTC, Stop 489,76500000 USDT, Menge 3,23491721. Letzter Kurs 431,16000000 USDT (10.12.2026 04:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77200000 USDT (10.12.2026 04:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77200000 USDT (10.12.2026 04:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77200000 USDT (10.12.2026 04:51 UTC).

## Letzte 15 Trades

- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 431,95500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 460,86000000 USDT aus 3 × ATR (9,63500000), Menge 1,63570692, Einsatz 706,55 USDT, geplantes Verlustrisiko 48,59 USDT, Einstiegsgebühr 0,64 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 431,95500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 460,86000000 USDT aus 3 × ATR (9,63500000), Menge 3,04581511, Einsatz 1’315,66 USDT, geplantes Verlustrisiko 90,49 USDT, Einstiegsgebühr 1,18 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 431,95500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 460,86000000 USDT aus 3 × ATR (9,63500000), Menge 6,01645125, Einsatz 2’598,84 USDT, geplantes Verlustrisiko 178,74 USDT, Einstiegsgebühr 2,34 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 431,95500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,76500000 USDT aus 3 × ATR (9,63500000), Menge 0,84170756, Einsatz 363,58 USDT, geplantes Verlustrisiko 49,36 USDT, Einstiegsgebühr 0,33 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 431,95500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,76500000 USDT aus 3 × ATR (9,63500000), Menge 1,67400239, Einsatz 723,09 USDT, geplantes Verlustrisiko 98,16 USDT, Einstiegsgebühr 0,65 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 431,95500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,76500000 USDT aus 3 × ATR (9,63500000), Menge 3,23491721, Einsatz 1’397,34 USDT, geplantes Verlustrisiko 189,69 USDT, Einstiegsgebühr 1,26 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 03:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 427,17000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 397,81285714 USDT aus 3 × ATR (9,78571429), Menge 1,61433583, Einsatz 689,60 USDT, geplantes Verlustrisiko 48,59 USDT, Einstiegsgebühr 0,62 USDT.
  - Ausstieg 10.12.2026 04:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 432,27000000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren 8,23 USDT, nach Gebühren 6,98 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 03:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 427,17000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 397,81285714 USDT aus 3 × ATR (9,78571429), Menge 3,07080135, Einsatz 1’311,75 USDT, geplantes Verlustrisiko 92,43 USDT, Einstiegsgebühr 1,18 USDT.
  - Ausstieg 10.12.2026 04:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 432,27000000 USDT, Gebühr 1,19 USDT, Ergebnis vor Gebühren 15,66 USDT, nach Gebühren 13,29 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 03:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 427,17000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 397,81285714 USDT aus 3 × ATR (9,78571429), Menge 6,03977514, Einsatz 2’580,01 USDT, geplantes Verlustrisiko 181,79 USDT, Einstiegsgebühr 2,32 USDT.
  - Ausstieg 10.12.2026 04:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 432,27000000 USDT, Gebühr 2,35 USDT, Ergebnis vor Gebühren 30,80 USDT, nach Gebühren 26,13 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 03:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 427,17000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 368,45571429 USDT aus 3 × ATR (9,78571429), Menge 0,82976822, Einsatz 354,45 USDT, geplantes Verlustrisiko 49,31 USDT, Einstiegsgebühr 0,32 USDT.
  - Ausstieg 10.12.2026 04:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 432,27000000 USDT, Gebühr 0,32 USDT, Ergebnis vor Gebühren 4,23 USDT, nach Gebühren 3,59 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 03:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 427,17000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 368,45571429 USDT aus 3 × ATR (9,78571429), Menge 1,65081777, Einsatz 705,18 USDT, geplantes Verlustrisiko 98,11 USDT, Einstiegsgebühr 0,63 USDT.
  - Ausstieg 10.12.2026 04:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 432,27000000 USDT, Gebühr 0,64 USDT, Ergebnis vor Gebühren 8,42 USDT, nach Gebühren 7,14 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 10.12.2026 03:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 427,17000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 368,45571429 USDT aus 3 × ATR (9,78571429), Menge 3,26198094, Einsatz 1’393,42 USDT, geplantes Verlustrisiko 193,86 USDT, Einstiegsgebühr 1,25 USDT.
  - Ausstieg 10.12.2026 04:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 432,27000000 USDT, Gebühr 1,27 USDT, Ergebnis vor Gebühren 16,64 USDT, nach Gebühren 14,11 USDT.
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 114,99500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 109,62285714 USDT aus 3 × ATR (1,79071429), Menge 0,00342866, Einsatz 0,39 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 04:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 119,79500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,02 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 03:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 345,32500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 366,50500000 USDT aus 3 × ATR (7,06000000), Menge 2,22738973, Einsatz 769,17 USDT, geplantes Verlustrisiko 48,60 USDT, Einstiegsgebühr 0,69 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 03:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 345,32500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 366,50500000 USDT aus 3 × ATR (7,06000000), Menge 3,09820450, Einsatz 1’069,89 USDT, geplantes Verlustrisiko 67,60 USDT, Einstiegsgebühr 0,96 USDT.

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
