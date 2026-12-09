# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 23:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’769,86 USDT wert (7,70 %, Kursstand 09.12.2026 23:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’784,07 USDT | -2,16 % | -9,86 Pp. | 125 | 177,94 USDT | -0,59× |
| a | normal | 9’340,70 USDT | -6,59 % | -14,29 Pp. | 65 | 176,52 USDT | -2,99× |
| a | aggressiv | 9’198,50 USDT | -8,01 % | -15,71 Pp. | 44 | 205,62 USDT | -3,20× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,91 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,13 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,45 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’877,89 USDT | -1,22 % | -4,82 Pp. | 65 | 54,76 USDT | -2,42× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’810,24 USDT | -1,90 % | -5,49 Pp. | 53 | 72,77 USDT | -2,92× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’627,62 USDT | -3,72 % | -7,32 Pp. | 46 | 88,93 USDT | -2,42× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’975,86 USDT | -0,24 % | -3,84 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’951,72 USDT | -0,48 % | -4,08 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’903,44 USDT | -0,97 % | -4,56 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10010000 USDT (09.12.2026 23:06 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 120,15500000 USDT (09.12.2026 23:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,13000000 USDT (09.12.2026 23:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 102,80000000 USDT (09.12.2026 23:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 56,09650000 USDT (09.12.2026 23:06 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 457,35000000 USDT (09.12.2026 23:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 776,92000000 USDT (09.12.2026 23:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,29400000 USDT (09.12.2026 23:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,03098229. Letzter Kurs 26’994,50000000 USDT (09.12.2026 23:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 456,52000000 USDT (09.12.2026 23:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 361,07500000 USDT (09.12.2026 23:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 136,04500000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 19,79219056. Letzter Kurs 18,32700000 USDT (09.12.2026 23:06 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:56 UTC, Stop 40,15571429 USDT, Menge 26,12366872. Letzter Kurs 42,29950000 USDT (09.12.2026 23:06 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 0,17981429 USDT, Menge 4’975,81631377. Letzter Kurs 0,17140000 USDT (09.12.2026 23:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 352,21500000 USDT (09.12.2026 23:06 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 10,98852448. Letzter Kurs 37,76650000 USDT (09.12.2026 23:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 330,97000000 USDT (09.12.2026 23:06 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:56 UTC, Stop 52,46314286 USDT, Menge 1,54555829. Letzter Kurs 45,57250000 USDT (09.12.2026 23:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,32375582. Letzter Kurs 46,79550000 USDT (09.12.2026 23:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10010000 USDT (09.12.2026 23:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,13000000 USDT (09.12.2026 23:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 102,80000000 USDT (09.12.2026 23:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 56,09650000 USDT (09.12.2026 23:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 776,92000000 USDT (09.12.2026 23:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,29400000 USDT (09.12.2026 23:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,05982318. Letzter Kurs 26’994,50000000 USDT (09.12.2026 23:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 456,52000000 USDT (09.12.2026 23:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 361,07500000 USDT (09.12.2026 23:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 136,04500000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 37,82033621. Letzter Kurs 18,32700000 USDT (09.12.2026 23:06 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:56 UTC, Stop 40,15571429 USDT, Menge 12,14569004. Letzter Kurs 42,29950000 USDT (09.12.2026 23:06 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 20,99128040. Letzter Kurs 37,76650000 USDT (09.12.2026 23:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 330,97000000 USDT (09.12.2026 23:06 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:56 UTC, Stop 52,46314286 USDT, Menge 0,35287864. Letzter Kurs 45,57250000 USDT (09.12.2026 23:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,45030112. Letzter Kurs 46,79550000 USDT (09.12.2026 23:06 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 137,87857143 USDT, Menge 0,00000000. Letzter Kurs 144,12500000 USDT (09.12.2026 23:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 776,92000000 USDT (09.12.2026 23:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,02210225. Letzter Kurs 26’994,50000000 USDT (09.12.2026 23:06 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 136,04500000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 74,71933347. Letzter Kurs 18,32700000 USDT (09.12.2026 23:06 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:56 UTC, Stop 40,15571429 USDT, Menge 8,43835236. Letzter Kurs 42,29950000 USDT (09.12.2026 23:06 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 41,53164979. Letzter Kurs 37,76650000 USDT (09.12.2026 23:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 330,97000000 USDT (09.12.2026 23:06 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:56 UTC, Stop 52,46314286 USDT, Menge 0,66243398. Letzter Kurs 45,57250000 USDT (09.12.2026 23:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,57584006. Letzter Kurs 46,79550000 USDT (09.12.2026 23:06 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,37090000 USDT (09.12.2026 23:06 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,87000000 USDT (09.12.2026 23:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,13000000 USDT (09.12.2026 23:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 102,80000000 USDT (09.12.2026 23:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,60600000 USDT (09.12.2026 23:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 56,09650000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 95,25300000 USDT (09.12.2026 23:06 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 58,78850000 USDT (09.12.2026 23:06 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 457,35000000 USDT (09.12.2026 23:06 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,13280000 USDT (09.12.2026 23:06 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 251,29000000 USDT (09.12.2026 23:06 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08975000 USDT (09.12.2026 23:06 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 52,20593185. Letzter Kurs 8,02410000 USDT (09.12.2026 23:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 776,92000000 USDT (09.12.2026 23:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,29400000 USDT (09.12.2026 23:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,01506814. Letzter Kurs 26’994,50000000 USDT (09.12.2026 23:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 456,52000000 USDT (09.12.2026 23:06 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 136,07500000 USDT (09.12.2026 23:06 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 361,07500000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 12,79285714 USDT, Menge 1,07737886. Letzter Kurs 18,32700000 USDT (09.12.2026 23:06 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:56 UTC, Stop 38,35742857 USDT, Menge 0,23133876. Letzter Kurs 42,29950000 USDT (09.12.2026 23:06 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 0,18932857 USDT, Menge 2’547,98938618. Letzter Kurs 0,17140000 USDT (09.12.2026 23:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 352,21500000 USDT (09.12.2026 23:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 330,97000000 USDT (09.12.2026 23:06 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 206,21714286 USDT, Menge 1,37406098. Letzter Kurs 212,93500000 USDT (09.12.2026 23:06 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:56 UTC, Stop 59,76578571 USDT, Menge 0,14667044. Letzter Kurs 45,57250000 USDT (09.12.2026 23:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 46,79550000 USDT (09.12.2026 23:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 102,80000000 USDT (09.12.2026 23:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,60600000 USDT (09.12.2026 23:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 56,09650000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 95,25300000 USDT (09.12.2026 23:06 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 457,35000000 USDT (09.12.2026 23:06 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 251,29000000 USDT (09.12.2026 23:06 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08975000 USDT (09.12.2026 23:06 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 103,80020102. Letzter Kurs 8,02410000 USDT (09.12.2026 23:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 776,92000000 USDT (09.12.2026 23:06 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,29400000 USDT (09.12.2026 23:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,03052818. Letzter Kurs 26’994,50000000 USDT (09.12.2026 23:06 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 22:41 UTC, Stop 0,18932857 USDT, Menge 4’704,19446537. Letzter Kurs 0,17140000 USDT (09.12.2026 23:06 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 330,97000000 USDT (09.12.2026 23:06 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 206,21714286 USDT, Menge 2,85935268. Letzter Kurs 212,93500000 USDT (09.12.2026 23:06 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:56 UTC, Stop 59,76578571 USDT, Menge 0,26256296. Letzter Kurs 45,57250000 USDT (09.12.2026 23:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 46,79550000 USDT (09.12.2026 23:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 56,09650000 USDT (09.12.2026 23:06 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 95,25300000 USDT (09.12.2026 23:06 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08975000 USDT (09.12.2026 23:06 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 204,11579514. Letzter Kurs 8,02410000 USDT (09.12.2026 23:06 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 776,92000000 USDT (09.12.2026 23:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,05887335. Letzter Kurs 26’994,50000000 USDT (09.12.2026 23:06 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 22:41 UTC, Stop 0,18932857 USDT, Menge 7’855,96014422. Letzter Kurs 0,17140000 USDT (09.12.2026 23:06 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 46,79550000 USDT (09.12.2026 23:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78100000 USDT (09.12.2026 23:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78100000 USDT (09.12.2026 23:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78100000 USDT (09.12.2026 23:06 UTC).

## Letzte 15 Trades

- **xyz:JP225 (Index, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 23:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’406,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 61’467,42857143 USDT aus 3 × ATR (353,64285714), Menge 0,00021333, Einsatz 12,89 USDT, geplantes Verlustrisiko 0,25 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’447,50000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 23:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’406,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 61’467,42857143 USDT aus 3 × ATR (353,64285714), Menge 0,00015957, Einsatz 9,64 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’447,50000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 09.12.2026 23:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’406,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 61’467,42857143 USDT aus 3 × ATR (353,64285714), Menge 0,00019003, Einsatz 11,48 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’447,50000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 23:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’406,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 62’528,35714286 USDT aus 3 × ATR (353,64285714), Menge 0,00018556, Einsatz 11,21 USDT, geplantes Verlustrisiko 0,41 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’447,50000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 23:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’406,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 62’528,35714286 USDT aus 3 × ATR (353,64285714), Menge 0,00028833, Einsatz 17,42 USDT, geplantes Verlustrisiko 0,64 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 09.12.2026 23:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’447,50000000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,04 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 23:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’406,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 62’528,35714286 USDT aus 3 × ATR (353,64285714), Menge 0,00098482, Einsatz 59,49 USDT, geplantes Verlustrisiko 2,20 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 09.12.2026 23:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’447,50000000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,04 USDT, nach Gebühren -0,15 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 45,06835714 USDT aus 3 × ATR (0,57571429), Menge 0,32375582, Einsatz 15,15 USDT, geplantes Verlustrisiko 0,59 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 45,06835714 USDT aus 3 × ATR (0,57571429), Menge 0,45030112, Einsatz 21,07 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 144,12500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 137,87857143 USDT aus 3 × ATR (2,08214286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 45,06835714 USDT aus 3 × ATR (0,57571429), Menge 0,57584006, Einsatz 26,95 USDT, geplantes Verlustrisiko 1,04 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 43,34121429 USDT aus 3 × ATR (0,57571429), Menge 0,39489456, Einsatz 18,48 USDT, geplantes Verlustrisiko 1,40 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 43,34121429 USDT aus 3 × ATR (0,57571429), Menge 0,59504321, Einsatz 27,85 USDT, geplantes Verlustrisiko 2,10 USDT, Einstiegsgebühr 0,03 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 43,34121429 USDT aus 3 × ATR (0,57571429), Menge 1,85965658, Einsatz 87,02 USDT, geplantes Verlustrisiko 6,57 USDT, Einstiegsgebühr 0,08 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 21:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’353,00000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59’446,78571429 USDT aus 3 × ATR (302,07142857), Menge 0,00102810, Einsatz 62,05 USDT, geplantes Verlustrisiko 1,04 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 09.12.2026 22:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 60’459,50000000 USDT, Gebühr 0,06 USDT, Ergebnis vor Gebühren 0,11 USDT, nach Gebühren -0,00 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 22:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 45,16050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 52,46314286 USDT aus 3 × ATR (2,43421429), Menge 1,54555829, Einsatz 69,80 USDT, geplantes Verlustrisiko 11,42 USDT, Einstiegsgebühr 0,06 USDT.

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
