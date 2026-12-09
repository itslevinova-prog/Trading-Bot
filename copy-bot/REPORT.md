# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 19:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’680,32 USDT wert (6,80 %, Kursstand 09.12.2026 19:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’965,68 USDT | -0,34 % | -7,15 Pp. | 92 | 146,76 USDT | 0,97× |
| a | normal | 9’581,60 USDT | -4,18 % | -10,99 Pp. | 44 | 140,61 USDT | -1,66× |
| a | aggressiv | 9’616,28 USDT | -3,84 % | -10,64 Pp. | 29 | 166,97 USDT | -1,22× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,02 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,24 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -7,55 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’906,38 USDT | -0,94 % | -3,67 Pp. | 37 | 42,75 USDT | -1,65× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’882,32 USDT | -1,18 % | -3,91 Pp. | 32 | 53,54 USDT | -1,25× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’723,37 USDT | -2,77 % | -5,50 Pp. | 25 | 60,90 USDT | -2,71× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’985,61 USDT | -0,14 % | -2,88 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’971,22 USDT | -0,29 % | -3,02 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’942,44 USDT | -0,58 % | -3,31 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 130,92500000 USDT (09.12.2026 19:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 131,03000000 USDT (09.12.2026 19:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09890000 USDT (09.12.2026 19:16 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,46000000 USDT (09.12.2026 19:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 248,79500000 USDT (09.12.2026 19:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,35000000 USDT (09.12.2026 19:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 96,54450000 USDT (09.12.2026 19:16 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 567,48500000 USDT (09.12.2026 19:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,23900000 USDT (09.12.2026 19:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 92,04200000 USDT (09.12.2026 19:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 131,03000000 USDT (09.12.2026 19:16 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 54,91835714 USDT, Menge 10,64304775. Letzter Kurs 51,42500000 USDT (09.12.2026 19:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 2,63446899. Letzter Kurs 350,52000000 USDT (09.12.2026 19:16 UTC).
- **MET (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15882857 USDT, Menge 5’984,40907879. Letzter Kurs 0,16670000 USDT (09.12.2026 19:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 457,69000000 USDT (09.12.2026 19:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 18:06 UTC, Stop 24,19771429 USDT, Menge 4,92611079. Letzter Kurs 25,36850000 USDT (09.12.2026 19:16 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 19:16 UTC, Stop 7,88247857 USDT, Menge 58,11160083. Letzter Kurs 7,41570000 USDT (09.12.2026 19:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 130,92500000 USDT (09.12.2026 19:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 131,03000000 USDT (09.12.2026 19:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09890000 USDT (09.12.2026 19:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 248,79500000 USDT (09.12.2026 19:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,35000000 USDT (09.12.2026 19:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 96,54450000 USDT (09.12.2026 19:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,23900000 USDT (09.12.2026 19:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 4,77182910. Letzter Kurs 350,52000000 USDT (09.12.2026 19:16 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 19:16 UTC, Stop 7,88247857 USDT, Menge 101,31877432. Letzter Kurs 7,41570000 USDT (09.12.2026 19:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 130,92500000 USDT (09.12.2026 19:16 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 349,88000000 USDT (09.12.2026 19:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 5,80805404. Letzter Kurs 350,52000000 USDT (09.12.2026 19:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 18:06 UTC, Stop 24,19771429 USDT, Menge 0,05325957. Letzter Kurs 25,36850000 USDT (09.12.2026 19:16 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 19:16 UTC, Stop 7,88247857 USDT, Menge 196,67461823. Letzter Kurs 7,41570000 USDT (09.12.2026 19:16 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,37470000 USDT (09.12.2026 19:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,79500000 USDT (09.12.2026 19:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,35000000 USDT (09.12.2026 19:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 96,54450000 USDT (09.12.2026 19:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 428,91500000 USDT (09.12.2026 19:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 48,57800000 USDT (09.12.2026 19:16 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 567,48500000 USDT (09.12.2026 19:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,23900000 USDT (09.12.2026 19:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 92,04200000 USDT (09.12.2026 19:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 33,91000000 USDT (09.12.2026 19:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 17,09650000 USDT (09.12.2026 19:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 131,03000000 USDT (09.12.2026 19:16 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 57,36600000 USDT (09.12.2026 19:16 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 5,35753455. Letzter Kurs 51,42500000 USDT (09.12.2026 19:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 1,33612002. Letzter Kurs 350,52000000 USDT (09.12.2026 19:16 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 3’044,11144282. Letzter Kurs 0,16670000 USDT (09.12.2026 19:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 457,69000000 USDT (09.12.2026 19:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,69270000 USDT (09.12.2026 19:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 18,77940826. Letzter Kurs 25,36850000 USDT (09.12.2026 19:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 251,54500000 USDT (09.12.2026 19:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08215000 USDT (09.12.2026 19:16 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:16 UTC, Stop 8,34925714 USDT, Menge 35,43086655. Letzter Kurs 7,41570000 USDT (09.12.2026 19:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 96,54450000 USDT (09.12.2026 19:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 428,91500000 USDT (09.12.2026 19:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 48,57800000 USDT (09.12.2026 19:16 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 567,48500000 USDT (09.12.2026 19:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,23900000 USDT (09.12.2026 19:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 92,04200000 USDT (09.12.2026 19:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 33,91000000 USDT (09.12.2026 19:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 131,03000000 USDT (09.12.2026 19:16 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 10,66937499. Letzter Kurs 51,42500000 USDT (09.12.2026 19:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 2,66049959. Letzter Kurs 350,52000000 USDT (09.12.2026 19:16 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 6’065,81471551. Letzter Kurs 0,16670000 USDT (09.12.2026 19:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 457,69000000 USDT (09.12.2026 19:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 37,45630787. Letzter Kurs 25,36850000 USDT (09.12.2026 19:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 251,54500000 USDT (09.12.2026 19:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08215000 USDT (09.12.2026 19:16 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:16 UTC, Stop 8,34925714 USDT, Menge 51,44615771. Letzter Kurs 7,41570000 USDT (09.12.2026 19:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 19:16 UTC, Stop 25’858,42857143 USDT, Menge 0,00000000. Letzter Kurs 26’575,00000000 USDT (09.12.2026 19:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,23900000 USDT (09.12.2026 19:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 92,04200000 USDT (09.12.2026 19:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 33,91000000 USDT (09.12.2026 19:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 17,09650000 USDT (09.12.2026 19:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 131,03000000 USDT (09.12.2026 19:16 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 21,07427689. Letzter Kurs 51,42500000 USDT (09.12.2026 19:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 5,25327851. Letzter Kurs 350,52000000 USDT (09.12.2026 19:16 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 9’612,97346914. Letzter Kurs 0,16670000 USDT (09.12.2026 19:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 18,45151022. Letzter Kurs 25,36850000 USDT (09.12.2026 19:16 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08215000 USDT (09.12.2026 19:16 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:16 UTC, Stop 8,34925714 USDT, Menge 87,82507895. Letzter Kurs 7,41570000 USDT (09.12.2026 19:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77100000 USDT (09.12.2026 19:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77100000 USDT (09.12.2026 19:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77100000 USDT (09.12.2026 19:16 UTC).

## Letzte 15 Trades

- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41570000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,88247857 USDT aus 3 × ATR (0,15559286), Menge 58,11160083, Einsatz 430,94 USDT, geplantes Verlustrisiko 27,93 USDT, Einstiegsgebühr 0,39 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41570000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,88247857 USDT aus 3 × ATR (0,15559286), Menge 101,31877432, Einsatz 751,35 USDT, geplantes Verlustrisiko 48,69 USDT, Einstiegsgebühr 0,68 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41570000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,88247857 USDT aus 3 × ATR (0,15559286), Menge 196,67461823, Einsatz 1’458,48 USDT, geplantes Verlustrisiko 94,51 USDT, Einstiegsgebühr 1,31 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41570000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,34925714 USDT aus 3 × ATR (0,15559286), Menge 35,43086655, Einsatz 262,74 USDT, geplantes Verlustrisiko 33,58 USDT, Einstiegsgebühr 0,24 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41570000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,34925714 USDT aus 3 × ATR (0,15559286), Menge 51,44615771, Einsatz 381,51 USDT, geplantes Verlustrisiko 48,76 USDT, Einstiegsgebühr 0,34 USDT.
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 26’575,00000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 25’858,42857143 USDT aus 3 × ATR (119,42857143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,41570000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,34925714 USDT aus 3 × ATR (0,15559286), Menge 87,82507895, Einsatz 651,28 USDT, geplantes Verlustrisiko 83,24 USDT, Einstiegsgebühr 0,59 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,17139286 USDT aus 3 × ATR (0,16428571), Menge 2,43195277, Einsatz 18,64 USDT, geplantes Verlustrisiko 1,23 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,45820000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,50 USDT, nach Gebühren -0,53 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xcbcfb5…53fc`). Beim Folgecheck: Binance-Kurs 0,04314000, Hyperliquid-Kurs 0,04311000 USDT. Stop 0,03718071 USDT aus 3 × ATR (0,00198643), Menge 8’221,08978337, Einsatz 354,66 USDT, geplantes Verlustrisiko 49,65 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04162000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -12,50 USDT, nach Gebühren -13,19 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 09.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xcbcfb5…53fc`). Beim Folgecheck: Binance-Kurs 0,04314000, Hyperliquid-Kurs 0,04311000 USDT. Stop 0,03718071 USDT aus 3 × ATR (0,00198643), Menge 15’822,97422363, Einsatz 682,60 USDT, geplantes Verlustrisiko 95,56 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04162000 USDT, Gebühr 0,66 USDT, Ergebnis vor Gebühren -24,05 USDT, nach Gebühren -25,39 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 09.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xcbcfb5…53fc`). Beim Folgecheck: Binance-Kurs 0,04314000, Hyperliquid-Kurs 0,04311000 USDT. Stop 0,03718071 USDT aus 3 × ATR (0,00198643), Menge 31’820,64626291, Einsatz 1’372,74 USDT, geplantes Verlustrisiko 192,18 USDT, Einstiegsgebühr 1,37 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04162000 USDT, Gebühr 1,32 USDT, Ergebnis vor Gebühren -48,37 USDT, nach Gebühren -51,06 USDT.
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 26’831,50000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27’529,64285714 USDT aus 3 × ATR (116,35714286), Menge 0,00227549, Einsatz 61,05 USDT, geplantes Verlustrisiko 1,70 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 26’609,50000000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,51 USDT, nach Gebühren 0,40 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,67853571 USDT aus 3 × ATR (0,16428571), Menge 0,87541628, Einsatz 6,71 USDT, geplantes Verlustrisiko 0,87 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,45820000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,18 USDT, nach Gebühren -0,19 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xcbcfb5…53fc`). Beim Folgecheck: Binance-Kurs 0,04314000, Hyperliquid-Kurs 0,04311000 USDT. Stop 0,03122143 USDT aus 3 × ATR (0,00198643), Menge 4’128,57596159, Einsatz 178,11 USDT, geplantes Verlustrisiko 49,51 USDT, Einstiegsgebühr 0,18 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04162000 USDT, Gebühr 0,17 USDT, Ergebnis vor Gebühren -6,28 USDT, nach Gebühren -6,63 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 16:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,66425000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 6,67853571 USDT aus 3 × ATR (0,16428571), Menge 1,16483817, Einsatz 8,93 USDT, geplantes Verlustrisiko 1,16 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,45820000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,24 USDT, nach Gebühren -0,26 USDT.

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
