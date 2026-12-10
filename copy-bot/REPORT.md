# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 00:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’749,10 USDT wert (7,49 %, Kursstand 10.12.2026 00:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’787,70 USDT | -2,12 % | -9,61 Pp. | 133 | 186,00 USDT | -0,57× |
| a | normal | 9’343,94 USDT | -6,56 % | -14,05 Pp. | 72 | 181,67 USDT | -2,83× |
| a | aggressiv | 9’223,63 USDT | -7,76 % | -15,25 Pp. | 49 | 209,96 USDT | -2,87× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,71 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,92 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,24 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’872,36 USDT | -1,28 % | -4,67 Pp. | 77 | 60,88 USDT | -2,58× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’811,04 USDT | -1,89 % | -5,29 Pp. | 62 | 81,74 USDT | -3,14× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’626,24 USDT | -3,74 % | -7,13 Pp. | 52 | 102,67 USDT | -2,84× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’975,86 USDT | -0,24 % | -3,64 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’951,72 USDT | -0,48 % | -3,88 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’903,44 USDT | -0,97 % | -4,36 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10000000 USDT (10.12.2026 00:16 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,89500000 USDT (10.12.2026 00:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,25000000 USDT (10.12.2026 00:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 102,18500000 USDT (10.12.2026 00:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,91750000 USDT (10.12.2026 00:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 797,36000000 USDT (10.12.2026 00:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,27400000 USDT (10.12.2026 00:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 456,45000000 USDT (10.12.2026 00:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 360,25000000 USDT (10.12.2026 00:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 136,76000000 USDT (10.12.2026 00:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 352,50000000 USDT (10.12.2026 00:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 10,98852448. Letzter Kurs 37,57000000 USDT (10.12.2026 00:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 328,52500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,32375582. Letzter Kurs 46,76350000 USDT (10.12.2026 00:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,01852405. Letzter Kurs 60’317,50000000 USDT (10.12.2026 00:16 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,12459286 USDT, Menge 2’011,68416607. Letzter Kurs 0,13290000 USDT (10.12.2026 00:16 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 156,29580461. Letzter Kurs 0,04919000 USDT (10.12.2026 00:16 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 111,17728571 USDT, Menge 5,39410741. Letzter Kurs 102,30000000 USDT (10.12.2026 00:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:46 UTC, Stop 40,19914286 USDT, Menge 7,71113903. Letzter Kurs 42,39750000 USDT (10.12.2026 00:16 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 00:01 UTC, Stop 150,40000000 USDT, Menge 5,78882416. Letzter Kurs 144,61500000 USDT (10.12.2026 00:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 00:06 UTC, Stop 26’342,71428571 USDT, Menge 0,01331164. Letzter Kurs 26’974,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 00:11 UTC, Stop 217,58642857 USDT, Menge 0,04104006. Letzter Kurs 212,71500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 00:16 UTC, Stop 32,54942857 USDT, Menge 0,13231897. Letzter Kurs 37,62500000 USDT (10.12.2026 00:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10000000 USDT (10.12.2026 00:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,25000000 USDT (10.12.2026 00:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 102,18500000 USDT (10.12.2026 00:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,91750000 USDT (10.12.2026 00:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 797,36000000 USDT (10.12.2026 00:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,27400000 USDT (10.12.2026 00:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 456,45000000 USDT (10.12.2026 00:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 360,25000000 USDT (10.12.2026 00:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 136,76000000 USDT (10.12.2026 00:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 20,99128040. Letzter Kurs 37,57000000 USDT (10.12.2026 00:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 328,52500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,45030112. Letzter Kurs 46,76350000 USDT (10.12.2026 00:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00875508. Letzter Kurs 60’317,50000000 USDT (10.12.2026 00:16 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 96,01800851. Letzter Kurs 0,04919000 USDT (10.12.2026 00:16 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 00:01 UTC, Stop 150,40000000 USDT, Menge 11,03782509. Letzter Kurs 144,61500000 USDT (10.12.2026 00:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 00:06 UTC, Stop 26’342,71428571 USDT, Menge 0,02580189. Letzter Kurs 26’974,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 00:11 UTC, Stop 217,58642857 USDT, Menge 0,02991688. Letzter Kurs 212,71500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 00:16 UTC, Stop 32,54942857 USDT, Menge 0,22334720. Letzter Kurs 37,62500000 USDT (10.12.2026 00:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 797,36000000 USDT (10.12.2026 00:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 136,76000000 USDT (10.12.2026 00:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 22:46 UTC, Stop 33,78650000 USDT, Menge 41,53164979. Letzter Kurs 37,57000000 USDT (10.12.2026 00:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 328,52500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,57584006. Letzter Kurs 46,76350000 USDT (10.12.2026 00:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00621782. Letzter Kurs 60’317,50000000 USDT (10.12.2026 00:16 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 164,71500026. Letzter Kurs 0,04919000 USDT (10.12.2026 00:16 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 00:01 UTC, Stop 150,40000000 USDT, Menge 4,08446270. Letzter Kurs 144,61500000 USDT (10.12.2026 00:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 00:06 UTC, Stop 26’342,71428571 USDT, Menge 0,05192729. Letzter Kurs 26’974,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 00:11 UTC, Stop 217,58642857 USDT, Menge 0,03607726. Letzter Kurs 212,71500000 USDT (10.12.2026 00:16 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,36905000 USDT (10.12.2026 00:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,34000000 USDT (10.12.2026 00:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,25000000 USDT (10.12.2026 00:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 102,18500000 USDT (10.12.2026 00:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,77200000 USDT (10.12.2026 00:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,91750000 USDT (10.12.2026 00:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 95,34800000 USDT (10.12.2026 00:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,16130000 USDT (10.12.2026 00:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 250,04500000 USDT (10.12.2026 00:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 797,36000000 USDT (10.12.2026 00:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,27400000 USDT (10.12.2026 00:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 456,45000000 USDT (10.12.2026 00:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 136,70000000 USDT (10.12.2026 00:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 360,25000000 USDT (10.12.2026 00:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 352,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 328,52500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 46,76350000 USDT (10.12.2026 00:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 60’317,50000000 USDT (10.12.2026 00:16 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,11698571 USDT, Menge 3’192,67106243. Letzter Kurs 0,13290000 USDT (10.12.2026 00:16 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,15351429 USDT, Menge 2’258,38636940. Letzter Kurs 0,17290000 USDT (10.12.2026 00:16 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 190,61594420. Letzter Kurs 0,04919000 USDT (10.12.2026 00:16 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 2,75018784. Letzter Kurs 102,30000000 USDT (10.12.2026 00:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 5,37489547. Letzter Kurs 42,39750000 USDT (10.12.2026 00:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:51 UTC, Stop 1,09983571 USDT, Menge 1,06898470. Letzter Kurs 1,08905000 USDT (10.12.2026 00:16 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 00:01 UTC, Stop 156,83500000 USDT, Menge 3,75676368. Letzter Kurs 144,61500000 USDT (10.12.2026 00:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 00:06 UTC, Stop 25’700,92857143 USDT, Menge 0,00963674. Letzter Kurs 26’974,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 00:11 UTC, Stop 222,12285714 USDT, Menge 0,04557204. Letzter Kurs 212,71500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,09470569. Letzter Kurs 37,62500000 USDT (10.12.2026 00:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 102,18500000 USDT (10.12.2026 00:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,77200000 USDT (10.12.2026 00:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,91750000 USDT (10.12.2026 00:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 95,34800000 USDT (10.12.2026 00:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 250,04500000 USDT (10.12.2026 00:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 797,36000000 USDT (10.12.2026 00:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,27400000 USDT (10.12.2026 00:16 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 328,52500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 46,76350000 USDT (10.12.2026 00:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 60’317,50000000 USDT (10.12.2026 00:16 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:21 UTC, Stop 0,11698571 USDT, Menge 1’718,69823918. Letzter Kurs 0,13290000 USDT (10.12.2026 00:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:26 UTC, Stop 45’421,74714286 USDT, Menge 0,00000993. Letzter Kurs 50’191,70000000 USDT (10.12.2026 00:16 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 338,27077180. Letzter Kurs 0,04919000 USDT (10.12.2026 00:16 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 5,46837562. Letzter Kurs 102,30000000 USDT (10.12.2026 00:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 8,51191075. Letzter Kurs 42,39750000 USDT (10.12.2026 00:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:51 UTC, Stop 1,09983571 USDT, Menge 2,79522558. Letzter Kurs 1,08905000 USDT (10.12.2026 00:16 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 00:01 UTC, Stop 156,83500000 USDT, Menge 7,47314953. Letzter Kurs 144,61500000 USDT (10.12.2026 00:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 00:06 UTC, Stop 25’700,92857143 USDT, Menge 0,01448996. Letzter Kurs 26’974,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 00:11 UTC, Stop 222,12285714 USDT, Menge 0,06682233. Letzter Kurs 212,71500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,14805486. Letzter Kurs 37,62500000 USDT (10.12.2026 00:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,91750000 USDT (10.12.2026 00:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 95,34800000 USDT (10.12.2026 00:16 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 797,36000000 USDT (10.12.2026 00:16 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 46,76350000 USDT (10.12.2026 00:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 60’317,50000000 USDT (10.12.2026 00:16 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 472,87780363. Letzter Kurs 0,04919000 USDT (10.12.2026 00:16 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 10,73370899. Letzter Kurs 102,30000000 USDT (10.12.2026 00:16 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 16,95158847. Letzter Kurs 42,39750000 USDT (10.12.2026 00:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:51 UTC, Stop 1,09983571 USDT, Menge 10,87564109. Letzter Kurs 1,08905000 USDT (10.12.2026 00:16 UTC).
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 00:01 UTC, Stop 156,83500000 USDT, Menge 14,69693503. Letzter Kurs 144,61500000 USDT (10.12.2026 00:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 00:06 UTC, Stop 25’700,92857143 USDT, Menge 0,01917244. Letzter Kurs 26’974,50000000 USDT (10.12.2026 00:16 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 00:11 UTC, Stop 222,12285714 USDT, Menge 0,12526397. Letzter Kurs 212,71500000 USDT (10.12.2026 00:16 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,53090449. Letzter Kurs 37,62500000 USDT (10.12.2026 00:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78100000 USDT (10.12.2026 00:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78100000 USDT (10.12.2026 00:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78100000 USDT (10.12.2026 00:16 UTC).

## Letzte 15 Trades

- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,54942857 USDT aus 3 × ATR (1,69185714), Menge 0,13231897, Einsatz 4,98 USDT, geplantes Verlustrisiko 0,68 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,54942857 USDT aus 3 × ATR (1,69185714), Menge 0,22334720, Einsatz 8,40 USDT, geplantes Verlustrisiko 1,15 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27,47385714 USDT aus 3 × ATR (1,69185714), Menge 0,09470569, Einsatz 3,56 USDT, geplantes Verlustrisiko 0,97 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27,47385714 USDT aus 3 × ATR (1,69185714), Menge 0,14805486, Einsatz 5,57 USDT, geplantes Verlustrisiko 1,51 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27,47385714 USDT aus 3 × ATR (1,69185714), Menge 0,53090449, Einsatz 19,98 USDT, geplantes Verlustrisiko 5,42 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 217,58642857 USDT aus 3 × ATR (1,51214286), Menge 0,04104006, Einsatz 8,74 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 217,58642857 USDT aus 3 × ATR (1,51214286), Menge 0,02991688, Einsatz 6,37 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 217,58642857 USDT aus 3 × ATR (1,51214286), Menge 0,03607726, Einsatz 7,69 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 222,12285714 USDT aus 3 × ATR (1,51214286), Menge 0,04557204, Einsatz 9,71 USDT, geplantes Verlustrisiko 0,43 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 222,12285714 USDT aus 3 × ATR (1,51214286), Menge 0,06682233, Einsatz 14,24 USDT, geplantes Verlustrisiko 0,63 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 222,12285714 USDT aus 3 × ATR (1,51214286), Menge 0,12526397, Einsatz 26,69 USDT, geplantes Verlustrisiko 1,19 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 21:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,67900000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 15,23592857 USDT aus 3 × ATR (0,81435714), Menge 19,79219056, Einsatz 349,91 USDT, geplantes Verlustrisiko 48,94 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 10.12.2026 00:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 18,45100000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 15,28 USDT, nach Gebühren 14,64 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 21:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,67900000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 15,23592857 USDT aus 3 × ATR (0,81435714), Menge 37,82033621, Einsatz 668,63 USDT, geplantes Verlustrisiko 93,52 USDT, Einstiegsgebühr 0,60 USDT.
  - Ausstieg 10.12.2026 00:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 18,45100000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren 29,20 USDT, nach Gebühren 27,97 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 21:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,67900000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 15,23592857 USDT aus 3 × ATR (0,81435714), Menge 74,71933347, Einsatz 1’320,96 USDT, geplantes Verlustrisiko 184,76 USDT, Einstiegsgebühr 1,19 USDT.
  - Ausstieg 10.12.2026 00:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 18,45100000 USDT, Gebühr 1,24 USDT, Ergebnis vor Gebühren 57,68 USDT, nach Gebühren 55,25 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 21:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,67900000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 12,79285714 USDT aus 3 × ATR (0,81435714), Menge 1,07737886, Einsatz 19,05 USDT, geplantes Verlustrisiko 5,29 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 10.12.2026 00:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 18,45100000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,83 USDT, nach Gebühren 0,80 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-09 (UTC).

Die Auswahl für 2026-12-10 (UTC) läuft. 6 von 10 Konten bereits bestätigt.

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
