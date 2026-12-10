# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 00:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’727,38 USDT wert (7,27 %, Kursstand 10.12.2026 00:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’774,22 USDT | -2,26 % | -9,53 Pp. | 135 | 187,11 USDT | -0,62× |
| a | normal | 9’326,76 USDT | -6,73 % | -14,01 Pp. | 74 | 183,80 USDT | -2,88× |
| a | aggressiv | 9’181,13 USDT | -8,19 % | -15,46 Pp. | 51 | 211,87 USDT | -3,04× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,49 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,71 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,02 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’878,98 USDT | -1,21 % | -4,40 Pp. | 79 | 61,37 USDT | -2,52× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’819,71 USDT | -1,80 % | -4,99 Pp. | 64 | 82,71 USDT | -3,04× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’637,30 USDT | -3,63 % | -6,81 Pp. | 54 | 104,59 USDT | -2,70× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’978,79 USDT | -0,21 % | -3,40 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’957,57 USDT | -0,42 % | -3,61 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’915,14 USDT | -0,85 % | -4,04 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09990000 USDT (10.12.2026 00:36 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,64500000 USDT (10.12.2026 00:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,81000000 USDT (10.12.2026 00:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 101,94500000 USDT (10.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,82600000 USDT (10.12.2026 00:36 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 793,90000000 USDT (10.12.2026 00:36 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,28150000 USDT (10.12.2026 00:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 454,33000000 USDT (10.12.2026 00:36 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 358,52500000 USDT (10.12.2026 00:36 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 135,87500000 USDT (10.12.2026 00:36 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 350,93000000 USDT (10.12.2026 00:36 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 326,59000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,32375582. Letzter Kurs 46,83200000 USDT (10.12.2026 00:36 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,01852405. Letzter Kurs 60’216,50000000 USDT (10.12.2026 00:36 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,12459286 USDT, Menge 2’011,68416607. Letzter Kurs 0,13240000 USDT (10.12.2026 00:36 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 156,29580461. Letzter Kurs 0,04894000 USDT (10.12.2026 00:36 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 111,17728571 USDT, Menge 5,39410741. Letzter Kurs 102,06000000 USDT (10.12.2026 00:36 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 23:46 UTC, Stop 40,19914286 USDT, Menge 7,71113903. Letzter Kurs 42,14250000 USDT (10.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 00:06 UTC, Stop 26’342,71428571 USDT, Menge 0,01331164. Letzter Kurs 26’910,50000000 USDT (10.12.2026 00:36 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 00:11 UTC, Stop 217,58642857 USDT, Menge 0,04104006. Letzter Kurs 212,09000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 00:16 UTC, Stop 32,54942857 USDT, Menge 0,13231897. Letzter Kurs 37,01950000 USDT (10.12.2026 00:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09990000 USDT (10.12.2026 00:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,81000000 USDT (10.12.2026 00:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 101,94500000 USDT (10.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,82600000 USDT (10.12.2026 00:36 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 793,90000000 USDT (10.12.2026 00:36 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,28150000 USDT (10.12.2026 00:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 454,33000000 USDT (10.12.2026 00:36 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 358,52500000 USDT (10.12.2026 00:36 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 135,87500000 USDT (10.12.2026 00:36 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 326,59000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,45030112. Letzter Kurs 46,83200000 USDT (10.12.2026 00:36 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00875508. Letzter Kurs 60’216,50000000 USDT (10.12.2026 00:36 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 96,01800851. Letzter Kurs 0,04894000 USDT (10.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 00:06 UTC, Stop 26’342,71428571 USDT, Menge 0,02580189. Letzter Kurs 26’910,50000000 USDT (10.12.2026 00:36 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 00:11 UTC, Stop 217,58642857 USDT, Menge 0,02991688. Letzter Kurs 212,09000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 00:16 UTC, Stop 32,54942857 USDT, Menge 0,22334720. Letzter Kurs 37,01950000 USDT (10.12.2026 00:36 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 793,90000000 USDT (10.12.2026 00:36 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 135,87500000 USDT (10.12.2026 00:36 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 326,59000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 45,06835714 USDT, Menge 0,57584006. Letzter Kurs 46,83200000 USDT (10.12.2026 00:36 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 59’298,07142857 USDT, Menge 0,00621782. Letzter Kurs 60’216,50000000 USDT (10.12.2026 00:36 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04681500 USDT, Menge 164,71500026. Letzter Kurs 0,04894000 USDT (10.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 00:06 UTC, Stop 26’342,71428571 USDT, Menge 0,05192729. Letzter Kurs 26’910,50000000 USDT (10.12.2026 00:36 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 00:11 UTC, Stop 217,58642857 USDT, Menge 0,03607726. Letzter Kurs 212,09000000 USDT (10.12.2026 00:36 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,36635000 USDT (10.12.2026 00:36 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 247,82000000 USDT (10.12.2026 00:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,81000000 USDT (10.12.2026 00:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 101,94500000 USDT (10.12.2026 00:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,53500000 USDT (10.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,82600000 USDT (10.12.2026 00:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 94,85400000 USDT (10.12.2026 00:36 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,12450000 USDT (10.12.2026 00:36 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 249,63500000 USDT (10.12.2026 00:36 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 793,90000000 USDT (10.12.2026 00:36 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,28150000 USDT (10.12.2026 00:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 454,33000000 USDT (10.12.2026 00:36 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 135,80500000 USDT (10.12.2026 00:36 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 358,52500000 USDT (10.12.2026 00:36 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 350,93000000 USDT (10.12.2026 00:36 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 326,59000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 46,83200000 USDT (10.12.2026 00:36 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 60’216,50000000 USDT (10.12.2026 00:36 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,11698571 USDT, Menge 3’192,67106243. Letzter Kurs 0,13240000 USDT (10.12.2026 00:36 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:21 UTC, Stop 0,15351429 USDT, Menge 2’258,38636940. Letzter Kurs 0,17210000 USDT (10.12.2026 00:36 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 190,61594420. Letzter Kurs 0,04894000 USDT (10.12.2026 00:36 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 2,75018784. Letzter Kurs 102,06000000 USDT (10.12.2026 00:36 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 5,37489547. Letzter Kurs 42,14250000 USDT (10.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 00:06 UTC, Stop 25’700,92857143 USDT, Menge 0,00963674. Letzter Kurs 26’910,50000000 USDT (10.12.2026 00:36 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 00:11 UTC, Stop 222,12285714 USDT, Menge 0,04557204. Letzter Kurs 212,09000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,09470569. Letzter Kurs 37,01950000 USDT (10.12.2026 00:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 101,94500000 USDT (10.12.2026 00:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,53500000 USDT (10.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,82600000 USDT (10.12.2026 00:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 94,85400000 USDT (10.12.2026 00:36 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 249,63500000 USDT (10.12.2026 00:36 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 793,90000000 USDT (10.12.2026 00:36 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,28150000 USDT (10.12.2026 00:36 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 326,59000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 46,83200000 USDT (10.12.2026 00:36 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 60’216,50000000 USDT (10.12.2026 00:36 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:21 UTC, Stop 0,11698571 USDT, Menge 1’718,69823918. Letzter Kurs 0,13240000 USDT (10.12.2026 00:36 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:26 UTC, Stop 45’421,74714286 USDT, Menge 0,00000993. Letzter Kurs 50’090,26000000 USDT (10.12.2026 00:36 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 338,27077180. Letzter Kurs 0,04894000 USDT (10.12.2026 00:36 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 5,46837562. Letzter Kurs 102,06000000 USDT (10.12.2026 00:36 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 8,51191075. Letzter Kurs 42,14250000 USDT (10.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 00:06 UTC, Stop 25’700,92857143 USDT, Menge 0,01448996. Letzter Kurs 26’910,50000000 USDT (10.12.2026 00:36 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 00:11 UTC, Stop 222,12285714 USDT, Menge 0,06682233. Letzter Kurs 212,09000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,14805486. Letzter Kurs 37,01950000 USDT (10.12.2026 00:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,82600000 USDT (10.12.2026 00:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 94,85400000 USDT (10.12.2026 00:36 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 793,90000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 46,83200000 USDT (10.12.2026 00:36 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 60’216,50000000 USDT (10.12.2026 00:36 UTC).
- **DOGE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 23:31 UTC, Stop 0,04437000 USDT, Menge 472,87780363. Letzter Kurs 0,04894000 USDT (10.12.2026 00:36 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 10,73370899. Letzter Kurs 102,06000000 USDT (10.12.2026 00:36 UTC).
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**. Einstieg 09.12.2026 23:46 UTC, Stop 38,06678571 USDT, Menge 16,95158847. Letzter Kurs 42,14250000 USDT (10.12.2026 00:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 00:06 UTC, Stop 25’700,92857143 USDT, Menge 0,01917244. Letzter Kurs 26’910,50000000 USDT (10.12.2026 00:36 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 00:11 UTC, Stop 222,12285714 USDT, Menge 0,12526397. Letzter Kurs 212,09000000 USDT (10.12.2026 00:36 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,53090449. Letzter Kurs 37,01950000 USDT (10.12.2026 00:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77800000 USDT (10.12.2026 00:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77800000 USDT (10.12.2026 00:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77800000 USDT (10.12.2026 00:36 UTC).

## Letzte 15 Trades

- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 00:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 143,96500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 150,40000000 USDT aus 3 × ATR (2,14500000), Menge 5,78882416, Einsatz 833,39 USDT, geplantes Verlustrisiko 38,78 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,78500000 USDT, Gebühr 0,75 USDT, Ergebnis vor Gebühren 1,04 USDT, nach Gebühren -0,46 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 00:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 143,96500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 150,40000000 USDT aus 3 × ATR (2,14500000), Menge 11,03782509, Einsatz 1’589,06 USDT, geplantes Verlustrisiko 73,95 USDT, Einstiegsgebühr 1,43 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,78500000 USDT, Gebühr 1,43 USDT, Ergebnis vor Gebühren 1,99 USDT, nach Gebühren -0,87 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 00:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 143,96500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 150,40000000 USDT aus 3 × ATR (2,14500000), Menge 4,08446270, Einsatz 588,02 USDT, geplantes Verlustrisiko 27,37 USDT, Einstiegsgebühr 0,53 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,78500000 USDT, Gebühr 0,53 USDT, Ergebnis vor Gebühren 0,74 USDT, nach Gebühren -0,32 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08985000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,09983571 USDT aus 3 × ATR (0,00166429), Menge 1,06898470, Einsatz 1,17 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,08835000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 00:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 143,96500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 156,83500000 USDT aus 3 × ATR (2,14500000), Menge 3,75676368, Einsatz 540,84 USDT, geplantes Verlustrisiko 49,37 USDT, Einstiegsgebühr 0,49 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,78500000 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren 0,68 USDT, nach Gebühren -0,30 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08985000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,09983571 USDT aus 3 × ATR (0,00166429), Menge 2,79522558, Einsatz 3,05 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,08835000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 00:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 143,96500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 156,83500000 USDT aus 3 × ATR (2,14500000), Menge 7,47314953, Einsatz 1’075,87 USDT, geplantes Verlustrisiko 98,20 USDT, Einstiegsgebühr 0,97 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,78500000 USDT, Gebühr 0,97 USDT, Ergebnis vor Gebühren 1,35 USDT, nach Gebühren -0,59 USDT.
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 1,08985000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 1,09983571 USDT aus 3 × ATR (0,00166429), Menge 10,87564109, Einsatz 11,85 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,08835000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren -0,01 USDT.
- **xyz:SMSN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 00:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 143,96500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 156,83500000 USDT aus 3 × ATR (2,14500000), Menge 14,69693503, Einsatz 2’115,84 USDT, geplantes Verlustrisiko 193,13 USDT, Einstiegsgebühr 1,90 USDT.
  - Ausstieg 10.12.2026 00:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 143,78500000 USDT, Gebühr 1,90 USDT, Ergebnis vor Gebühren 2,65 USDT, nach Gebühren -1,16 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 22:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 38,18750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 33,78650000 USDT aus 3 × ATR (1,46700000), Menge 10,98852448, Einsatz 419,62 USDT, geplantes Verlustrisiko 49,07 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 10.12.2026 00:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,09550000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren -12,00 USDT, nach Gebühren -12,74 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 22:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 38,18750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 33,78650000 USDT aus 3 × ATR (1,46700000), Menge 20,99128040, Einsatz 801,60 USDT, geplantes Verlustrisiko 93,74 USDT, Einstiegsgebühr 0,72 USDT.
  - Ausstieg 10.12.2026 00:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,09550000 USDT, Gebühr 0,70 USDT, Ergebnis vor Gebühren -22,92 USDT, nach Gebühren -24,34 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**
  - Einstieg 09.12.2026 22:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 38,18750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 33,78650000 USDT aus 3 × ATR (1,46700000), Menge 41,53164979, Einsatz 1’585,99 USDT, geplantes Verlustrisiko 185,47 USDT, Einstiegsgebühr 1,43 USDT.
  - Ausstieg 10.12.2026 00:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 37,09550000 USDT, Gebühr 1,39 USDT, Ergebnis vor Gebühren -45,35 USDT, nach Gebühren -48,17 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,54942857 USDT aus 3 × ATR (1,69185714), Menge 0,13231897, Einsatz 4,98 USDT, geplantes Verlustrisiko 0,68 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,54942857 USDT aus 3 × ATR (1,69185714), Menge 0,22334720, Einsatz 8,40 USDT, geplantes Verlustrisiko 1,15 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 00:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 37,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27,47385714 USDT aus 3 × ATR (1,69185714), Menge 0,09470569, Einsatz 3,56 USDT, geplantes Verlustrisiko 0,97 USDT, Einstiegsgebühr 0,00 USDT.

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
