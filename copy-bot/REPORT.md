# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 23:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’770,50 USDT wert (7,71 %, Kursstand 09.12.2026 23:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’759,06 USDT | -2,41 % | -10,11 Pp. | 128 | 181,69 USDT | -0,60× |
| a | normal | 9’319,25 USDT | -6,81 % | -14,51 Pp. | 68 | 177,50 USDT | -2,96× |
| a | aggressiv | 9’153,94 USDT | -8,46 % | -16,17 Pp. | 46 | 206,34 USDT | -3,18× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,92 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,14 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,45 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’874,17 USDT | -1,26 % | -4,86 Pp. | 71 | 56,92 USDT | -2,65× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’810,03 USDT | -1,90 % | -5,50 Pp. | 57 | 76,91 USDT | -3,20× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’631,88 USDT | -3,68 % | -7,28 Pp. | 48 | 94,46 USDT | -2,88× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’976,84 USDT | -0,23 % | -3,83 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’953,67 USDT | -0,46 % | -4,07 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’907,34 USDT | -0,93 % | -4,53 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09970000 USDT (09.12.2026 23:16 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,84500000 USDT (09.12.2026 23:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,03000000 USDT (09.12.2026 23:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 102,27000000 USDT (09.12.2026 23:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 56,04250000 USDT (09.12.2026 23:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 455,76000000 USDT (09.12.2026 23:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 769,64000000 USDT (09.12.2026 23:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,27650000 USDT (09.12.2026 23:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,03098229. Letzter Kurs 26’933,50000000 USDT (09.12.2026 23:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 456,47000000 USDT (09.12.2026 23:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 359,56000000 USDT (09.12.2026 23:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 135,70000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 19,79219056. Letzter Kurs 18,09900000 USDT (09.12.2026 23:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 351,35000000 USDT (09.12.2026 23:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 10,98852448. Letzter Kurs 37,28950000 USDT (09.12.2026 23:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 329,60000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,32375582. Letzter Kurs 46,69650000 USDT (09.12.2026 23:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,01852405. Letzter Kurs 60’317,00000000 USDT (09.12.2026 23:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:16 UTC, Stop 44,30785714 USDT, Menge 21,82784342. Letzter Kurs 42,17550000 USDT (09.12.2026 23:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:16 UTC, Stop 216,42142857 USDT, Menge 0,00000000. Letzter Kurs 212,32000000 USDT (09.12.2026 23:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09970000 USDT (09.12.2026 23:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,03000000 USDT (09.12.2026 23:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 102,27000000 USDT (09.12.2026 23:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 56,04250000 USDT (09.12.2026 23:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 769,64000000 USDT (09.12.2026 23:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,27650000 USDT (09.12.2026 23:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,05982318. Letzter Kurs 26’933,50000000 USDT (09.12.2026 23:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 456,47000000 USDT (09.12.2026 23:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 359,56000000 USDT (09.12.2026 23:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 135,70000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 37,82033621. Letzter Kurs 18,09900000 USDT (09.12.2026 23:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 20,99128040. Letzter Kurs 37,28950000 USDT (09.12.2026 23:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 329,60000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,45030112. Letzter Kurs 46,69650000 USDT (09.12.2026 23:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00875508. Letzter Kurs 60’317,00000000 USDT (09.12.2026 23:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 09.12.2026 23:16 UTC, Stop 44,30785714 USDT, Menge 0,54685238. Letzter Kurs 42,17550000 USDT (09.12.2026 23:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 23:16 UTC, Stop 216,42142857 USDT, Menge 0,00000000. Letzter Kurs 212,32000000 USDT (09.12.2026 23:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 769,64000000 USDT (09.12.2026 23:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,02210225. Letzter Kurs 26’933,50000000 USDT (09.12.2026 23:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 135,70000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 21:51 UTC, Stop 15,23592857 USDT, Menge 74,71933347. Letzter Kurs 18,09900000 USDT (09.12.2026 23:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 41,53164979. Letzter Kurs 37,28950000 USDT (09.12.2026 23:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 329,60000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,57584006. Letzter Kurs 46,69650000 USDT (09.12.2026 23:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00621782. Letzter Kurs 60’317,00000000 USDT (09.12.2026 23:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 09.12.2026 23:16 UTC, Stop 44,30785714 USDT, Menge 0,87815860. Letzter Kurs 42,17550000 USDT (09.12.2026 23:16 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,37545000 USDT (09.12.2026 23:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,02500000 USDT (09.12.2026 23:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,03000000 USDT (09.12.2026 23:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 102,27000000 USDT (09.12.2026 23:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,60600000 USDT (09.12.2026 23:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 56,04250000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 94,65700000 USDT (09.12.2026 23:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 455,76000000 USDT (09.12.2026 23:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,10240000 USDT (09.12.2026 23:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 250,83000000 USDT (09.12.2026 23:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08955000 USDT (09.12.2026 23:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 769,64000000 USDT (09.12.2026 23:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,27650000 USDT (09.12.2026 23:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,01506814. Letzter Kurs 26’933,50000000 USDT (09.12.2026 23:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 456,47000000 USDT (09.12.2026 23:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 135,65500000 USDT (09.12.2026 23:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 359,56000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:51 UTC, Stop 12,79285714 USDT, Menge 1,07737886. Letzter Kurs 18,09900000 USDT (09.12.2026 23:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 351,35000000 USDT (09.12.2026 23:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 329,60000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 46,69650000 USDT (09.12.2026 23:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 60’317,00000000 USDT (09.12.2026 23:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:16 UTC, Stop 46,44021429 USDT, Menge 11,36496913. Letzter Kurs 42,17550000 USDT (09.12.2026 23:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:16 UTC, Stop 220,52285714 USDT, Menge 1,81967596. Letzter Kurs 212,32000000 USDT (09.12.2026 23:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 102,27000000 USDT (09.12.2026 23:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,60600000 USDT (09.12.2026 23:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 56,04250000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 94,65700000 USDT (09.12.2026 23:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 455,76000000 USDT (09.12.2026 23:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 250,83000000 USDT (09.12.2026 23:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08955000 USDT (09.12.2026 23:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 769,64000000 USDT (09.12.2026 23:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,27650000 USDT (09.12.2026 23:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,03052818. Letzter Kurs 26’933,50000000 USDT (09.12.2026 23:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 329,60000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 46,69650000 USDT (09.12.2026 23:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 60’317,00000000 USDT (09.12.2026 23:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 23:16 UTC, Stop 46,44021429 USDT, Menge 22,58387693. Letzter Kurs 42,17550000 USDT (09.12.2026 23:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:16 UTC, Stop 220,52285714 USDT, Menge 3,16930202. Letzter Kurs 212,32000000 USDT (09.12.2026 23:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 56,04250000 USDT (09.12.2026 23:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 94,65700000 USDT (09.12.2026 23:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08955000 USDT (09.12.2026 23:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 769,64000000 USDT (09.12.2026 23:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,05887335. Letzter Kurs 26’933,50000000 USDT (09.12.2026 23:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 46,69650000 USDT (09.12.2026 23:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 60’317,00000000 USDT (09.12.2026 23:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 23:16 UTC, Stop 46,44021429 USDT, Menge 44,35327203. Letzter Kurs 42,17550000 USDT (09.12.2026 23:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:16 UTC, Stop 220,52285714 USDT, Menge 5,26280938. Letzter Kurs 212,32000000 USDT (09.12.2026 23:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78000000 USDT (09.12.2026 23:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78000000 USDT (09.12.2026 23:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78000000 USDT (09.12.2026 23:16 UTC).

## Letzte 15 Trades

- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,17030000, Hyperliquid-Kurs 0,17020000 USDT. Stop 0,17981429 USDT aus 3 × ATR (0,00317143), Menge 4’975,81631377, Einsatz 847,38 USDT, geplantes Verlustrisiko 49,08 USDT, Einstiegsgebühr 0,85 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,17220000 USDT, Gebühr 0,86 USDT, Ergebnis vor Gebühren -9,45 USDT, nach Gebühren -11,16 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 22:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 45,16050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 52,46314286 USDT aus 3 × ATR (2,43421429), Menge 1,54555829, Einsatz 69,80 USDT, geplantes Verlustrisiko 11,42 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46,14050000 USDT, Gebühr 0,06 USDT, Ergebnis vor Gebühren -1,51 USDT, nach Gebühren -1,64 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 22:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 45,16050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 52,46314286 USDT aus 3 × ATR (2,43421429), Menge 0,35287864, Einsatz 15,94 USDT, geplantes Verlustrisiko 2,61 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46,14050000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,35 USDT, nach Gebühren -0,37 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 144,12500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 137,87857143 USDT aus 3 × ATR (2,08214286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,86500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 09.12.2026 22:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 45,16050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 52,46314286 USDT aus 3 × ATR (2,43421429), Menge 0,66243398, Einsatz 29,92 USDT, geplantes Verlustrisiko 4,90 USDT, Einstiegsgebühr 0,03 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46,14050000 USDT, Gebühr 0,03 USDT, Ergebnis vor Gebühren -0,65 USDT, nach Gebühren -0,70 USDT.
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 57,89150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 61,52707143 USDT aus 3 × ATR (0,60592857), Menge 0,24958079, Einsatz 14,45 USDT, geplantes Verlustrisiko 0,93 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 58,65800000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,19 USDT, nach Gebühren -0,22 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,72205714 USDT aus 3 × ATR (0,15559286), Menge 52,20593185, Einsatz 406,61 USDT, geplantes Verlustrisiko 49,51 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,97710000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren -9,85 USDT, nach Gebühren -10,59 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,17030000, Hyperliquid-Kurs 0,17020000 USDT. Stop 0,18932857 USDT aus 3 × ATR (0,00317143), Menge 2’547,98938618, Einsatz 433,92 USDT, geplantes Verlustrisiko 49,40 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,17220000 USDT, Gebühr 0,44 USDT, Ergebnis vor Gebühren -4,84 USDT, nach Gebühren -5,71 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 22:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 45,16050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59,76578571 USDT aus 3 × ATR (2,43421429), Menge 0,14667044, Einsatz 6,62 USDT, geplantes Verlustrisiko 2,16 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46,14050000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,14 USDT, nach Gebühren -0,16 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,72205714 USDT aus 3 × ATR (0,15559286), Menge 103,80020102, Einsatz 808,45 USDT, geplantes Verlustrisiko 98,45 USDT, Einstiegsgebühr 0,73 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,97710000 USDT, Gebühr 0,75 USDT, Ergebnis vor Gebühren -19,58 USDT, nach Gebühren -21,05 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,17030000, Hyperliquid-Kurs 0,17020000 USDT. Stop 0,18932857 USDT aus 3 × ATR (0,00317143), Menge 4’704,19446537, Einsatz 801,12 USDT, geplantes Verlustrisiko 91,21 USDT, Einstiegsgebühr 0,80 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,17220000 USDT, Gebühr 0,81 USDT, Ergebnis vor Gebühren -8,94 USDT, nach Gebühren -10,55 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 22:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 45,16050000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59,76578571 USDT aus 3 × ATR (2,43421429), Menge 0,26256296, Einsatz 11,86 USDT, geplantes Verlustrisiko 3,86 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 46,14050000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,26 USDT, nach Gebühren -0,28 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,72205714 USDT aus 3 × ATR (0,15559286), Menge 204,11579514, Einsatz 1’589,76 USDT, geplantes Verlustrisiko 193,59 USDT, Einstiegsgebühr 1,43 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,97710000 USDT, Gebühr 1,47 USDT, Ergebnis vor Gebühren -38,50 USDT, nach Gebühren -41,39 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 09.12.2026 22:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,17030000, Hyperliquid-Kurs 0,17020000 USDT. Stop 0,18932857 USDT aus 3 × ATR (0,00317143), Menge 7’855,96014422, Einsatz 1’337,87 USDT, geplantes Verlustrisiko 152,31 USDT, Einstiegsgebühr 1,34 USDT.
  - Ausstieg 09.12.2026 23:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,17220000 USDT, Gebühr 1,35 USDT, Ergebnis vor Gebühren -14,93 USDT, nach Gebühren -17,62 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,17550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 44,30785714 USDT aus 3 × ATR (0,71078571), Menge 21,82784342, Einsatz 920,60 USDT, geplantes Verlustrisiko 48,24 USDT, Einstiegsgebühr 0,83 USDT.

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
