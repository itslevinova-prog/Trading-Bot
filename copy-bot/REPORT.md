# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 15:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’856,82 USDT wert (8,57 %, Kursstand 09.12.2026 15:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’925,51 USDT | -0,74 % | -9,31 Pp. | 75 | 132,47 USDT | 0,91× |
| a | normal | 9’567,46 USDT | -4,33 % | -12,89 Pp. | 40 | 134,66 USDT | -1,95× |
| a | aggressiv | 9’568,61 USDT | -4,31 % | -12,88 Pp. | 26 | 157,66 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -8,78 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -9,00 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -9,32 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’871,95 USDT | -1,28 % | -5,71 Pp. | 13 | 25,09 USDT | -7,40× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’829,75 USDT | -1,70 % | -6,13 Pp. | 12 | 35,12 USDT | -5,85× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’752,24 USDT | -2,48 % | -6,91 Pp. | 5 | 36,62 USDT | -7,00× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’968,06 USDT | -0,32 % | -4,75 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’936,12 USDT | -0,64 % | -5,07 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’872,24 USDT | -1,28 % | -5,71 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 133,12500000 USDT (09.12.2026 15:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 133,06500000 USDT (09.12.2026 15:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10450000 USDT (09.12.2026 15:46 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,58500000 USDT (09.12.2026 15:46 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 249,38500000 USDT (09.12.2026 15:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,78000000 USDT (09.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,10900000 USDT (09.12.2026 15:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 458,06000000 USDT (09.12.2026 15:46 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 575,38500000 USDT (09.12.2026 15:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16730000 USDT (09.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,55150000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 93,69900000 USDT (09.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 343,62428571 USDT, Menge 2,84984789. Letzter Kurs 360,95000000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 16,09192857 USDT, Menge 19,34956166. Letzter Kurs 17,70150000 USDT (09.12.2026 15:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 133,12500000 USDT (09.12.2026 15:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 133,06500000 USDT (09.12.2026 15:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10450000 USDT (09.12.2026 15:46 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 249,38500000 USDT (09.12.2026 15:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,78000000 USDT (09.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,10900000 USDT (09.12.2026 15:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16730000 USDT (09.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,55150000 USDT (09.12.2026 15:46 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 15:21 UTC, Stop 54,31742857 USDT, Menge 0,00000000. Letzter Kurs 49,32300000 USDT (09.12.2026 15:46 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 133,12500000 USDT (09.12.2026 15:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16730000 USDT (09.12.2026 15:46 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 352,38500000 USDT (09.12.2026 15:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 133,06500000 USDT (09.12.2026 15:46 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,35705000 USDT (09.12.2026 15:46 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,38500000 USDT (09.12.2026 15:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,78000000 USDT (09.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,10900000 USDT (09.12.2026 15:46 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 458,06000000 USDT (09.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 435,15500000 USDT (09.12.2026 15:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 50,64400000 USDT (09.12.2026 15:46 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 575,38500000 USDT (09.12.2026 15:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16730000 USDT (09.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,55150000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 93,69900000 USDT (09.12.2026 15:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 261,89000000 USDT (09.12.2026 15:46 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 58,92135714 USDT, Menge 5,30614897. Letzter Kurs 49,32300000 USDT (09.12.2026 15:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’841,50000000 USDT (09.12.2026 15:46 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,24682347. Letzter Kurs 58,18750000 USDT (09.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 1,44479849. Letzter Kurs 360,95000000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 14,60135714 USDT, Menge 16,40499102. Letzter Kurs 17,70150000 USDT (09.12.2026 15:46 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 35,22550000 USDT (09.12.2026 15:46 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 133,06500000 USDT (09.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,10900000 USDT (09.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 435,15500000 USDT (09.12.2026 15:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 50,64400000 USDT (09.12.2026 15:46 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 575,38500000 USDT (09.12.2026 15:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16730000 USDT (09.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,55150000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 93,69900000 USDT (09.12.2026 15:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 261,89000000 USDT (09.12.2026 15:46 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,08720618. Letzter Kurs 58,18750000 USDT (09.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 2,87744256. Letzter Kurs 360,95000000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:41 UTC, Stop 14,60135714 USDT, Menge 32,67042426. Letzter Kurs 17,70150000 USDT (09.12.2026 15:46 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 35,22550000 USDT (09.12.2026 15:46 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16730000 USDT (09.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,55150000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 93,69900000 USDT (09.12.2026 15:46 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 261,89000000 USDT (09.12.2026 15:46 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:21 UTC, Stop 58,92135714 USDT, Menge 0,00000000. Letzter Kurs 49,32300000 USDT (09.12.2026 15:46 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,00172488. Letzter Kurs 58,18750000 USDT (09.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 5,70521585. Letzter Kurs 360,95000000 USDT (09.12.2026 15:46 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:41 UTC, Stop 14,60135714 USDT, Menge 64,77075673. Letzter Kurs 17,70150000 USDT (09.12.2026 15:46 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 35,22550000 USDT (09.12.2026 15:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78900000 USDT (09.12.2026 15:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78900000 USDT (09.12.2026 15:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78900000 USDT (09.12.2026 15:46 UTC).

## Letzte 15 Trades

- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,22550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 40,03407143 USDT aus 3 × ATR (0,80142857), Menge 1,29508641, Einsatz 45,62 USDT, geplantes Verlustrisiko 6,32 USDT, Einstiegsgebühr 0,04 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**
  - Einstieg 09.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,22550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 40,03407143 USDT aus 3 × ATR (0,80142857), Menge 0,82813182, Einsatz 29,17 USDT, geplantes Verlustrisiko 4,04 USDT, Einstiegsgebühr 0,03 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**
  - Einstieg 09.12.2026 15:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,22550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 40,03407143 USDT aus 3 × ATR (0,80142857), Menge 2,80455919, Einsatz 98,79 USDT, geplantes Verlustrisiko 13,68 USDT, Einstiegsgebühr 0,09 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,73321429 USDT aus 3 × ATR (0,80142857), Menge 11,88132727, Einsatz 417,48 USDT, geplantes Verlustrisiko 29,29 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 09.12.2026 15:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,19700000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren 0,71 USDT, nach Gebühren -0,05 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,73321429 USDT aus 3 × ATR (0,80142857), Menge 0,54774751, Einsatz 19,25 USDT, geplantes Verlustrisiko 1,35 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 09.12.2026 15:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,19700000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren -0,00 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 30,32892857 USDT aus 3 × ATR (0,80142857), Menge 10,15620567, Einsatz 356,86 USDT, geplantes Verlustrisiko 49,44 USDT, Einstiegsgebühr 0,32 USDT.
  - Ausstieg 09.12.2026 15:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,19700000 USDT, Gebühr 0,32 USDT, Ergebnis vor Gebühren 0,60 USDT, nach Gebühren -0,04 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 30,32892857 USDT aus 3 × ATR (0,80142857), Menge 20,20299524, Einsatz 709,88 USDT, geplantes Verlustrisiko 98,34 USDT, Einstiegsgebühr 0,64 USDT.
  - Ausstieg 09.12.2026 15:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,19700000 USDT, Gebühr 0,64 USDT, Ergebnis vor Gebühren 1,20 USDT, nach Gebühren -0,08 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 30,32892857 USDT aus 3 × ATR (0,80142857), Menge 40,20324143, Einsatz 1’412,64 USDT, geplantes Verlustrisiko 195,69 USDT, Einstiegsgebühr 1,27 USDT.
  - Ausstieg 09.12.2026 15:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 35,19700000 USDT, Gebühr 1,27 USDT, Ergebnis vor Gebühren 2,39 USDT, nach Gebühren -0,15 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 360,40500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 343,62428571 USDT aus 3 × ATR (5,59357143), Menge 2,84984789, Einsatz 1’027,10 USDT, geplantes Verlustrisiko 49,63 USDT, Einstiegsgebühr 0,92 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 16,09192857 USDT aus 3 × ATR (0,49685714), Menge 19,34956166, Einsatz 340,21 USDT, geplantes Verlustrisiko 29,43 USDT, Einstiegsgebühr 0,31 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 360,40500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 326,84357143 USDT aus 3 × ATR (5,59357143), Menge 1,44479849, Einsatz 520,71 USDT, geplantes Verlustrisiko 49,38 USDT, Einstiegsgebühr 0,47 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 14,60135714 USDT aus 3 × ATR (0,49685714), Menge 16,40499102, Einsatz 288,44 USDT, geplantes Verlustrisiko 49,38 USDT, Einstiegsgebühr 0,26 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 360,40500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 326,84357143 USDT aus 3 × ATR (5,59357143), Menge 2,87744256, Einsatz 1’037,04 USDT, geplantes Verlustrisiko 98,35 USDT, Einstiegsgebühr 0,93 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 14,60135714 USDT aus 3 × ATR (0,49685714), Menge 32,67042426, Einsatz 574,43 USDT, geplantes Verlustrisiko 98,34 USDT, Einstiegsgebühr 0,52 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 360,40500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 326,84357143 USDT aus 3 × ATR (5,59357143), Menge 5,70521585, Einsatz 2’056,19 USDT, geplantes Verlustrisiko 195,00 USDT, Einstiegsgebühr 1,85 USDT.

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
