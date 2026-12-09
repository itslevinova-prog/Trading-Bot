# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 16:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’894,67 USDT wert (8,95 %, Kursstand 09.12.2026 16:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’919,88 USDT | -0,80 % | -9,75 Pp. | 81 | 137,87 USDT | 0,94× |
| a | normal | 9’556,72 USDT | -4,43 % | -13,38 Pp. | 41 | 134,66 USDT | -1,95× |
| a | aggressiv | 9’574,70 USDT | -4,25 % | -13,20 Pp. | 26 | 157,66 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -9,16 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -9,38 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -9,70 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’877,77 USDT | -1,22 % | -6,02 Pp. | 24 | 33,79 USDT | -4,34× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’828,87 USDT | -1,71 % | -6,51 Pp. | 20 | 40,61 USDT | -4,46× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’717,84 USDT | -2,82 % | -7,62 Pp. | 14 | 44,86 USDT | -4,75× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’971,96 USDT | -0,28 % | -5,08 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’943,92 USDT | -0,56 % | -5,36 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’887,84 USDT | -1,12 % | -5,92 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,73000000 USDT (09.12.2026 16:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,76500000 USDT (09.12.2026 16:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10320000 USDT (09.12.2026 16:51 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,31500000 USDT (09.12.2026 16:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 250,63500000 USDT (09.12.2026 16:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,22000000 USDT (09.12.2026 16:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 96,57550000 USDT (09.12.2026 16:51 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 571,78500000 USDT (09.12.2026 16:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16790000 USDT (09.12.2026 16:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 53,03750000 USDT (09.12.2026 16:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 92,50600000 USDT (09.12.2026 16:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 343,62428571 USDT, Menge 2,84984789. Letzter Kurs 357,62500000 USDT (09.12.2026 16:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 132,76500000 USDT (09.12.2026 16:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 16:26 UTC, Stop 7,19622857 USDT, Menge 1,45129433. Letzter Kurs 6,63860000 USDT (09.12.2026 16:51 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 16:31 UTC, Stop 54,57178571 USDT, Menge 0,09673238. Letzter Kurs 50,14150000 USDT (09.12.2026 16:51 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 16:46 UTC, Stop 475,34142857 USDT, Menge 1,97058299. Letzter Kurs 459,16000000 USDT (09.12.2026 16:51 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 7,17139286 USDT, Menge 2,43195277. Letzter Kurs 7,66425000 USDT (09.12.2026 16:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,73000000 USDT (09.12.2026 16:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,76500000 USDT (09.12.2026 16:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10320000 USDT (09.12.2026 16:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 250,63500000 USDT (09.12.2026 16:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,22000000 USDT (09.12.2026 16:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 96,57550000 USDT (09.12.2026 16:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16790000 USDT (09.12.2026 16:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 53,03750000 USDT (09.12.2026 16:51 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,73000000 USDT (09.12.2026 16:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16790000 USDT (09.12.2026 16:51 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 352,96500000 USDT (09.12.2026 16:51 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,34430000 USDT (09.12.2026 16:51 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 250,63500000 USDT (09.12.2026 16:51 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,22000000 USDT (09.12.2026 16:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 96,57550000 USDT (09.12.2026 16:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 434,81500000 USDT (09.12.2026 16:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,74200000 USDT (09.12.2026 16:51 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 571,78500000 USDT (09.12.2026 16:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16790000 USDT (09.12.2026 16:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 53,03750000 USDT (09.12.2026 16:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 92,50600000 USDT (09.12.2026 16:51 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 258,49500000 USDT (09.12.2026 16:51 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’760,50000000 USDT (09.12.2026 16:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 1,44479849. Letzter Kurs 357,62500000 USDT (09.12.2026 16:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 34,66400000 USDT (09.12.2026 16:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 17,27750000 USDT (09.12.2026 16:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 132,76500000 USDT (09.12.2026 16:51 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 57,56700000 USDT (09.12.2026 16:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:26 UTC, Stop 7,60525714 USDT, Menge 55,17803440. Letzter Kurs 6,63860000 USDT (09.12.2026 16:51 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:31 UTC, Stop 59,31907143 USDT, Menge 4,21277324. Letzter Kurs 50,14150000 USDT (09.12.2026 16:51 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:46 UTC, Stop 489,86785714 USDT, Menge 1,64044319. Letzter Kurs 459,16000000 USDT (09.12.2026 16:51 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 0,87541628. Letzter Kurs 7,66425000 USDT (09.12.2026 16:51 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 96,57550000 USDT (09.12.2026 16:51 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 434,81500000 USDT (09.12.2026 16:51 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,74200000 USDT (09.12.2026 16:51 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 571,78500000 USDT (09.12.2026 16:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16790000 USDT (09.12.2026 16:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 53,03750000 USDT (09.12.2026 16:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 92,50600000 USDT (09.12.2026 16:51 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 258,49500000 USDT (09.12.2026 16:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 2,87744256. Letzter Kurs 357,62500000 USDT (09.12.2026 16:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 34,66400000 USDT (09.12.2026 16:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 132,76500000 USDT (09.12.2026 16:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 16:26 UTC, Stop 7,60525714 USDT, Menge 35,86387720. Letzter Kurs 6,63860000 USDT (09.12.2026 16:51 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 16:31 UTC, Stop 59,31907143 USDT, Menge 0,38013414. Letzter Kurs 50,14150000 USDT (09.12.2026 16:51 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 16:46 UTC, Stop 489,86785714 USDT, Menge 1,23928383. Letzter Kurs 459,16000000 USDT (09.12.2026 16:51 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,16483817. Letzter Kurs 7,66425000 USDT (09.12.2026 16:51 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16790000 USDT (09.12.2026 16:51 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 53,03750000 USDT (09.12.2026 16:51 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 92,50600000 USDT (09.12.2026 16:51 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 258,49500000 USDT (09.12.2026 16:51 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 5,70521585. Letzter Kurs 357,62500000 USDT (09.12.2026 16:51 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 34,66400000 USDT (09.12.2026 16:51 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 17,27750000 USDT (09.12.2026 16:51 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 132,76500000 USDT (09.12.2026 16:51 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:26 UTC, Stop 7,60525714 USDT, Menge 6,63675317. Letzter Kurs 6,63860000 USDT (09.12.2026 16:51 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:31 UTC, Stop 59,31907143 USDT, Menge 0,01569081. Letzter Kurs 50,14150000 USDT (09.12.2026 16:51 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:46 UTC, Stop 489,86785714 USDT, Menge 2,32107108. Letzter Kurs 459,16000000 USDT (09.12.2026 16:51 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,19676820. Letzter Kurs 7,66425000 USDT (09.12.2026 16:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78500000 USDT (09.12.2026 16:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78500000 USDT (09.12.2026 16:51 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78500000 USDT (09.12.2026 16:51 UTC).

## Letzte 15 Trades

- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,17139286 USDT aus 3 × ATR (0,16428571), Menge 2,43195277, Einsatz 18,64 USDT, geplantes Verlustrisiko 1,23 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,67853571 USDT aus 3 × ATR (0,16428571), Menge 0,87541628, Einsatz 6,71 USDT, geplantes Verlustrisiko 0,87 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,67853571 USDT aus 3 × ATR (0,16428571), Menge 1,16483817, Einsatz 8,93 USDT, geplantes Verlustrisiko 1,16 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,67853571 USDT aus 3 × ATR (0,16428571), Menge 1,19676820, Einsatz 9,17 USDT, geplantes Verlustrisiko 1,20 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 16:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,68680000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,17965714 USDT aus 3 × ATR (0,16428571), Menge 97,78736498, Einsatz 751,67 USDT, geplantes Verlustrisiko 49,59 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 09.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,69245000 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren -0,55 USDT, nach Gebühren -1,91 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,68680000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,67251429 USDT aus 3 × ATR (0,16428571), Menge 49,38510470, Einsatz 379,61 USDT, geplantes Verlustrisiko 49,41 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 09.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,69245000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -0,28 USDT, nach Gebühren -0,96 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 16:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,68680000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,67251429 USDT aus 3 × ATR (0,16428571), Menge 74,76643320, Einsatz 574,71 USDT, geplantes Verlustrisiko 74,80 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 09.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,69245000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren -0,42 USDT, nach Gebühren -1,46 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 16:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,68680000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,67251429 USDT aus 3 × ATR (0,16428571), Menge 140,42459878, Einsatz 1’079,42 USDT, geplantes Verlustrisiko 140,49 USDT, Einstiegsgebühr 0,97 USDT.
  - Ausstieg 09.12.2026 16:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,69245000 USDT, Gebühr 0,97 USDT, Ergebnis vor Gebühren -0,79 USDT, nach Gebühren -2,74 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 475,34142857 USDT aus 3 × ATR (4,84214286), Menge 1,97058299, Einsatz 908,07 USDT, geplantes Verlustrisiko 30,29 USDT, Einstiegsgebühr 0,82 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,86785714 USDT aus 3 × ATR (4,84214286), Menge 1,64044319, Einsatz 755,94 USDT, geplantes Verlustrisiko 49,06 USDT, Einstiegsgebühr 0,68 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,86785714 USDT aus 3 × ATR (4,84214286), Menge 1,23928383, Einsatz 571,08 USDT, geplantes Verlustrisiko 37,07 USDT, Einstiegsgebühr 0,51 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,86785714 USDT aus 3 × ATR (4,84214286), Menge 2,32107108, Einsatz 1’069,58 USDT, geplantes Verlustrisiko 69,42 USDT, Einstiegsgebühr 0,96 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 458,70500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 444,17857143 USDT aus 3 × ATR (4,84214286), Menge 2,01551064, Einsatz 924,52 USDT, geplantes Verlustrisiko 30,92 USDT, Einstiegsgebühr 0,83 USDT.
  - Ausstieg 09.12.2026 16:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 460,60000000 USDT, Gebühr 0,84 USDT, Ergebnis vor Gebühren 3,82 USDT, nach Gebühren 2,15 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 458,70500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 429,65214286 USDT aus 3 × ATR (4,84214286), Menge 1,65241741, Einsatz 757,97 USDT, geplantes Verlustrisiko 49,33 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 09.12.2026 16:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 460,60000000 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren 3,13 USDT, nach Gebühren 1,76 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 16:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 458,70500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 429,65214286 USDT aus 3 × ATR (4,84214286), Menge 1,25494957, Einsatz 575,65 USDT, geplantes Verlustrisiko 37,46 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 09.12.2026 16:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 460,60000000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren 2,38 USDT, nach Gebühren 1,34 USDT.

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
