# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 16:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’829,38 USDT wert (8,29 %, Kursstand 09.12.2026 16:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’942,11 USDT | -0,58 % | -8,87 Pp. | 76 | 133,10 USDT | 0,93× |
| a | normal | 9’577,20 USDT | -4,23 % | -12,52 Pp. | 40 | 134,66 USDT | -1,95× |
| a | aggressiv | 9’576,45 USDT | -4,24 % | -12,53 Pp. | 26 | 157,66 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -8,51 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,73 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -9,04 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’876,51 USDT | -1,23 % | -5,40 Pp. | 15 | 27,08 USDT | -6,14× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’848,39 USDT | -1,52 % | -5,68 Pp. | 14 | 36,58 USDT | -5,28× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’800,38 USDT | -2,00 % | -6,16 Pp. | 6 | 38,71 USDT | -6,13× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’966,11 USDT | -0,34 % | -4,51 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’932,22 USDT | -0,68 % | -4,85 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’864,44 USDT | -1,36 % | -5,52 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 133,31000000 USDT (09.12.2026 16:01 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 133,22000000 USDT (09.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10490000 USDT (09.12.2026 16:01 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,64500000 USDT (09.12.2026 16:01 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 249,95500000 USDT (09.12.2026 16:01 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,75000000 USDT (09.12.2026 16:01 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,45750000 USDT (09.12.2026 16:01 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 459,30500000 USDT (09.12.2026 16:01 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 576,26000000 USDT (09.12.2026 16:01 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16650000 USDT (09.12.2026 16:01 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,35500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 93,02900000 USDT (09.12.2026 16:01 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 343,62428571 USDT, Menge 2,84984789. Letzter Kurs 364,21000000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:56 UTC, Stop 19,09807143 USDT, Menge 19,73798056. Letzter Kurs 17,45450000 USDT (09.12.2026 16:01 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 133,31000000 USDT (09.12.2026 16:01 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 133,22000000 USDT (09.12.2026 16:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10490000 USDT (09.12.2026 16:01 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 249,95500000 USDT (09.12.2026 16:01 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,75000000 USDT (09.12.2026 16:01 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,45750000 USDT (09.12.2026 16:01 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16650000 USDT (09.12.2026 16:01 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,35500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 15:21 UTC, Stop 54,31742857 USDT, Menge 0,00000000. Letzter Kurs 49,24650000 USDT (09.12.2026 16:01 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 133,31000000 USDT (09.12.2026 16:01 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16650000 USDT (09.12.2026 16:01 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 353,44500000 USDT (09.12.2026 16:01 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,34345000 USDT (09.12.2026 16:01 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,95500000 USDT (09.12.2026 16:01 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,75000000 USDT (09.12.2026 16:01 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,45750000 USDT (09.12.2026 16:01 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 459,30500000 USDT (09.12.2026 16:01 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 436,34500000 USDT (09.12.2026 16:01 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 50,35200000 USDT (09.12.2026 16:01 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 576,26000000 USDT (09.12.2026 16:01 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16650000 USDT (09.12.2026 16:01 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,35500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 93,02900000 USDT (09.12.2026 16:01 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 262,80500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 58,92135714 USDT, Menge 5,30614897. Letzter Kurs 49,24650000 USDT (09.12.2026 16:01 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’839,50000000 USDT (09.12.2026 16:01 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,24682347. Letzter Kurs 58,41900000 USDT (09.12.2026 16:01 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 1,44479849. Letzter Kurs 364,21000000 USDT (09.12.2026 16:01 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 35,30500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:56 UTC, Stop 20,58864286 USDT, Menge 16,36325752. Letzter Kurs 17,45450000 USDT (09.12.2026 16:01 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:01 UTC, Stop 143,66428571 USDT, Menge 4,61834771. Letzter Kurs 133,22000000 USDT (09.12.2026 16:01 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:01 UTC, Stop 41,26735714 USDT, Menge 5,70102981. Letzter Kurs 35,26650000 USDT (09.12.2026 16:01 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,45750000 USDT (09.12.2026 16:01 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 436,34500000 USDT (09.12.2026 16:01 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 50,35200000 USDT (09.12.2026 16:01 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 576,26000000 USDT (09.12.2026 16:01 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16650000 USDT (09.12.2026 16:01 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,35500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 93,02900000 USDT (09.12.2026 16:01 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 262,80500000 USDT (09.12.2026 16:01 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,08720618. Letzter Kurs 58,41900000 USDT (09.12.2026 16:01 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 2,87744256. Letzter Kurs 364,21000000 USDT (09.12.2026 16:01 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 35,30500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:56 UTC, Stop 20,58864286 USDT, Menge 32,59023563. Letzter Kurs 17,45450000 USDT (09.12.2026 16:01 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 16:01 UTC, Stop 143,66428571 USDT, Menge 1,77202454. Letzter Kurs 133,22000000 USDT (09.12.2026 16:01 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16650000 USDT (09.12.2026 16:01 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,35500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 93,02900000 USDT (09.12.2026 16:01 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 262,80500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:21 UTC, Stop 58,92135714 USDT, Menge 0,00000000. Letzter Kurs 49,24650000 USDT (09.12.2026 16:01 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,00172488. Letzter Kurs 58,41900000 USDT (09.12.2026 16:01 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:41 UTC, Stop 326,84357143 USDT, Menge 5,70521585. Letzter Kurs 364,21000000 USDT (09.12.2026 16:01 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 35,30500000 USDT (09.12.2026 16:01 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:56 UTC, Stop 20,58864286 USDT, Menge 64,80705478. Letzter Kurs 17,45450000 USDT (09.12.2026 16:01 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:01 UTC, Stop 143,66428571 USDT, Menge 0,21398338. Letzter Kurs 133,22000000 USDT (09.12.2026 16:01 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 16:01 UTC, Stop 41,26735714 USDT, Menge 0,00000000. Letzter Kurs 35,26650000 USDT (09.12.2026 16:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,79100000 USDT (09.12.2026 16:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,79100000 USDT (09.12.2026 16:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,79100000 USDT (09.12.2026 16:01 UTC).

## Letzte 15 Trades

- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 133,22000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,66428571 USDT aus 3 × ATR (1,74071429), Menge 4,61834771, Einsatz 615,26 USDT, geplantes Verlustrisiko 49,39 USDT, Einstiegsgebühr 0,55 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,26650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 41,26735714 USDT aus 3 × ATR (1,00014286), Menge 5,70102981, Einsatz 201,06 USDT, geplantes Verlustrisiko 34,60 USDT, Einstiegsgebühr 0,18 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 133,22000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,66428571 USDT aus 3 × ATR (1,74071429), Menge 1,77202454, Einsatz 236,07 USDT, geplantes Verlustrisiko 18,95 USDT, Einstiegsgebühr 0,21 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 133,22000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 143,66428571 USDT aus 3 × ATR (1,74071429), Menge 0,21398338, Einsatz 28,51 USDT, geplantes Verlustrisiko 2,29 USDT, Einstiegsgebühr 0,03 USDT.
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 16:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,26650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 41,26735714 USDT aus 3 × ATR (1,00014286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 132,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 124,10642857 USDT aus 3 × ATR (1,32642857), Menge 6,08824772, Einsatz 804,04 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,72 USDT.
  - Ausstieg 09.12.2026 15:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 132,95500000 USDT, Gebühr 0,73 USDT, Ergebnis vor Gebühren 5,42 USDT, nach Gebühren 3,97 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 13:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 132,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 124,10642857 USDT aus 3 × ATR (1,32642857), Menge 1,77825892, Einsatz 234,85 USDT, geplantes Verlustrisiko 14,56 USDT, Einstiegsgebühr 0,21 USDT.
  - Ausstieg 09.12.2026 15:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 132,95500000 USDT, Gebühr 0,21 USDT, Ergebnis vor Gebühren 1,58 USDT, nach Gebühren 1,16 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,60750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 19,09807143 USDT aus 3 × ATR (0,49685714), Menge 19,73798056, Einsatz 347,54 USDT, geplantes Verlustrisiko 30,07 USDT, Einstiegsgebühr 0,31 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,60750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 20,58864286 USDT aus 3 × ATR (0,49685714), Menge 16,36325752, Einsatz 288,12 USDT, geplantes Verlustrisiko 49,34 USDT, Einstiegsgebühr 0,26 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,60750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 20,58864286 USDT aus 3 × ATR (0,49685714), Menge 32,59023563, Einsatz 573,83 USDT, geplantes Verlustrisiko 98,28 USDT, Einstiegsgebühr 0,52 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 15:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,60750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 20,58864286 USDT aus 3 × ATR (0,49685714), Menge 64,80705478, Einsatz 1’141,09 USDT, geplantes Verlustrisiko 195,43 USDT, Einstiegsgebühr 1,03 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 16,09192857 USDT aus 3 × ATR (0,49685714), Menge 19,34956166, Einsatz 340,21 USDT, geplantes Verlustrisiko 29,43 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 09.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 17,75700000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren 3,38 USDT, nach Gebühren 2,76 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 14,60135714 USDT aus 3 × ATR (0,49685714), Menge 16,40499102, Einsatz 288,44 USDT, geplantes Verlustrisiko 49,38 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 09.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 17,75700000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren 2,86 USDT, nach Gebühren 2,34 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 14,60135714 USDT aus 3 × ATR (0,49685714), Menge 32,67042426, Einsatz 574,43 USDT, geplantes Verlustrisiko 98,34 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 09.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 17,75700000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren 5,70 USDT, nach Gebühren 4,66 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 15:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 17,58250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 14,60135714 USDT aus 3 × ATR (0,49685714), Menge 64,77075673, Einsatz 1’138,83 USDT, geplantes Verlustrisiko 194,97 USDT, Einstiegsgebühr 1,02 USDT.
  - Ausstieg 09.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 17,75700000 USDT, Gebühr 1,04 USDT, Ergebnis vor Gebühren 11,30 USDT, nach Gebühren 9,24 USDT.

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
