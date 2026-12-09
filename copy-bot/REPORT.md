# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 20:41 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’656,44 USDT wert (6,56 %, Kursstand 09.12.2026 20:41 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’959,54 USDT | -0,40 % | -6,97 Pp. | 104 | 159,75 USDT | 0,37× |
| a | normal | 9’577,33 USDT | -4,23 % | -10,79 Pp. | 53 | 160,76 USDT | -2,00× |
| a | aggressiv | 9’685,92 USDT | -3,14 % | -9,71 Pp. | 37 | 184,94 USDT | -1,31× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -6,78 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,00 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -7,31 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’882,49 USDT | -1,18 % | -3,68 Pp. | 49 | 49,13 USDT | -2,07× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’887,15 USDT | -1,13 % | -3,63 Pp. | 45 | 65,32 USDT | -2,03× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’692,59 USDT | -3,07 % | -5,58 Pp. | 38 | 81,29 USDT | -3,33× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’992,44 USDT | -0,08 % | -2,58 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’984,87 USDT | -0,15 % | -2,66 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’969,75 USDT | -0,30 % | -2,81 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 129,97500000 USDT (09.12.2026 20:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 129,94500000 USDT (09.12.2026 20:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09720000 USDT (09.12.2026 20:41 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,30000000 USDT (09.12.2026 20:41 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,24000000 USDT (09.12.2026 20:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 96,85500000 USDT (09.12.2026 20:41 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 564,22000000 USDT (09.12.2026 20:41 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,19050000 USDT (09.12.2026 20:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 90,56300000 USDT (09.12.2026 20:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 129,94500000 USDT (09.12.2026 20:41 UTC).
- **MET (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15882857 USDT, Menge 5’984,40907879. Letzter Kurs 0,16600000 USDT (09.12.2026 20:41 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 452,03000000 USDT (09.12.2026 20:41 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 103,13110092. Letzter Kurs 7,60420000 USDT (09.12.2026 20:41 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 738,78000000 USDT (09.12.2026 20:41 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,24750000 USDT (09.12.2026 20:41 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 57,97850000 USDT, Menge 8,55221707. Letzter Kurs 52,70350000 USDT (09.12.2026 20:41 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:36 UTC, Stop 207,19857143 USDT, Menge 3,91794531. Letzter Kurs 210,43000000 USDT (09.12.2026 20:41 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:41 UTC, Stop 367,92285714 USDT, Menge 0,00813322. Letzter Kurs 347,52500000 USDT (09.12.2026 20:41 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 129,97500000 USDT (09.12.2026 20:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 129,94500000 USDT (09.12.2026 20:41 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09720000 USDT (09.12.2026 20:41 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,24000000 USDT (09.12.2026 20:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 96,85500000 USDT (09.12.2026 20:41 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,19050000 USDT (09.12.2026 20:41 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 178,77327068. Letzter Kurs 7,60420000 USDT (09.12.2026 20:41 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 738,78000000 USDT (09.12.2026 20:41 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,24750000 USDT (09.12.2026 20:41 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 57,97850000 USDT, Menge 8,51714875. Letzter Kurs 52,70350000 USDT (09.12.2026 20:41 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 20:36 UTC, Stop 207,19857143 USDT, Menge 7,56469846. Letzter Kurs 210,43000000 USDT (09.12.2026 20:41 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:41 UTC, Stop 367,92285714 USDT, Menge 0,00419427. Letzter Kurs 347,52500000 USDT (09.12.2026 20:41 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 129,97500000 USDT (09.12.2026 20:41 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 349,66000000 USDT (09.12.2026 20:41 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 358,19624341. Letzter Kurs 7,60420000 USDT (09.12.2026 20:41 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 738,78000000 USDT (09.12.2026 20:41 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 20:36 UTC, Stop 207,19857143 USDT, Menge 2,78862724. Letzter Kurs 210,43000000 USDT (09.12.2026 20:41 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,38905000 USDT (09.12.2026 20:41 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 245,94500000 USDT (09.12.2026 20:41 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,24000000 USDT (09.12.2026 20:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 96,85500000 USDT (09.12.2026 20:41 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 424,20000000 USDT (09.12.2026 20:41 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 48,41000000 USDT (09.12.2026 20:41 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 564,22000000 USDT (09.12.2026 20:41 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,19050000 USDT (09.12.2026 20:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 90,56300000 USDT (09.12.2026 20:41 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 16,58500000 USDT (09.12.2026 20:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 129,94500000 USDT (09.12.2026 20:41 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 57,15800000 USDT (09.12.2026 20:41 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 3’044,11144282. Letzter Kurs 0,16600000 USDT (09.12.2026 20:41 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 452,03000000 USDT (09.12.2026 20:41 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,76540000 USDT (09.12.2026 20:41 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 249,54000000 USDT (09.12.2026 20:41 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08745000 USDT (09.12.2026 20:41 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 52,20593185. Letzter Kurs 7,60420000 USDT (09.12.2026 20:41 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 738,78000000 USDT (09.12.2026 20:41 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:11 UTC, Stop 28,68492857 USDT, Menge 1,38857033. Letzter Kurs 33,13950000 USDT (09.12.2026 20:41 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,24750000 USDT (09.12.2026 20:41 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 63,04700000 USDT, Menge 0,11700046. Letzter Kurs 52,70350000 USDT (09.12.2026 20:41 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:36 UTC, Stop 204,22214286 USDT, Menge 1,98150278. Letzter Kurs 210,43000000 USDT (09.12.2026 20:41 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 96,85500000 USDT (09.12.2026 20:41 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 424,20000000 USDT (09.12.2026 20:41 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 48,41000000 USDT (09.12.2026 20:41 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 564,22000000 USDT (09.12.2026 20:41 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,19050000 USDT (09.12.2026 20:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 90,56300000 USDT (09.12.2026 20:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 129,94500000 USDT (09.12.2026 20:41 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 6’065,81471551. Letzter Kurs 0,16600000 USDT (09.12.2026 20:41 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 452,03000000 USDT (09.12.2026 20:41 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 249,54000000 USDT (09.12.2026 20:41 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08745000 USDT (09.12.2026 20:41 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 103,80020102. Letzter Kurs 7,60420000 USDT (09.12.2026 20:41 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 738,78000000 USDT (09.12.2026 20:41 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 20:11 UTC, Stop 28,68492857 USDT, Menge 0,79387596. Letzter Kurs 33,13950000 USDT (09.12.2026 20:41 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,24750000 USDT (09.12.2026 20:41 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 20:36 UTC, Stop 204,22214286 USDT, Menge 3,98658645. Letzter Kurs 210,43000000 USDT (09.12.2026 20:41 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,19050000 USDT (09.12.2026 20:41 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 90,56300000 USDT (09.12.2026 20:41 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 16,58500000 USDT (09.12.2026 20:41 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 129,94500000 USDT (09.12.2026 20:41 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 9’612,97346914. Letzter Kurs 0,16600000 USDT (09.12.2026 20:41 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08745000 USDT (09.12.2026 20:41 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 204,11579514. Letzter Kurs 7,60420000 USDT (09.12.2026 20:41 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 738,78000000 USDT (09.12.2026 20:41 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**. Einstieg 09.12.2026 20:11 UTC, Stop 28,68492857 USDT, Menge 3,00070442. Letzter Kurs 33,13950000 USDT (09.12.2026 20:41 UTC).
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 20:36 UTC, Stop 204,22214286 USDT, Menge 7,42867835. Letzter Kurs 210,43000000 USDT (09.12.2026 20:41 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,76400000 USDT (09.12.2026 20:41 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,76400000 USDT (09.12.2026 20:41 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,76400000 USDT (09.12.2026 20:41 UTC).

## Letzte 15 Trades

- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 26’575,00000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 25’858,42857143 USDT aus 3 × ATR (119,42857143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 09.12.2026 20:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 26’521,00000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 20:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 347,52500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 367,92285714 USDT aus 3 × ATR (6,79928571), Menge 0,00813322, Einsatz 2,83 USDT, geplantes Verlustrisiko 0,17 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 20:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 347,52500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 367,92285714 USDT aus 3 × ATR (6,79928571), Menge 0,00419427, Einsatz 1,46 USDT, geplantes Verlustrisiko 0,09 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 20:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 348,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 327,90214286 USDT aus 3 × ATR (6,79928571), Menge 2,37568850, Einsatz 827,45 USDT, geplantes Verlustrisiko 49,90 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 09.12.2026 20:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 348,29000000 USDT, Gebühr 0,74 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -1,51 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 20:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 348,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 327,90214286 USDT aus 3 × ATR (6,79928571), Menge 4,57546588, Einsatz 1’593,63 USDT, geplantes Verlustrisiko 96,11 USDT, Einstiegsgebühr 1,43 USDT.
  - Ausstieg 09.12.2026 20:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 348,29000000 USDT, Gebühr 1,43 USDT, Ergebnis vor Gebühren -0,05 USDT, nach Gebühren -2,91 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 20:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 348,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 327,90214286 USDT aus 3 × ATR (6,79928571), Menge 1,68582406, Einsatz 587,17 USDT, geplantes Verlustrisiko 35,41 USDT, Einstiegsgebühr 0,53 USDT.
  - Ausstieg 09.12.2026 20:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 348,29000000 USDT, Gebühr 0,53 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -1,07 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 20:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 348,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 307,50428571 USDT aus 3 × ATR (6,79928571), Menge 1,19511718, Einsatz 416,26 USDT, geplantes Verlustrisiko 49,46 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 09.12.2026 20:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 348,29000000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,76 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 20:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 348,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 307,50428571 USDT aus 3 × ATR (6,79928571), Menge 2,39540252, Einsatz 834,32 USDT, geplantes Verlustrisiko 99,14 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 09.12.2026 20:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 348,29000000 USDT, Gebühr 0,75 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -1,53 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 20:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 348,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 307,50428571 USDT aus 3 × ATR (6,79928571), Menge 4,49092690, Einsatz 1’564,19 USDT, geplantes Verlustrisiko 185,86 USDT, Einstiegsgebühr 1,41 USDT.
  - Ausstieg 09.12.2026 20:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 348,29000000 USDT, Gebühr 1,41 USDT, Ergebnis vor Gebühren -0,04 USDT, nach Gebühren -2,86 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 20:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 210,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 207,19857143 USDT aus 3 × ATR (0,99214286), Menge 3,91794531, Einsatz 823,45 USDT, geplantes Verlustrisiko 13,13 USDT, Einstiegsgebühr 0,74 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 20:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 210,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 207,19857143 USDT aus 3 × ATR (0,99214286), Menge 7,56469846, Einsatz 1’589,91 USDT, geplantes Verlustrisiko 25,36 USDT, Einstiegsgebühr 1,43 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 20:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 210,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 207,19857143 USDT aus 3 × ATR (0,99214286), Menge 2,78862724, Einsatz 586,10 USDT, geplantes Verlustrisiko 9,35 USDT, Einstiegsgebühr 0,53 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 20:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 210,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 204,22214286 USDT aus 3 × ATR (0,99214286), Menge 1,98150278, Einsatz 416,46 USDT, geplantes Verlustrisiko 12,53 USDT, Einstiegsgebühr 0,37 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 20:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 210,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 204,22214286 USDT aus 3 × ATR (0,99214286), Menge 3,98658645, Einsatz 837,88 USDT, geplantes Verlustrisiko 25,22 USDT, Einstiegsgebühr 0,75 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 20:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 210,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 204,22214286 USDT aus 3 × ATR (0,99214286), Menge 7,42867835, Einsatz 1’561,32 USDT, geplantes Verlustrisiko 46,99 USDT, Einstiegsgebühr 1,41 USDT.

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
