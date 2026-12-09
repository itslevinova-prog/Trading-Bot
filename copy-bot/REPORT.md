# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 22:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’768,69 USDT wert (7,69 %, Kursstand 09.12.2026 22:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’814,08 USDT | -1,86 % | -9,55 Pp. | 123 | 177,03 USDT | -0,59× |
| a | normal | 9’373,52 USDT | -6,26 % | -13,95 Pp. | 64 | 176,03 USDT | -2,99× |
| a | aggressiv | 9’272,13 USDT | -7,28 % | -14,97 Pp. | 43 | 204,59 USDT | -3,20× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,90 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,12 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,44 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’870,01 USDT | -1,30 % | -4,88 Pp. | 63 | 53,10 USDT | -1,41× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’790,17 USDT | -2,10 % | -5,68 Pp. | 51 | 69,47 USDT | -1,49× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’548,06 USDT | -4,52 % | -8,10 Pp. | 45 | 88,74 USDT | -2,42× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’974,88 USDT | -0,25 % | -3,84 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’949,77 USDT | -0,50 % | -4,09 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’899,54 USDT | -1,00 % | -4,59 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10020000 USDT (09.12.2026 22:46 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 120,69500000 USDT (09.12.2026 22:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,23000000 USDT (09.12.2026 22:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 103,34500000 USDT (09.12.2026 22:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,79500000 USDT (09.12.2026 22:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 459,09500000 USDT (09.12.2026 22:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 772,19000000 USDT (09.12.2026 22:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,32200000 USDT (09.12.2026 22:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,03098229. Letzter Kurs 26’997,50000000 USDT (09.12.2026 22:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 456,80000000 USDT (09.12.2026 22:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 362,22500000 USDT (09.12.2026 22:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 136,84500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 19,79219056. Letzter Kurs 18,63050000 USDT (09.12.2026 22:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:56 UTC, Stop 40,15571429 USDT, Menge 26,12366872. Letzter Kurs 42,70300000 USDT (09.12.2026 22:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:56 UTC, Stop 59’446,78571429 USDT, Menge 0,00102810. Letzter Kurs 60’405,50000000 USDT (09.12.2026 22:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 0,17981429 USDT, Menge 4’975,81631377. Letzter Kurs 0,17030000 USDT (09.12.2026 22:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 351,85000000 USDT (09.12.2026 22:46 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 10,98852448. Letzter Kurs 38,18750000 USDT (09.12.2026 22:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10020000 USDT (09.12.2026 22:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,23000000 USDT (09.12.2026 22:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 103,34500000 USDT (09.12.2026 22:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,79500000 USDT (09.12.2026 22:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 772,19000000 USDT (09.12.2026 22:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,32200000 USDT (09.12.2026 22:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,05982318. Letzter Kurs 26’997,50000000 USDT (09.12.2026 22:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 456,80000000 USDT (09.12.2026 22:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 362,22500000 USDT (09.12.2026 22:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 136,84500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 37,82033621. Letzter Kurs 18,63050000 USDT (09.12.2026 22:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:56 UTC, Stop 40,15571429 USDT, Menge 12,14569004. Letzter Kurs 42,70300000 USDT (09.12.2026 22:46 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 20,99128040. Letzter Kurs 38,18750000 USDT (09.12.2026 22:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 772,19000000 USDT (09.12.2026 22:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,02210225. Letzter Kurs 26’997,50000000 USDT (09.12.2026 22:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 136,84500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 74,71933347. Letzter Kurs 18,63050000 USDT (09.12.2026 22:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:56 UTC, Stop 40,15571429 USDT, Menge 8,43835236. Letzter Kurs 42,70300000 USDT (09.12.2026 22:46 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 41,53164979. Letzter Kurs 38,18750000 USDT (09.12.2026 22:46 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,37115000 USDT (09.12.2026 22:46 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,24000000 USDT (09.12.2026 22:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,23000000 USDT (09.12.2026 22:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 103,34500000 USDT (09.12.2026 22:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 446,39500000 USDT (09.12.2026 22:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,55900000 USDT (09.12.2026 22:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,79500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 96,12700000 USDT (09.12.2026 22:46 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 59,04350000 USDT (09.12.2026 22:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 459,09500000 USDT (09.12.2026 22:46 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,14330000 USDT (09.12.2026 22:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 252,21000000 USDT (09.12.2026 22:46 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08975000 USDT (09.12.2026 22:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 52,20593185. Letzter Kurs 8,28285000 USDT (09.12.2026 22:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 772,19000000 USDT (09.12.2026 22:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,32200000 USDT (09.12.2026 22:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,01506814. Letzter Kurs 26’997,50000000 USDT (09.12.2026 22:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 456,80000000 USDT (09.12.2026 22:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 136,79500000 USDT (09.12.2026 22:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 362,22500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 12,79285714 USDT, Menge 1,07737886. Letzter Kurs 18,63050000 USDT (09.12.2026 22:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:56 UTC, Stop 38,35742857 USDT, Menge 0,23133876. Letzter Kurs 42,70300000 USDT (09.12.2026 22:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 0,18932857 USDT, Menge 2’547,98938618. Letzter Kurs 0,17030000 USDT (09.12.2026 22:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 351,85000000 USDT (09.12.2026 22:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 103,34500000 USDT (09.12.2026 22:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 446,39500000 USDT (09.12.2026 22:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,55900000 USDT (09.12.2026 22:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,79500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 96,12700000 USDT (09.12.2026 22:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 459,09500000 USDT (09.12.2026 22:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 252,21000000 USDT (09.12.2026 22:46 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08975000 USDT (09.12.2026 22:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 103,80020102. Letzter Kurs 8,28285000 USDT (09.12.2026 22:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 772,19000000 USDT (09.12.2026 22:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,32200000 USDT (09.12.2026 22:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,03052818. Letzter Kurs 26’997,50000000 USDT (09.12.2026 22:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 22:41 UTC, Stop 0,18932857 USDT, Menge 4’704,19446537. Letzter Kurs 0,17030000 USDT (09.12.2026 22:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,79500000 USDT (09.12.2026 22:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 96,12700000 USDT (09.12.2026 22:46 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08975000 USDT (09.12.2026 22:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 204,11579514. Letzter Kurs 8,28285000 USDT (09.12.2026 22:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 772,19000000 USDT (09.12.2026 22:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,05887335. Letzter Kurs 26’997,50000000 USDT (09.12.2026 22:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 22:41 UTC, Stop 0,18932857 USDT, Menge 7’855,96014422. Letzter Kurs 0,17030000 USDT (09.12.2026 22:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78200000 USDT (09.12.2026 22:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78200000 USDT (09.12.2026 22:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78200000 USDT (09.12.2026 22:46 UTC).

## Letzte 15 Trades

- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,25527857 USDT aus 3 × ATR (0,15559286), Menge 103,13110092, Einsatz 803,24 USDT, geplantes Verlustrisiko 49,63 USDT, Einstiegsgebühr 0,72 USDT.
  - Ausstieg 09.12.2026 22:46 UTC. Stop erreicht. Kurs 8,28285000 USDT, Gebühr 0,77 USDT, Ergebnis vor Gebühren -50,98 USDT, nach Gebühren -52,47 USDT.
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 22:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 325,02000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 311,02928571 USDT aus 3 × ATR (4,66357143), Menge 1,38487787, Einsatz 450,11 USDT, geplantes Verlustrisiko 20,17 USDT, Einstiegsgebühr 0,41 USDT.
  - Ausstieg 09.12.2026 22:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 329,53500000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren 6,25 USDT, nach Gebühren 5,44 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,25527857 USDT aus 3 × ATR (0,15559286), Menge 178,77327068, Einsatz 1’392,38 USDT, geplantes Verlustrisiko 86,03 USDT, Einstiegsgebühr 1,25 USDT.
  - Ausstieg 09.12.2026 22:46 UTC. Stop erreicht. Kurs 8,28285000 USDT, Gebühr 1,33 USDT, Ergebnis vor Gebühren -88,38 USDT, nach Gebühren -90,96 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,25527857 USDT aus 3 × ATR (0,15559286), Menge 358,19624341, Einsatz 2’789,81 USDT, geplantes Verlustrisiko 172,37 USDT, Einstiegsgebühr 2,51 USDT.
  - Ausstieg 09.12.2026 22:46 UTC. Stop erreicht. Kurs 8,28285000 USDT, Gebühr 2,67 USDT, Ergebnis vor Gebühren -177,07 USDT, nach Gebühren -182,26 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 22:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 38,18750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 33,78650000 USDT aus 3 × ATR (1,46700000), Menge 10,98852448, Einsatz 419,62 USDT, geplantes Verlustrisiko 49,07 USDT, Einstiegsgebühr 0,38 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 22:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 38,18750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 33,78650000 USDT aus 3 × ATR (1,46700000), Menge 20,99128040, Einsatz 801,60 USDT, geplantes Verlustrisiko 93,74 USDT, Einstiegsgebühr 0,72 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**
  - Einstieg 09.12.2026 22:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 38,18750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 33,78650000 USDT aus 3 × ATR (1,46700000), Menge 41,53164979, Einsatz 1’585,99 USDT, geplantes Verlustrisiko 185,47 USDT, Einstiegsgebühr 1,43 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 22:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,69750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 42,09850000 USDT aus 3 × ATR (1,46700000), Menge 10,96765734, Einsatz 413,45 USDT, geplantes Verlustrisiko 49,06 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 09.12.2026 22:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,91050000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren -2,34 USDT, nach Gebühren -3,08 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 22:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,69750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 46,49950000 USDT aus 3 × ATR (1,46700000), Menge 5,56516981, Einsatz 209,79 USDT, geplantes Verlustrisiko 49,41 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 09.12.2026 22:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,91050000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren -1,19 USDT, nach Gebühren -1,56 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**
  - Einstieg 09.12.2026 22:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,69750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 46,49950000 USDT aus 3 × ATR (1,46700000), Menge 11,06191266, Einsatz 417,01 USDT, geplantes Verlustrisiko 98,21 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 09.12.2026 22:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,91050000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren -2,36 USDT, nach Gebühren -3,11 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**
  - Einstieg 09.12.2026 22:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,69750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 46,49950000 USDT aus 3 × ATR (1,46700000), Menge 21,59842223, Einsatz 814,21 USDT, geplantes Verlustrisiko 191,75 USDT, Einstiegsgebühr 0,73 USDT.
  - Ausstieg 09.12.2026 22:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,91050000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren -4,60 USDT, nach Gebühren -6,07 USDT.
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,17030000, Hyperliquid-Kurs 0,17020000 USDT. Stop 0,17981429 USDT aus 3 × ATR (0,00317143), Menge 4’975,81631377, Einsatz 847,38 USDT, geplantes Verlustrisiko 49,08 USDT, Einstiegsgebühr 0,85 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 352,14000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 331,14857143 USDT aus 3 × ATR (6,99714286), Menge 2,27151363, Einsatz 799,89 USDT, geplantes Verlustrisiko 49,08 USDT, Einstiegsgebühr 0,72 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,17030000, Hyperliquid-Kurs 0,17020000 USDT. Stop 0,18932857 USDT aus 3 × ATR (0,00317143), Menge 2’547,98938618, Einsatz 433,92 USDT, geplantes Verlustrisiko 49,40 USDT, Einstiegsgebühr 0,43 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 352,14000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 310,15714286 USDT aus 3 × ATR (6,99714286), Menge 0,06635091, Einsatz 23,36 USDT, geplantes Verlustrisiko 2,83 USDT, Einstiegsgebühr 0,02 USDT.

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
