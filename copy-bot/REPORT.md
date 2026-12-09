# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 21:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’717,50 USDT wert (7,17 %, Kursstand 09.12.2026 21:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’791,02 USDT | -2,09 % | -9,26 Pp. | 113 | 167,40 USDT | -0,34× |
| a | normal | 9’365,51 USDT | -6,34 % | -13,52 Pp. | 60 | 170,94 USDT | -2,55× |
| a | aggressiv | 9’265,69 USDT | -7,34 % | -14,52 Pp. | 40 | 196,81 USDT | -2,42× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,39 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,61 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -7,92 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’913,11 USDT | -0,87 % | -3,96 Pp. | 58 | 51,66 USDT | -1,67× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’862,67 USDT | -1,37 % | -4,47 Pp. | 48 | 66,84 USDT | -1,86× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’631,99 USDT | -3,68 % | -6,77 Pp. | 42 | 84,26 USDT | -2,98× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’974,88 USDT | -0,25 % | -3,34 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’949,77 USDT | -0,50 % | -3,59 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’899,54 USDT | -1,00 % | -4,10 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09920000 USDT (09.12.2026 21:46 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,58000000 USDT (09.12.2026 21:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,18000000 USDT (09.12.2026 21:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 103,42000000 USDT (09.12.2026 21:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,58550000 USDT (09.12.2026 21:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 94,18100000 USDT (09.12.2026 21:46 UTC).
- **MET (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15882857 USDT, Menge 5’984,40907879. Letzter Kurs 0,16970000 USDT (09.12.2026 21:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 458,52000000 USDT (09.12.2026 21:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 103,13110092. Letzter Kurs 8,00330000 USDT (09.12.2026 21:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 759,89000000 USDT (09.12.2026 21:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,29150000 USDT (09.12.2026 21:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,03098229. Letzter Kurs 26’942,50000000 USDT (09.12.2026 21:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 455,78000000 USDT (09.12.2026 21:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 357,82000000 USDT (09.12.2026 21:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:41 UTC, Stop 43,65128571 USDT, Menge 1,21669487. Letzter Kurs 42,28850000 USDT (09.12.2026 21:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 135,65500000 USDT (09.12.2026 21:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 372,55571429 USDT, Menge 2,26163945. Letzter Kurs 351,56000000 USDT (09.12.2026 21:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09920000 USDT (09.12.2026 21:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,18000000 USDT (09.12.2026 21:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 103,42000000 USDT (09.12.2026 21:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,58550000 USDT (09.12.2026 21:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 178,77327068. Letzter Kurs 8,00330000 USDT (09.12.2026 21:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 759,89000000 USDT (09.12.2026 21:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,29150000 USDT (09.12.2026 21:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,05982318. Letzter Kurs 26’942,50000000 USDT (09.12.2026 21:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 455,78000000 USDT (09.12.2026 21:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 357,82000000 USDT (09.12.2026 21:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 09.12.2026 21:41 UTC, Stop 43,65128571 USDT, Menge 1,66762550. Letzter Kurs 42,28850000 USDT (09.12.2026 21:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 135,65500000 USDT (09.12.2026 21:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 372,55571429 USDT, Menge 3,14447214. Letzter Kurs 351,56000000 USDT (09.12.2026 21:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 358,19624341. Letzter Kurs 8,00330000 USDT (09.12.2026 21:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 759,89000000 USDT (09.12.2026 21:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’030,50000000 USDT, Menge 0,02210225. Letzter Kurs 26’942,50000000 USDT (09.12.2026 21:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 135,65500000 USDT (09.12.2026 21:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 372,55571429 USDT, Menge 4,81122095. Letzter Kurs 351,56000000 USDT (09.12.2026 21:46 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,38705000 USDT (09.12.2026 21:46 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,23000000 USDT (09.12.2026 21:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,18000000 USDT (09.12.2026 21:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 103,42000000 USDT (09.12.2026 21:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 439,86500000 USDT (09.12.2026 21:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,23400000 USDT (09.12.2026 21:46 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 593,81500000 USDT (09.12.2026 21:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,58550000 USDT (09.12.2026 21:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 94,18100000 USDT (09.12.2026 21:46 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 58,63100000 USDT (09.12.2026 21:46 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 3’044,11144282. Letzter Kurs 0,16970000 USDT (09.12.2026 21:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 458,52000000 USDT (09.12.2026 21:46 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,10710000 USDT (09.12.2026 21:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 252,09000000 USDT (09.12.2026 21:46 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08945000 USDT (09.12.2026 21:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 52,20593185. Letzter Kurs 8,00330000 USDT (09.12.2026 21:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 759,89000000 USDT (09.12.2026 21:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,29150000 USDT (09.12.2026 21:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,01506814. Letzter Kurs 26’942,50000000 USDT (09.12.2026 21:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 455,78000000 USDT (09.12.2026 21:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 135,71000000 USDT (09.12.2026 21:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 357,82000000 USDT (09.12.2026 21:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:41 UTC, Stop 45,44957143 USDT, Menge 1,28294440. Letzter Kurs 42,28850000 USDT (09.12.2026 21:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 103,42000000 USDT (09.12.2026 21:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 439,86500000 USDT (09.12.2026 21:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,23400000 USDT (09.12.2026 21:46 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 593,81500000 USDT (09.12.2026 21:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,58550000 USDT (09.12.2026 21:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 94,18100000 USDT (09.12.2026 21:46 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 6’065,81471551. Letzter Kurs 0,16970000 USDT (09.12.2026 21:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 458,52000000 USDT (09.12.2026 21:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 252,09000000 USDT (09.12.2026 21:46 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08945000 USDT (09.12.2026 21:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 103,80020102. Letzter Kurs 8,00330000 USDT (09.12.2026 21:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 759,89000000 USDT (09.12.2026 21:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,29150000 USDT (09.12.2026 21:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,03052818. Letzter Kurs 26’942,50000000 USDT (09.12.2026 21:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,58550000 USDT (09.12.2026 21:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 94,18100000 USDT (09.12.2026 21:46 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 9’612,97346914. Letzter Kurs 0,16970000 USDT (09.12.2026 21:46 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08945000 USDT (09.12.2026 21:46 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 204,11579514. Letzter Kurs 8,00330000 USDT (09.12.2026 21:46 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 759,89000000 USDT (09.12.2026 21:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 20:46 UTC, Stop 27’435,50000000 USDT, Menge 0,05887335. Letzter Kurs 26’942,50000000 USDT (09.12.2026 21:46 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 21:41 UTC, Stop 45,44957143 USDT, Menge 0,90460468. Letzter Kurs 42,28850000 USDT (09.12.2026 21:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78200000 USDT (09.12.2026 21:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78200000 USDT (09.12.2026 21:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78200000 USDT (09.12.2026 21:46 UTC).

## Letzte 15 Trades

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 08.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x9cf5ba…cbaf`). Beim Folgecheck: Hyperliquid-Kurs 130,76500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 134,66071429 USDT aus 3 × ATR (1,29857143), Menge 12,11164109, Einsatz 1’583,78 USDT, geplantes Verlustrisiko 50,08 USDT, Einstiegsgebühr 1,43 USDT.
  - Ausstieg 09.12.2026 21:46 UTC. Stop erreicht. Kurs 135,65500000 USDT, Gebühr 1,48 USDT, Ergebnis vor Gebühren -59,23 USDT, nach Gebühren -62,13 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 08.12.2026 15:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x9cf5ba…cbaf`). Beim Folgecheck: Hyperliquid-Kurs 131,07500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 135,05214286 USDT aus 3 × ATR (1,32571429), Menge 11,86967675, Einsatz 1’555,82 USDT, geplantes Verlustrisiko 50,05 USDT, Einstiegsgebühr 1,40 USDT.
  - Ausstieg 09.12.2026 21:46 UTC. Stop erreicht. Kurs 135,71000000 USDT, Gebühr 1,45 USDT, Ergebnis vor Gebühren -55,02 USDT, nach Gebühren -57,87 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**
  - Einstieg 08.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x9cf5ba…cbaf`). Beim Folgecheck: Hyperliquid-Kurs 130,76500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 134,66071429 USDT aus 3 × ATR (1,29857143), Menge 24,13916512, Einsatz 3’156,56 USDT, geplantes Verlustrisiko 99,81 USDT, Einstiegsgebühr 2,84 USDT.
  - Ausstieg 09.12.2026 21:46 UTC. Stop erreicht. Kurs 135,65500000 USDT, Gebühr 2,95 USDT, Ergebnis vor Gebühren -118,04 USDT, nach Gebühren -123,83 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 08.12.2026 15:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x9cf5ba…cbaf`). Beim Folgecheck: Hyperliquid-Kurs 131,07500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 135,05214286 USDT aus 3 × ATR (1,32571429), Menge 1,14076457, Einsatz 149,53 USDT, geplantes Verlustrisiko 4,81 USDT, Einstiegsgebühr 0,13 USDT.
  - Ausstieg 09.12.2026 21:46 UTC. Stop erreicht. Kurs 135,71000000 USDT, Gebühr 0,14 USDT, Ergebnis vor Gebühren -5,29 USDT, nach Gebühren -5,56 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**
  - Einstieg 08.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x9cf5ba…cbaf`). Beim Folgecheck: Hyperliquid-Kurs 130,76500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 134,66071429 USDT aus 3 × ATR (1,29857143), Menge 46,54790186, Einsatz 6’086,84 USDT, geplantes Verlustrisiko 192,46 USDT, Einstiegsgebühr 5,48 USDT.
  - Ausstieg 09.12.2026 21:46 UTC. Stop erreicht. Kurs 135,65500000 USDT, Gebühr 5,68 USDT, Ergebnis vor Gebühren -227,62 USDT, nach Gebühren -238,78 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 135,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 129,60571429 USDT aus 3 × ATR (2,01642857), Menge 7,78677645, Einsatz 1’056,32 USDT, geplantes Verlustrisiko 48,96 USDT, Einstiegsgebühr 0,95 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 351,56000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 372,55571429 USDT aus 3 × ATR (6,99857143), Menge 2,26163945, Einsatz 795,10 USDT, geplantes Verlustrisiko 48,96 USDT, Einstiegsgebühr 0,72 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 135,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 129,60571429 USDT aus 3 × ATR (2,01642857), Menge 14,89867863, Einsatz 2’021,08 USDT, geplantes Verlustrisiko 93,68 USDT, Einstiegsgebühr 1,82 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 351,56000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 372,55571429 USDT aus 3 × ATR (6,99857143), Menge 3,14447214, Einsatz 1’105,47 USDT, geplantes Verlustrisiko 68,07 USDT, Einstiegsgebühr 0,99 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 135,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 129,60571429 USDT aus 3 × ATR (2,01642857), Menge 29,48721067, Einsatz 4’000,09 USDT, geplantes Verlustrisiko 185,42 USDT, Einstiegsgebühr 3,60 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 351,56000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 372,55571429 USDT aus 3 × ATR (6,99857143), Menge 4,81122095, Einsatz 1’691,43 USDT, geplantes Verlustrisiko 104,15 USDT, Einstiegsgebühr 1,52 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**
  - Einstieg 09.12.2026 21:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 36,22700000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 39,82207143 USDT aus 3 × ATR (1,19835714), Menge 0,02621290, Einsatz 0,95 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 21:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,27650000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,02 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 21:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 36,22700000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 43,41714286 USDT aus 3 × ATR (1,19835714), Menge 0,10319765, Einsatz 3,74 USDT, geplantes Verlustrisiko 0,75 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 21:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,27650000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,10 USDT, nach Gebühren 0,09 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 21:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,64100000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 12,75485714 USDT aus 3 × ATR (0,81435714), Menge 1,54738906, Einsatz 27,30 USDT, geplantes Verlustrisiko 7,60 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 09.12.2026 21:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 17,23550000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,63 USDT, nach Gebühren -0,68 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 21:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 41,85300000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 43,65128571 USDT aus 3 × ATR (0,59942857), Menge 1,21669487, Einsatz 50,92 USDT, geplantes Verlustrisiko 2,28 USDT, Einstiegsgebühr 0,05 USDT.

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
