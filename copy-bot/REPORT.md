# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 17:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’823,58 USDT wert (8,24 %, Kursstand 09.12.2026 17:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’929,24 USDT | -0,71 % | -8,94 Pp. | 88 | 144,50 USDT | 1,07× |
| a | normal | 9’554,25 USDT | -4,46 % | -12,69 Pp. | 42 | 139,22 USDT | -1,50× |
| a | aggressiv | 9’605,99 USDT | -3,94 % | -12,18 Pp. | 27 | 164,30 USDT | -0,93× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -8,45 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,67 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,98 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’902,14 USDT | -0,98 % | -5,09 Pp. | 31 | 38,07 USDT | -2,85× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’858,22 USDT | -1,42 % | -5,53 Pp. | 27 | 47,17 USDT | -2,82× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’731,92 USDT | -2,68 % | -6,79 Pp. | 21 | 57,17 USDT | -2,56× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’978,79 USDT | -0,21 % | -4,32 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’957,57 USDT | -0,42 % | -4,54 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’915,14 USDT | -0,85 % | -4,96 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,57500000 USDT (09.12.2026 17:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,56500000 USDT (09.12.2026 17:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10100000 USDT (09.12.2026 17:31 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,48500000 USDT (09.12.2026 17:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 249,83000000 USDT (09.12.2026 17:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 61,62000000 USDT (09.12.2026 17:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 95,75450000 USDT (09.12.2026 17:31 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 570,22500000 USDT (09.12.2026 17:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 52,21700000 USDT (09.12.2026 17:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 91,32600000 USDT (09.12.2026 17:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 132,56500000 USDT (09.12.2026 17:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 7,17139286 USDT, Menge 2,43195277. Letzter Kurs 7,64080000 USDT (09.12.2026 17:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 17:21 UTC, Stop 26,87685714 USDT, Menge 4,77832336. Letzter Kurs 25,54550000 USDT (09.12.2026 17:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 54,91835714 USDT, Menge 10,64304775. Letzter Kurs 50,61150000 USDT (09.12.2026 17:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03718071 USDT, Menge 8’221,08978337. Letzter Kurs 0,04314000 USDT (09.12.2026 17:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 2,63446899. Letzter Kurs 353,17000000 USDT (09.12.2026 17:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,57500000 USDT (09.12.2026 17:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,56500000 USDT (09.12.2026 17:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10100000 USDT (09.12.2026 17:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 249,83000000 USDT (09.12.2026 17:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 61,62000000 USDT (09.12.2026 17:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 95,75450000 USDT (09.12.2026 17:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 52,21700000 USDT (09.12.2026 17:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03718071 USDT, Menge 15’822,97422363. Letzter Kurs 0,04314000 USDT (09.12.2026 17:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 4,77182910. Letzter Kurs 353,17000000 USDT (09.12.2026 17:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,57500000 USDT (09.12.2026 17:31 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 350,37000000 USDT (09.12.2026 17:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03718071 USDT, Menge 31’820,64626291. Letzter Kurs 0,04314000 USDT (09.12.2026 17:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 5,80805404. Letzter Kurs 353,17000000 USDT (09.12.2026 17:31 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,38430000 USDT (09.12.2026 17:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 249,83000000 USDT (09.12.2026 17:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 61,62000000 USDT (09.12.2026 17:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 95,75450000 USDT (09.12.2026 17:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 433,41000000 USDT (09.12.2026 17:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,01200000 USDT (09.12.2026 17:31 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 570,22500000 USDT (09.12.2026 17:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 52,21700000 USDT (09.12.2026 17:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 91,32600000 USDT (09.12.2026 17:31 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 254,26000000 USDT (09.12.2026 17:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’718,50000000 USDT (09.12.2026 17:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 34,42500000 USDT (09.12.2026 17:31 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 16,84600000 USDT (09.12.2026 17:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 132,56500000 USDT (09.12.2026 17:31 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 57,25800000 USDT (09.12.2026 17:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 0,87541628. Letzter Kurs 7,64080000 USDT (09.12.2026 17:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 17:21 UTC, Stop 28,10621429 USDT, Menge 9,81049877. Letzter Kurs 25,54550000 USDT (09.12.2026 17:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 5,35753455. Letzter Kurs 50,61150000 USDT (09.12.2026 17:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03122143 USDT, Menge 4’128,57596159. Letzter Kurs 0,04314000 USDT (09.12.2026 17:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 1,33612002. Letzter Kurs 353,17000000 USDT (09.12.2026 17:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 95,75450000 USDT (09.12.2026 17:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 433,41000000 USDT (09.12.2026 17:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,01200000 USDT (09.12.2026 17:31 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 570,22500000 USDT (09.12.2026 17:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 52,21700000 USDT (09.12.2026 17:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 91,32600000 USDT (09.12.2026 17:31 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 254,26000000 USDT (09.12.2026 17:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 34,42500000 USDT (09.12.2026 17:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 132,56500000 USDT (09.12.2026 17:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,16483817. Letzter Kurs 7,64080000 USDT (09.12.2026 17:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 17:21 UTC, Stop 28,10621429 USDT, Menge 4,53580661. Letzter Kurs 25,54550000 USDT (09.12.2026 17:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 10,66937499. Letzter Kurs 50,61150000 USDT (09.12.2026 17:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03122143 USDT, Menge 8’221,02212064. Letzter Kurs 0,04314000 USDT (09.12.2026 17:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 2,66049959. Letzter Kurs 353,17000000 USDT (09.12.2026 17:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 52,21700000 USDT (09.12.2026 17:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 91,32600000 USDT (09.12.2026 17:31 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 254,26000000 USDT (09.12.2026 17:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 34,42500000 USDT (09.12.2026 17:31 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 16,84600000 USDT (09.12.2026 17:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 132,56500000 USDT (09.12.2026 17:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,19676820. Letzter Kurs 7,64080000 USDT (09.12.2026 17:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 17:21 UTC, Stop 28,10621429 USDT, Menge 9,60436564. Letzter Kurs 25,54550000 USDT (09.12.2026 17:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 21,07427689. Letzter Kurs 50,61150000 USDT (09.12.2026 17:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03122143 USDT, Menge 16’233,36934119. Letzter Kurs 0,04314000 USDT (09.12.2026 17:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 5,25327851. Letzter Kurs 353,17000000 USDT (09.12.2026 17:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77800000 USDT (09.12.2026 17:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77800000 USDT (09.12.2026 17:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77800000 USDT (09.12.2026 17:31 UTC).

## Letzte 15 Trades

- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,17632857 USDT aus 3 × ATR (0,00214286), Menge 7’334,20612563, Einsatz 1’246,08 USDT, geplantes Verlustrisiko 49,69 USDT, Einstiegsgebühr 1,25 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,16640000 USDT, Gebühr 1,22 USDT, Ergebnis vor Gebühren 25,67 USDT, nach Gebühren 23,20 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 16:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 6,78720000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,19622857 USDT aus 3 × ATR (0,13634286), Menge 1,45129433, Einsatz 9,85 USDT, geplantes Verlustrisiko 0,61 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 6,59630000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,28 USDT, nach Gebühren 0,26 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 475,34142857 USDT aus 3 × ATR (4,84214286), Menge 1,97058299, Einsatz 908,07 USDT, geplantes Verlustrisiko 30,29 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 459,01000000 USDT, Gebühr 0,81 USDT, Ergebnis vor Gebühren 3,56 USDT, nach Gebühren 1,93 USDT.
- **MET (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,17632857 USDT aus 3 × ATR (0,00214286), Menge 14’182,33697115, Einsatz 2’409,58 USDT, geplantes Verlustrisiko 96,08 USDT, Einstiegsgebühr 2,41 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,16640000 USDT, Gebühr 2,36 USDT, Ergebnis vor Gebühren 49,64 USDT, nach Gebühren 44,87 USDT.
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,17632857 USDT aus 3 × ATR (0,00214286), Menge 20’526,86600803, Einsatz 3’487,51 USDT, geplantes Verlustrisiko 139,07 USDT, Einstiegsgebühr 3,49 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,16640000 USDT, Gebühr 3,42 USDT, Ergebnis vor Gebühren 71,84 USDT, nach Gebühren 64,94 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,18275714 USDT aus 3 × ATR (0,00214286), Menge 3’745,56936706, Einsatz 636,37 USDT, geplantes Verlustrisiko 49,48 USDT, Einstiegsgebühr 0,64 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,16640000 USDT, Gebühr 0,62 USDT, Ergebnis vor Gebühren 13,11 USDT, nach Gebühren 11,85 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 6,78720000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,60525714 USDT aus 3 × ATR (0,13634286), Menge 55,17803440, Einsatz 374,50 USDT, geplantes Verlustrisiko 45,85 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 6,59630000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 10,53 USDT, nach Gebühren 9,87 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,86785714 USDT aus 3 × ATR (4,84214286), Menge 1,64044319, Einsatz 755,94 USDT, geplantes Verlustrisiko 49,06 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 459,01000000 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren 2,96 USDT, nach Gebühren 1,60 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,18275714 USDT aus 3 × ATR (0,00214286), Menge 7’473,28763382, Einsatz 1’269,71 USDT, geplantes Verlustrisiko 98,72 USDT, Einstiegsgebühr 1,27 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,16640000 USDT, Gebühr 1,24 USDT, Ergebnis vor Gebühren 26,16 USDT, nach Gebühren 23,64 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 16:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 6,78720000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,60525714 USDT aus 3 × ATR (0,13634286), Menge 35,86387720, Einsatz 243,42 USDT, geplantes Verlustrisiko 29,80 USDT, Einstiegsgebühr 0,22 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 6,59630000 USDT, Gebühr 0,21 USDT, Ergebnis vor Gebühren 6,85 USDT, nach Gebühren 6,41 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,86785714 USDT aus 3 × ATR (4,84214286), Menge 1,23928383, Einsatz 571,08 USDT, geplantes Verlustrisiko 37,07 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 459,01000000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 2,24 USDT, nach Gebühren 1,21 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 09.12.2026 14:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Binance-Kurs 0,16990000, Hyperliquid-Kurs 0,16973000 USDT. Stop 0,18275714 USDT aus 3 × ATR (0,00214286), Menge 13’264,07746752, Einsatz 2’253,57 USDT, geplantes Verlustrisiko 175,22 USDT, Einstiegsgebühr 2,25 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,16640000 USDT, Gebühr 2,21 USDT, Ergebnis vor Gebühren 46,42 USDT, nach Gebühren 41,96 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 16:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 6,78720000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,60525714 USDT aus 3 × ATR (0,13634286), Menge 6,63675317, Einsatz 45,04 USDT, geplantes Verlustrisiko 5,52 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 6,59630000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren 1,27 USDT, nach Gebühren 1,19 USDT.
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 16:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 460,81500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 489,86785714 USDT aus 3 × ATR (4,84214286), Menge 2,32107108, Einsatz 1’069,58 USDT, geplantes Verlustrisiko 69,42 USDT, Einstiegsgebühr 0,96 USDT.
  - Ausstieg 09.12.2026 17:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 459,01000000 USDT, Gebühr 0,96 USDT, Ergebnis vor Gebühren 4,19 USDT, nach Gebühren 2,27 USDT.
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 17:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xcbcfb5…53fc`). Beim Folgecheck: Binance-Kurs 0,04314000, Hyperliquid-Kurs 0,04311000 USDT. Stop 0,03718071 USDT aus 3 × ATR (0,00198643), Menge 8’221,08978337, Einsatz 354,66 USDT, geplantes Verlustrisiko 49,65 USDT, Einstiegsgebühr 0,35 USDT.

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
