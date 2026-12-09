# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 19:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’712,20 USDT wert (7,12 %, Kursstand 09.12.2026 19:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’924,98 USDT | -0,75 % | -7,87 Pp. | 99 | 153,01 USDT | 0,62× |
| a | normal | 9’568,02 USDT | -4,32 % | -11,44 Pp. | 49 | 149,24 USDT | -1,70× |
| a | aggressiv | 9’524,69 USDT | -4,75 % | -11,88 Pp. | 33 | 181,67 USDT | -1,32× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -7,34 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -7,56 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -7,87 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’902,23 USDT | -0,98 % | -4,02 Pp. | 43 | 46,05 USDT | -2,08× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’843,86 USDT | -1,56 % | -4,60 Pp. | 39 | 59,62 USDT | -1,96× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’677,91 USDT | -3,22 % | -6,26 Pp. | 32 | 72,67 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’980,74 USDT | -0,19 % | -3,23 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’961,47 USDT | -0,39 % | -3,43 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’922,94 USDT | -0,77 % | -3,81 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,12500000 USDT (09.12.2026 19:56 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,17500000 USDT (09.12.2026 19:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09930000 USDT (09.12.2026 19:56 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 120,49500000 USDT (09.12.2026 19:56 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 249,53500000 USDT (09.12.2026 19:56 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,74000000 USDT (09.12.2026 19:56 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 98,22500000 USDT (09.12.2026 19:56 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 578,23000000 USDT (09.12.2026 19:56 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,81600000 USDT (09.12.2026 19:56 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 93,26500000 USDT (09.12.2026 19:56 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 132,17500000 USDT (09.12.2026 19:56 UTC).
- **MET (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15882857 USDT, Menge 5’984,40907879. Letzter Kurs 0,16720000 USDT (09.12.2026 19:56 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 458,78500000 USDT (09.12.2026 19:56 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 18:06 UTC, Stop 24,19771429 USDT, Menge 4,92611079. Letzter Kurs 25,23850000 USDT (09.12.2026 19:56 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 19:51 UTC, Stop 372,41571429 USDT, Menge 1,78129084. Letzter Kurs 353,80000000 USDT (09.12.2026 19:56 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 103,13110092. Letzter Kurs 7,78850000 USDT (09.12.2026 19:56 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,12500000 USDT (09.12.2026 19:56 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,17500000 USDT (09.12.2026 19:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09930000 USDT (09.12.2026 19:56 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 249,53500000 USDT (09.12.2026 19:56 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,74000000 USDT (09.12.2026 19:56 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 98,22500000 USDT (09.12.2026 19:56 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,81600000 USDT (09.12.2026 19:56 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 19:51 UTC, Stop 372,41571429 USDT, Menge 2,78381662. Letzter Kurs 353,80000000 USDT (09.12.2026 19:56 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 178,77327068. Letzter Kurs 7,78850000 USDT (09.12.2026 19:56 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,12500000 USDT (09.12.2026 19:56 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 355,89000000 USDT (09.12.2026 19:56 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 18:06 UTC, Stop 24,19771429 USDT, Menge 0,05325957. Letzter Kurs 25,23850000 USDT (09.12.2026 19:56 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 19:51 UTC, Stop 372,41571429 USDT, Menge 1,61765031. Letzter Kurs 353,80000000 USDT (09.12.2026 19:56 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,25527857 USDT, Menge 358,19624341. Letzter Kurs 7,78850000 USDT (09.12.2026 19:56 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,38955000 USDT (09.12.2026 19:56 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,53500000 USDT (09.12.2026 19:56 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,74000000 USDT (09.12.2026 19:56 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 98,22500000 USDT (09.12.2026 19:56 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 434,65000000 USDT (09.12.2026 19:56 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,13100000 USDT (09.12.2026 19:56 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 578,23000000 USDT (09.12.2026 19:56 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,81600000 USDT (09.12.2026 19:56 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 93,26500000 USDT (09.12.2026 19:56 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 34,99050000 USDT (09.12.2026 19:56 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 17,55150000 USDT (09.12.2026 19:56 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 132,17500000 USDT (09.12.2026 19:56 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 58,89600000 USDT (09.12.2026 19:56 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 3’044,11144282. Letzter Kurs 0,16720000 USDT (09.12.2026 19:56 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 458,78500000 USDT (09.12.2026 19:56 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,85830000 USDT (09.12.2026 19:56 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 18,77940826. Letzter Kurs 25,23850000 USDT (09.12.2026 19:56 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 254,77500000 USDT (09.12.2026 19:56 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 54,82256547. Letzter Kurs 1,08950000 USDT (09.12.2026 19:56 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:51 UTC, Stop 392,61642857 USDT, Menge 1,05414743. Letzter Kurs 353,80000000 USDT (09.12.2026 19:56 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 52,20593185. Letzter Kurs 7,78850000 USDT (09.12.2026 19:56 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 98,22500000 USDT (09.12.2026 19:56 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 434,65000000 USDT (09.12.2026 19:56 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,13100000 USDT (09.12.2026 19:56 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 578,23000000 USDT (09.12.2026 19:56 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,81600000 USDT (09.12.2026 19:56 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 93,26500000 USDT (09.12.2026 19:56 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 34,99050000 USDT (09.12.2026 19:56 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 132,17500000 USDT (09.12.2026 19:56 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 6’065,81471551. Letzter Kurs 0,16720000 USDT (09.12.2026 19:56 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 458,78500000 USDT (09.12.2026 19:56 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 37,45630787. Letzter Kurs 25,23850000 USDT (09.12.2026 19:56 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 254,77500000 USDT (09.12.2026 19:56 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 13,11938391. Letzter Kurs 1,08950000 USDT (09.12.2026 19:56 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 19:16 UTC, Stop 25’858,42857143 USDT, Menge 0,00000000. Letzter Kurs 26’749,00000000 USDT (09.12.2026 19:56 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:51 UTC, Stop 392,61642857 USDT, Menge 1,69464554. Letzter Kurs 353,80000000 USDT (09.12.2026 19:56 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 103,80020102. Letzter Kurs 7,78850000 USDT (09.12.2026 19:56 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,81600000 USDT (09.12.2026 19:56 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 93,26500000 USDT (09.12.2026 19:56 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 34,99050000 USDT (09.12.2026 19:56 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 17,55150000 USDT (09.12.2026 19:56 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 132,17500000 USDT (09.12.2026 19:56 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 9’612,97346914. Letzter Kurs 0,16720000 USDT (09.12.2026 19:56 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 18,45151022. Letzter Kurs 25,23850000 USDT (09.12.2026 19:56 UTC).
- **xyz:EUR (Devisen, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:46 UTC, Stop 1,08102143 USDT, Menge 15,89513237. Letzter Kurs 1,08950000 USDT (09.12.2026 19:56 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:51 UTC, Stop 392,61642857 USDT, Menge 2,99509014. Letzter Kurs 353,80000000 USDT (09.12.2026 19:56 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 19:56 UTC, Stop 8,72205714 USDT, Menge 204,11579514. Letzter Kurs 7,78850000 USDT (09.12.2026 19:56 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77600000 USDT (09.12.2026 19:56 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77600000 USDT (09.12.2026 19:56 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77600000 USDT (09.12.2026 19:56 UTC).

## Letzte 15 Trades

- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 19:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,98750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 46,37542857 USDT aus 3 × ATR (1,53735714), Menge 10,00383644, Einsatz 510,07 USDT, geplantes Verlustrisiko 47,02 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49,63150000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren -13,57 USDT, nach Gebühren -14,47 USDT.
- **ZEC (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 19:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 737,96000000, Hyperliquid-Kurs 737,70500000 USDT. Stop 784,87785714 USDT aus 3 × ATR (15,63928571), Menge 1,02991748, Einsatz 760,04 USDT, geplantes Verlustrisiko 49,89 USDT, Einstiegsgebühr 0,76 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 747,58000000 USDT, Gebühr 0,77 USDT, Ergebnis vor Gebühren -9,91 USDT, nach Gebühren -11,44 USDT.
- **ZEC (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 19:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 737,96000000, Hyperliquid-Kurs 737,70500000 USDT. Stop 784,87785714 USDT aus 3 × ATR (15,63928571), Menge 1,98151010, Einsatz 1’462,28 USDT, geplantes Verlustrisiko 95,99 USDT, Einstiegsgebühr 1,46 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 747,58000000 USDT, Gebühr 1,48 USDT, Ergebnis vor Gebühren -19,06 USDT, nach Gebühren -22,01 USDT.
- **ZEC (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 09.12.2026 19:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 737,96000000, Hyperliquid-Kurs 737,70500000 USDT. Stop 784,87785714 USDT aus 3 × ATR (15,63928571), Menge 3,97210262, Einsatz 2’931,25 USDT, geplantes Verlustrisiko 192,41 USDT, Einstiegsgebühr 2,93 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 747,58000000 USDT, Gebühr 2,97 USDT, Ergebnis vor Gebühren -38,21 USDT, nach Gebühren -44,11 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 19:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,98750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 41,76335714 USDT aus 3 × ATR (1,53735714), Menge 4,71593671, Einsatz 240,45 USDT, geplantes Verlustrisiko 43,89 USDT, Einstiegsgebühr 0,22 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49,63150000 USDT, Gebühr 0,21 USDT, Ergebnis vor Gebühren -6,39 USDT, nach Gebühren -6,82 USDT.
- **ZEC (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 19:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 737,96000000, Hyperliquid-Kurs 737,70500000 USDT. Stop 831,79571429 USDT aus 3 × ATR (15,63928571), Menge 0,51941515, Einsatz 383,31 USDT, geplantes Verlustrisiko 49,56 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 747,58000000 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren -5,00 USDT, nach Gebühren -5,77 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 19:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,98750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 41,76335714 USDT aus 3 × ATR (1,53735714), Menge 9,52335536, Einsatz 485,57 USDT, geplantes Verlustrisiko 88,64 USDT, Einstiegsgebühr 0,44 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49,63150000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren -12,91 USDT, nach Gebühren -13,78 USDT.
- **ZEC (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 09.12.2026 19:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 737,96000000, Hyperliquid-Kurs 737,70500000 USDT. Stop 831,79571429 USDT aus 3 × ATR (15,63928571), Menge 1,03718388, Einsatz 765,40 USDT, geplantes Verlustrisiko 98,95 USDT, Einstiegsgebühr 0,77 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 747,58000000 USDT, Gebühr 0,78 USDT, Ergebnis vor Gebühren -9,98 USDT, nach Gebühren -11,52 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 19:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 50,98750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 41,76335714 USDT aus 3 × ATR (1,53735714), Menge 20,49382707, Einsatz 1’044,93 USDT, geplantes Verlustrisiko 190,75 USDT, Einstiegsgebühr 0,94 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 49,63150000 USDT, Gebühr 0,92 USDT, Ergebnis vor Gebühren -27,79 USDT, nach Gebühren -29,65 USDT.
- **ZEC (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 09.12.2026 19:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 737,96000000, Hyperliquid-Kurs 737,70500000 USDT. Stop 831,79571429 USDT aus 3 × ATR (15,63928571), Menge 2,04490990, Einsatz 1’509,06 USDT, geplantes Verlustrisiko 195,10 USDT, Einstiegsgebühr 1,51 USDT.
  - Ausstieg 09.12.2026 19:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 747,58000000 USDT, Gebühr 1,53 USDT, Ergebnis vor Gebühren -19,67 USDT, nach Gebühren -22,71 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,25527857 USDT aus 3 × ATR (0,15559286), Menge 103,13110092, Einsatz 803,24 USDT, geplantes Verlustrisiko 49,63 USDT, Einstiegsgebühr 0,72 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,25527857 USDT aus 3 × ATR (0,15559286), Menge 178,77327068, Einsatz 1’392,38 USDT, geplantes Verlustrisiko 86,03 USDT, Einstiegsgebühr 1,25 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,25527857 USDT aus 3 × ATR (0,15559286), Menge 358,19624341, Einsatz 2’789,81 USDT, geplantes Verlustrisiko 172,37 USDT, Einstiegsgebühr 2,51 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,72205714 USDT aus 3 × ATR (0,15559286), Menge 52,20593185, Einsatz 406,61 USDT, geplantes Verlustrisiko 49,51 USDT, Einstiegsgebühr 0,37 USDT.
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 19:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,78850000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 8,72205714 USDT aus 3 × ATR (0,15559286), Menge 103,80020102, Einsatz 808,45 USDT, geplantes Verlustrisiko 98,45 USDT, Einstiegsgebühr 0,73 USDT.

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
