# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 17:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’879,19 USDT wert (8,79 %, Kursstand 09.12.2026 17:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’935,00 USDT | -0,65 % | -9,44 Pp. | 85 | 141,27 USDT | 0,88× |
| a | normal | 9’563,91 USDT | -4,36 % | -13,15 Pp. | 41 | 134,66 USDT | -1,95× |
| a | aggressiv | 9’597,40 USDT | -4,03 % | -12,82 Pp. | 26 | 157,66 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -9,01 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -9,23 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -9,54 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’905,38 USDT | -0,95 % | -5,59 Pp. | 28 | 35,84 USDT | -4,18× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’862,89 USDT | -1,37 % | -6,02 Pp. | 24 | 44,00 USDT | -4,13× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’740,17 USDT | -2,60 % | -7,25 Pp. | 18 | 51,60 USDT | -4,14× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’975,86 USDT | -0,24 % | -4,89 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’951,72 USDT | -0,48 % | -5,13 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’903,44 USDT | -0,97 % | -5,61 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,77000000 USDT (09.12.2026 17:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,74500000 USDT (09.12.2026 17:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10110000 USDT (09.12.2026 17:26 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 120,00500000 USDT (09.12.2026 17:26 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 250,51000000 USDT (09.12.2026 17:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,88000000 USDT (09.12.2026 17:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 96,12150000 USDT (09.12.2026 17:26 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 571,11000000 USDT (09.12.2026 17:26 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16670000 USDT (09.12.2026 17:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 52,59800000 USDT (09.12.2026 17:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 91,80500000 USDT (09.12.2026 17:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 132,74500000 USDT (09.12.2026 17:26 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 16:26 UTC, Stop 7,19622857 USDT, Menge 1,45129433. Letzter Kurs 6,60750000 USDT (09.12.2026 17:26 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 16:46 UTC, Stop 475,34142857 USDT, Menge 1,97058299. Letzter Kurs 458,65500000 USDT (09.12.2026 17:26 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 7,17139286 USDT, Menge 2,43195277. Letzter Kurs 7,66385000 USDT (09.12.2026 17:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 17:21 UTC, Stop 26,87685714 USDT, Menge 4,77832336. Letzter Kurs 25,64200000 USDT (09.12.2026 17:26 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 54,91835714 USDT, Menge 10,64304775. Letzter Kurs 50,34550000 USDT (09.12.2026 17:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,77000000 USDT (09.12.2026 17:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,74500000 USDT (09.12.2026 17:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10110000 USDT (09.12.2026 17:26 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 250,51000000 USDT (09.12.2026 17:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,88000000 USDT (09.12.2026 17:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 96,12150000 USDT (09.12.2026 17:26 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16670000 USDT (09.12.2026 17:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 52,59800000 USDT (09.12.2026 17:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,77000000 USDT (09.12.2026 17:26 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16670000 USDT (09.12.2026 17:26 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 350,66000000 USDT (09.12.2026 17:26 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,37745000 USDT (09.12.2026 17:26 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 250,51000000 USDT (09.12.2026 17:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,88000000 USDT (09.12.2026 17:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 96,12150000 USDT (09.12.2026 17:26 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 433,76500000 USDT (09.12.2026 17:26 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,26800000 USDT (09.12.2026 17:26 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 571,11000000 USDT (09.12.2026 17:26 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16670000 USDT (09.12.2026 17:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 52,59800000 USDT (09.12.2026 17:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 91,80500000 USDT (09.12.2026 17:26 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 254,63500000 USDT (09.12.2026 17:26 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’743,50000000 USDT (09.12.2026 17:26 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 34,59250000 USDT (09.12.2026 17:26 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 17,01600000 USDT (09.12.2026 17:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 132,74500000 USDT (09.12.2026 17:26 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 57,30100000 USDT (09.12.2026 17:26 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:26 UTC, Stop 7,60525714 USDT, Menge 55,17803440. Letzter Kurs 6,60750000 USDT (09.12.2026 17:26 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:46 UTC, Stop 489,86785714 USDT, Menge 1,64044319. Letzter Kurs 458,65500000 USDT (09.12.2026 17:26 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 0,87541628. Letzter Kurs 7,66385000 USDT (09.12.2026 17:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 17:21 UTC, Stop 28,10621429 USDT, Menge 9,81049877. Letzter Kurs 25,64200000 USDT (09.12.2026 17:26 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 5,35753455. Letzter Kurs 50,34550000 USDT (09.12.2026 17:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 96,12150000 USDT (09.12.2026 17:26 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 433,76500000 USDT (09.12.2026 17:26 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,26800000 USDT (09.12.2026 17:26 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 571,11000000 USDT (09.12.2026 17:26 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16670000 USDT (09.12.2026 17:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 52,59800000 USDT (09.12.2026 17:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 91,80500000 USDT (09.12.2026 17:26 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 254,63500000 USDT (09.12.2026 17:26 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 34,59250000 USDT (09.12.2026 17:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 132,74500000 USDT (09.12.2026 17:26 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 16:26 UTC, Stop 7,60525714 USDT, Menge 35,86387720. Letzter Kurs 6,60750000 USDT (09.12.2026 17:26 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 16:46 UTC, Stop 489,86785714 USDT, Menge 1,23928383. Letzter Kurs 458,65500000 USDT (09.12.2026 17:26 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,16483817. Letzter Kurs 7,66385000 USDT (09.12.2026 17:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 17:21 UTC, Stop 28,10621429 USDT, Menge 4,53580661. Letzter Kurs 25,64200000 USDT (09.12.2026 17:26 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 10,66937499. Letzter Kurs 50,34550000 USDT (09.12.2026 17:26 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16670000 USDT (09.12.2026 17:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 52,59800000 USDT (09.12.2026 17:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 91,80500000 USDT (09.12.2026 17:26 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 254,63500000 USDT (09.12.2026 17:26 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 34,59250000 USDT (09.12.2026 17:26 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 17,01600000 USDT (09.12.2026 17:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 132,74500000 USDT (09.12.2026 17:26 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:26 UTC, Stop 7,60525714 USDT, Menge 6,63675317. Letzter Kurs 6,60750000 USDT (09.12.2026 17:26 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:46 UTC, Stop 489,86785714 USDT, Menge 2,32107108. Letzter Kurs 458,65500000 USDT (09.12.2026 17:26 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,19676820. Letzter Kurs 7,66385000 USDT (09.12.2026 17:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 17:21 UTC, Stop 28,10621429 USDT, Menge 9,60436564. Letzter Kurs 25,64200000 USDT (09.12.2026 17:26 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 21,07427689. Letzter Kurs 50,34550000 USDT (09.12.2026 17:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78100000 USDT (09.12.2026 17:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78100000 USDT (09.12.2026 17:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78100000 USDT (09.12.2026 17:26 UTC).

## Letzte 15 Trades

- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 17:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 356,55500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 374,78214286 USDT aus 3 × ATR (6,07571429), Menge 2,63245550, Einsatz 938,62 USDT, geplantes Verlustrisiko 49,71 USDT, Einstiegsgebühr 0,84 USDT.
  - Ausstieg 09.12.2026 17:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 354,94500000 USDT, Gebühr 0,84 USDT, Ergebnis vor Gebühren 4,24 USDT, nach Gebühren 2,55 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 17:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 356,55500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 393,00928571 USDT aus 3 × ATR (6,07571429), Menge 1,33113689, Einsatz 474,62 USDT, geplantes Verlustrisiko 49,42 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 09.12.2026 17:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 354,94500000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren 2,14 USDT, nach Gebühren 1,29 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 17:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 356,55500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 393,00928571 USDT aus 3 × ATR (6,07571429), Menge 2,65287341, Einsatz 945,90 USDT, geplantes Verlustrisiko 98,50 USDT, Einstiegsgebühr 0,85 USDT.
  - Ausstieg 09.12.2026 17:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 354,94500000 USDT, Gebühr 0,85 USDT, Ergebnis vor Gebühren 4,27 USDT, nach Gebühren 2,57 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 17:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 356,55500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 393,00928571 USDT aus 3 × ATR (6,07571429), Menge 5,24372576, Einsatz 1’869,68 USDT, geplantes Verlustrisiko 194,69 USDT, Einstiegsgebühr 1,68 USDT.
  - Ausstieg 09.12.2026 17:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 354,94500000 USDT, Gebühr 1,68 USDT, Ergebnis vor Gebühren 8,44 USDT, nach Gebühren 5,08 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,34550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 54,91835714 USDT aus 3 × ATR (1,52428571), Menge 10,64304775, Einsatz 535,83 USDT, geplantes Verlustrisiko 49,68 USDT, Einstiegsgebühr 0,48 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,34550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59,49121429 USDT aus 3 × ATR (1,52428571), Menge 5,35753455, Einsatz 269,73 USDT, geplantes Verlustrisiko 49,53 USDT, Einstiegsgebühr 0,24 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,34550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59,49121429 USDT aus 3 × ATR (1,52428571), Menge 10,66937499, Einsatz 537,16 USDT, geplantes Verlustrisiko 98,63 USDT, Einstiegsgebühr 0,48 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 17:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,34550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59,49121429 USDT aus 3 × ATR (1,52428571), Menge 21,07427689, Einsatz 1’061,00 USDT, geplantes Verlustrisiko 194,82 USDT, Einstiegsgebühr 0,95 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 26,87685714 USDT aus 3 × ATR (0,40978571), Menge 4,77832336, Einsatz 122,55 USDT, geplantes Verlustrisiko 6,10 USDT, Einstiegsgebühr 0,11 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 28,10621429 USDT aus 3 × ATR (0,40978571), Menge 9,81049877, Einsatz 251,61 USDT, geplantes Verlustrisiko 24,60 USDT, Einstiegsgebühr 0,23 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 28,10621429 USDT aus 3 × ATR (0,40978571), Menge 4,53580661, Einsatz 116,33 USDT, geplantes Verlustrisiko 11,37 USDT, Einstiegsgebühr 0,10 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 28,10621429 USDT aus 3 × ATR (0,40978571), Menge 9,60436564, Einsatz 246,33 USDT, geplantes Verlustrisiko 24,08 USDT, Einstiegsgebühr 0,22 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 16:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 49,82450000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 54,57178571 USDT aus 3 × ATR (1,58242857), Menge 0,09673238, Einsatz 4,82 USDT, geplantes Verlustrisiko 0,47 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 50,58050000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,07 USDT, nach Gebühren -0,08 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,47850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 24,24914286 USDT aus 3 × ATR (0,40978571), Menge 4,27072392, Einsatz 108,81 USDT, geplantes Verlustrisiko 5,44 USDT, Einstiegsgebühr 0,10 USDT.
  - Ausstieg 09.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,56250000 USDT, Gebühr 0,10 USDT, Ergebnis vor Gebühren 0,36 USDT, nach Gebühren 0,16 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 49,82450000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59,31907143 USDT aus 3 × ATR (1,58242857), Menge 4,21277324, Einsatz 209,90 USDT, geplantes Verlustrisiko 40,41 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 09.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 50,58050000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren -3,18 USDT, nach Gebühren -3,57 USDT.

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
