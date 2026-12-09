# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 23:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’824,33 USDT wert (8,24 %, Kursstand 09.12.2026 23:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’790,40 USDT | -2,10 % | -10,34 Pp. | 130 | 183,83 USDT | -0,61× |
| a | normal | 9’353,52 USDT | -6,46 % | -14,71 Pp. | 69 | 177,52 USDT | -2,96× |
| a | aggressiv | 9’223,07 USDT | -7,77 % | -16,01 Pp. | 47 | 206,38 USDT | -3,18× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -8,46 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,68 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,99 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’871,58 USDT | -1,28 % | -5,40 Pp. | 74 | 59,42 USDT | -2,59× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’819,97 USDT | -1,80 % | -5,92 Pp. | 60 | 79,06 USDT | -3,14× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’645,46 USDT | -3,55 % | -7,66 Pp. | 50 | 97,83 USDT | -2,81× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’972,93 USDT | -0,27 % | -4,39 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’945,87 USDT | -0,54 % | -4,66 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’891,74 USDT | -1,08 % | -5,20 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10050000 USDT (09.12.2026 23:51 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 120,23000000 USDT (09.12.2026 23:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,48000000 USDT (09.12.2026 23:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 102,30000000 USDT (09.12.2026 23:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 56,18700000 USDT (09.12.2026 23:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 795,20000000 USDT (09.12.2026 23:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,28300000 USDT (09.12.2026 23:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,03098229. Letzter Kurs 26’980,50000000 USDT (09.12.2026 23:51 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 458,87000000 USDT (09.12.2026 23:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 361,27500000 USDT (09.12.2026 23:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 136,89000000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 19,79219056. Letzter Kurs 18,29500000 USDT (09.12.2026 23:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 352,11500000 USDT (09.12.2026 23:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 10,98852448. Letzter Kurs 37,66050000 USDT (09.12.2026 23:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 329,42500000 USDT (09.12.2026 23:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,32375582. Letzter Kurs 46,93300000 USDT (09.12.2026 23:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,01852405. Letzter Kurs 60’416,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:16 UTC, Stop 216,42142857 USDT, Menge 0,00000000. Letzter Kurs 212,40000000 USDT (09.12.2026 23:51 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,12459286 USDT, Menge 2’011,68416607. Letzter Kurs 0,13370000 USDT (09.12.2026 23:51 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 156,29580461. Letzter Kurs 0,04953000 USDT (09.12.2026 23:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 111,17728571 USDT, Menge 5,39410741. Letzter Kurs 102,38000000 USDT (09.12.2026 23:51 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:46 UTC, Stop 40,19914286 USDT, Menge 7,71113903. Letzter Kurs 42,32600000 USDT (09.12.2026 23:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10050000 USDT (09.12.2026 23:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,48000000 USDT (09.12.2026 23:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 102,30000000 USDT (09.12.2026 23:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 56,18700000 USDT (09.12.2026 23:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 795,20000000 USDT (09.12.2026 23:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,28300000 USDT (09.12.2026 23:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,05982318. Letzter Kurs 26’980,50000000 USDT (09.12.2026 23:51 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 458,87000000 USDT (09.12.2026 23:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 361,27500000 USDT (09.12.2026 23:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 136,89000000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 37,82033621. Letzter Kurs 18,29500000 USDT (09.12.2026 23:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 20,99128040. Letzter Kurs 37,66050000 USDT (09.12.2026 23:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 329,42500000 USDT (09.12.2026 23:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,45030112. Letzter Kurs 46,93300000 USDT (09.12.2026 23:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00875508. Letzter Kurs 60’416,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 23:16 UTC, Stop 216,42142857 USDT, Menge 0,00000000. Letzter Kurs 212,40000000 USDT (09.12.2026 23:51 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 96,01800851. Letzter Kurs 0,04953000 USDT (09.12.2026 23:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 795,20000000 USDT (09.12.2026 23:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,02210225. Letzter Kurs 26’980,50000000 USDT (09.12.2026 23:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 136,89000000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 74,71933347. Letzter Kurs 18,29500000 USDT (09.12.2026 23:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 41,53164979. Letzter Kurs 37,66050000 USDT (09.12.2026 23:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 329,42500000 USDT (09.12.2026 23:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,57584006. Letzter Kurs 46,93300000 USDT (09.12.2026 23:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00621782. Letzter Kurs 60’416,50000000 USDT (09.12.2026 23:51 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 164,71500026. Letzter Kurs 0,04953000 USDT (09.12.2026 23:51 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,36875000 USDT (09.12.2026 23:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,15000000 USDT (09.12.2026 23:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,48000000 USDT (09.12.2026 23:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 102,30000000 USDT (09.12.2026 23:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 50,02700000 USDT (09.12.2026 23:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 56,18700000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 95,16100000 USDT (09.12.2026 23:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,15230000 USDT (09.12.2026 23:51 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 250,43000000 USDT (09.12.2026 23:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 795,20000000 USDT (09.12.2026 23:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,28300000 USDT (09.12.2026 23:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,01506814. Letzter Kurs 26’980,50000000 USDT (09.12.2026 23:51 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 458,87000000 USDT (09.12.2026 23:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 136,83500000 USDT (09.12.2026 23:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 361,27500000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 12,79285714 USDT, Menge 1,07737886. Letzter Kurs 18,29500000 USDT (09.12.2026 23:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 352,11500000 USDT (09.12.2026 23:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 329,42500000 USDT (09.12.2026 23:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 46,93300000 USDT (09.12.2026 23:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 60’416,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:16 UTC, Stop 220,52285714 USDT, Menge 1,81967596. Letzter Kurs 212,40000000 USDT (09.12.2026 23:51 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,11698571 USDT, Menge 3’192,67106243. Letzter Kurs 0,13370000 USDT (09.12.2026 23:51 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,15351429 USDT, Menge 2’258,38636940. Letzter Kurs 0,17300000 USDT (09.12.2026 23:51 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 190,61594420. Letzter Kurs 0,04953000 USDT (09.12.2026 23:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 2,75018784. Letzter Kurs 102,38000000 USDT (09.12.2026 23:51 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 5,37489547. Letzter Kurs 42,32600000 USDT (09.12.2026 23:51 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:51 UTC, Stop 1,09983571 USDT, Menge 1,06898470. Letzter Kurs 1,08985000 USDT (09.12.2026 23:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 102,30000000 USDT (09.12.2026 23:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 50,02700000 USDT (09.12.2026 23:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 56,18700000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 95,16100000 USDT (09.12.2026 23:51 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 250,43000000 USDT (09.12.2026 23:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 795,20000000 USDT (09.12.2026 23:51 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,28300000 USDT (09.12.2026 23:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,03052818. Letzter Kurs 26’980,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 329,42500000 USDT (09.12.2026 23:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 46,93300000 USDT (09.12.2026 23:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 60’416,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:16 UTC, Stop 220,52285714 USDT, Menge 3,16930202. Letzter Kurs 212,40000000 USDT (09.12.2026 23:51 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:21 UTC, Stop 0,11698571 USDT, Menge 1’718,69823918. Letzter Kurs 0,13370000 USDT (09.12.2026 23:51 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:26 UTC, Stop 45’421,74714286 USDT, Menge 0,00000993. Letzter Kurs 50’542,96000000 USDT (09.12.2026 23:51 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 338,27077180. Letzter Kurs 0,04953000 USDT (09.12.2026 23:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 5,46837562. Letzter Kurs 102,38000000 USDT (09.12.2026 23:51 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 8,51191075. Letzter Kurs 42,32600000 USDT (09.12.2026 23:51 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:51 UTC, Stop 1,09983571 USDT, Menge 2,79522558. Letzter Kurs 1,08985000 USDT (09.12.2026 23:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 56,18700000 USDT (09.12.2026 23:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 95,16100000 USDT (09.12.2026 23:51 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 795,20000000 USDT (09.12.2026 23:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,05887335. Letzter Kurs 26’980,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 46,93300000 USDT (09.12.2026 23:51 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 60’416,50000000 USDT (09.12.2026 23:51 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:16 UTC, Stop 220,52285714 USDT, Menge 5,26280938. Letzter Kurs 212,40000000 USDT (09.12.2026 23:51 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 472,87780363. Letzter Kurs 0,04953000 USDT (09.12.2026 23:51 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 10,73370899. Letzter Kurs 102,38000000 USDT (09.12.2026 23:51 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 16,95158847. Letzter Kurs 42,32600000 USDT (09.12.2026 23:51 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:51 UTC, Stop 1,09983571 USDT, Menge 10,87564109. Letzter Kurs 1,08985000 USDT (09.12.2026 23:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78400000 USDT (09.12.2026 23:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78400000 USDT (09.12.2026 23:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78400000 USDT (09.12.2026 23:51 UTC).

## Letzte 15 Trades

- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08985000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,09983571 USDT aus 3 × ATR (0,00166429), Menge 1,06898470, Einsatz 1,17 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08985000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,09983571 USDT aus 3 × ATR (0,00166429), Menge 2,79522558, Einsatz 3,05 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08985000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,09983571 USDT aus 3 × ATR (0,00166429), Menge 10,87564109, Einsatz 11,85 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 18:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08715000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,08102143 USDT aus 3 × ATR (0,00102143), Menge 54,82256547, Einsatz 59,60 USDT, geplantes Verlustrisiko 0,44 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 09.12.2026 23:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,09000000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,16 USDT, nach Gebühren 0,05 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 18:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08715000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,08102143 USDT aus 3 × ATR (0,00102143), Menge 13,11938391, Einsatz 14,26 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,09000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,04 USDT, nach Gebühren 0,01 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 18:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08715000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,08102143 USDT aus 3 × ATR (0,00102143), Menge 15,89513237, Einsatz 17,28 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 09.12.2026 23:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,09000000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,05 USDT, nach Gebühren 0,01 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 40,19914286 USDT aus 3 × ATR (0,71078571), Menge 7,71113903, Einsatz 326,42 USDT, geplantes Verlustrisiko 17,02 USDT, Einstiegsgebühr 0,29 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 38,06678571 USDT aus 3 × ATR (0,71078571), Menge 5,37489547, Einsatz 227,53 USDT, geplantes Verlustrisiko 23,31 USDT, Einstiegsgebühr 0,20 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 38,06678571 USDT aus 3 × ATR (0,71078571), Menge 8,51191075, Einsatz 360,32 USDT, geplantes Verlustrisiko 36,92 USDT, Einstiegsgebühr 0,32 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 38,06678571 USDT aus 3 × ATR (0,71078571), Menge 16,95158847, Einsatz 717,59 USDT, geplantes Verlustrisiko 73,52 USDT, Einstiegsgebühr 0,65 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,17550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 44,30785714 USDT aus 3 × ATR (0,71078571), Menge 21,82784342, Einsatz 920,60 USDT, geplantes Verlustrisiko 48,24 USDT, Einstiegsgebühr 0,83 USDT.
  - Ausstieg 09.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 42,24500000 USDT, Gebühr 0,83 USDT, Ergebnis vor Gebühren -1,52 USDT, nach Gebühren -3,18 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**
  - Einstieg 09.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,17550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 44,30785714 USDT aus 3 × ATR (0,71078571), Menge 0,54685238, Einsatz 23,06 USDT, geplantes Verlustrisiko 1,21 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 09.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 42,24500000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,04 USDT, nach Gebühren -0,08 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**
  - Einstieg 09.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,17550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 44,30785714 USDT aus 3 × ATR (0,71078571), Menge 0,87815860, Einsatz 37,04 USDT, geplantes Verlustrisiko 1,94 USDT, Einstiegsgebühr 0,03 USDT.
  - Ausstieg 09.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 42,24500000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren -0,06 USDT, nach Gebühren -0,13 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,17550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 46,44021429 USDT aus 3 × ATR (0,71078571), Menge 11,36496913, Einsatz 479,32 USDT, geplantes Verlustrisiko 49,37 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 09.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 42,24500000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren -0,79 USDT, nach Gebühren -1,65 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**
  - Einstieg 09.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,17550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 46,44021429 USDT aus 3 × ATR (0,71078571), Menge 22,58387693, Einsatz 952,49 USDT, geplantes Verlustrisiko 98,11 USDT, Einstiegsgebühr 0,86 USDT.
  - Ausstieg 09.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 42,24500000 USDT, Gebühr 0,86 USDT, Ergebnis vor Gebühren -1,57 USDT, nach Gebühren -3,29 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-09 (UTC).

- `0x31aba2…0a80` · Kontowert 2’031’675,61 USD · Monatsrendite 1,66 % · Schwankung 0,00 % · 33 Trades in 30 Tagen
- `0x6b8792…9898` · Kontowert 225’693,46 USD · Monatsrendite 0,61 % · Schwankung 0,00 % · 1711 Trades in 30 Tagen
- `0x8717fc…6a97` · Kontowert 623’542,14 USD · Monatsrendite 0,60 % · Schwankung 0,00 % · 438 Trades in 30 Tagen
- `0xbdc24f…20e9` · Kontowert 190’215,46 USD · Monatsrendite 0,41 % · Schwankung 0,00 % · 50 Trades in 30 Tagen
- `0xcbcfb5…53fc` · Kontowert 101’682,46 USD · Monatsrendite 17,72 % · Schwankung 1,32 % · 330 Trades in 30 Tagen
- `0x2d7db2…6730` · Kontowert 127’069,75 USD · Monatsrendite 25,66 % · Schwankung 6,40 % · 1821 Trades in 30 Tagen
- `0x18f857…b1df` · Kontowert 473’632,17 USD · Monatsrendite 1,11 % · Schwankung 0,28 % · 73 Trades in 30 Tagen
- `0xc6d0ee…4dd7` · Kontowert 275’791,26 USD · Monatsrendite 5,26 % · Schwankung 1,37 % · 69 Trades in 30 Tagen
- `0x6f264c…fa15` · Kontowert 113’040,79 USD · Monatsrendite 13,07 % · Schwankung 3,41 % · 77 Trades in 30 Tagen
- `0xce7b21…9499` · Kontowert 471’469,78 USD · Monatsrendite 10,84 % · Schwankung 2,92 % · 30 Trades in 30 Tagen
