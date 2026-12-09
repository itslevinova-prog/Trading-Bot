# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 18:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’891,97 USDT wert (8,92 %, Kursstand 09.12.2026 18:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’946,02 USDT | -0,54 % | -9,46 Pp. | 89 | 145,97 USDT | 1,07× |
| a | normal | 9’542,00 USDT | -4,58 % | -13,50 Pp. | 42 | 139,22 USDT | -1,50× |
| a | aggressiv | 9’589,27 USDT | -4,11 % | -13,03 Pp. | 27 | 164,30 USDT | -0,93× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -9,14 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -9,35 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -9,67 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’905,01 USDT | -0,95 % | -5,72 Pp. | 34 | 42,23 USDT | -1,50× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’890,10 USDT | -1,10 % | -5,87 Pp. | 30 | 52,83 USDT | -0,98× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’769,99 USDT | -2,30 % | -7,07 Pp. | 23 | 59,62 USDT | -2,29× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’972,93 USDT | -0,27 % | -5,04 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’945,87 USDT | -0,54 % | -5,31 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’891,74 USDT | -1,08 % | -5,85 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,52500000 USDT (09.12.2026 18:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,50500000 USDT (09.12.2026 18:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10080000 USDT (09.12.2026 18:31 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 118,68500000 USDT (09.12.2026 18:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 248,39000000 USDT (09.12.2026 18:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,27000000 USDT (09.12.2026 18:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,61550000 USDT (09.12.2026 18:31 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 572,83500000 USDT (09.12.2026 18:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 53,37350000 USDT (09.12.2026 18:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 91,91900000 USDT (09.12.2026 18:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 128,00285714 USDT, Menge 0,11123929. Letzter Kurs 132,50500000 USDT (09.12.2026 18:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 7,17139286 USDT, Menge 2,43195277. Letzter Kurs 7,67695000 USDT (09.12.2026 18:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 54,91835714 USDT, Menge 10,64304775. Letzter Kurs 49,95500000 USDT (09.12.2026 18:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03718071 USDT, Menge 8’221,08978337. Letzter Kurs 0,04332000 USDT (09.12.2026 18:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 2,63446899. Letzter Kurs 348,89500000 USDT (09.12.2026 18:31 UTC).
- **MET (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15882857 USDT, Menge 5’984,40907879. Letzter Kurs 0,16890000 USDT (09.12.2026 18:31 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 444,80785714 USDT, Menge 0,59697446. Letzter Kurs 457,12500000 USDT (09.12.2026 18:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 18:06 UTC, Stop 24,19771429 USDT, Menge 4,92611079. Letzter Kurs 25,50700000 USDT (09.12.2026 18:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,52500000 USDT (09.12.2026 18:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,50500000 USDT (09.12.2026 18:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10080000 USDT (09.12.2026 18:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 248,39000000 USDT (09.12.2026 18:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,27000000 USDT (09.12.2026 18:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,61550000 USDT (09.12.2026 18:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 53,37350000 USDT (09.12.2026 18:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03718071 USDT, Menge 15’822,97422363. Letzter Kurs 0,04332000 USDT (09.12.2026 18:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 4,77182910. Letzter Kurs 348,89500000 USDT (09.12.2026 18:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,52500000 USDT (09.12.2026 18:31 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 352,04000000 USDT (09.12.2026 18:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03718071 USDT, Menge 31’820,64626291. Letzter Kurs 0,04332000 USDT (09.12.2026 18:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 334,94285714 USDT, Menge 5,80805404. Letzter Kurs 348,89500000 USDT (09.12.2026 18:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 18:06 UTC, Stop 24,19771429 USDT, Menge 0,05325957. Letzter Kurs 25,50700000 USDT (09.12.2026 18:31 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,38465000 USDT (09.12.2026 18:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 248,39000000 USDT (09.12.2026 18:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,27000000 USDT (09.12.2026 18:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,61550000 USDT (09.12.2026 18:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 435,55500000 USDT (09.12.2026 18:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 49,03800000 USDT (09.12.2026 18:31 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 572,83500000 USDT (09.12.2026 18:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 53,37350000 USDT (09.12.2026 18:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 91,91900000 USDT (09.12.2026 18:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’756,50000000 USDT (09.12.2026 18:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 1,29508641. Letzter Kurs 34,85100000 USDT (09.12.2026 18:31 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 13,78888132. Letzter Kurs 17,05500000 USDT (09.12.2026 18:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 4,62984242. Letzter Kurs 132,50500000 USDT (09.12.2026 18:31 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 16:21 UTC, Stop 61,52707143 USDT, Menge 0,24958079. Letzter Kurs 57,91500000 USDT (09.12.2026 18:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 0,87541628. Letzter Kurs 7,67695000 USDT (09.12.2026 18:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 5,35753455. Letzter Kurs 49,95500000 USDT (09.12.2026 18:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03122143 USDT, Menge 4’128,57596159. Letzter Kurs 0,04332000 USDT (09.12.2026 18:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 1,33612002. Letzter Kurs 348,89500000 USDT (09.12.2026 18:31 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 3’044,11144282. Letzter Kurs 0,16890000 USDT (09.12.2026 18:31 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 1,78784130. Letzter Kurs 457,12500000 USDT (09.12.2026 18:31 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,79930000 USDT (09.12.2026 18:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 18,77940826. Letzter Kurs 25,50700000 USDT (09.12.2026 18:31 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 254,05500000 USDT (09.12.2026 18:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,61550000 USDT (09.12.2026 18:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 435,55500000 USDT (09.12.2026 18:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 49,03800000 USDT (09.12.2026 18:31 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 572,83500000 USDT (09.12.2026 18:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 53,37350000 USDT (09.12.2026 18:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 91,91900000 USDT (09.12.2026 18:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/normal**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 0,82813182. Letzter Kurs 34,85100000 USDT (09.12.2026 18:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,05689962. Letzter Kurs 132,50500000 USDT (09.12.2026 18:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,16483817. Letzter Kurs 7,67695000 USDT (09.12.2026 18:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 10,66937499. Letzter Kurs 49,95500000 USDT (09.12.2026 18:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03122143 USDT, Menge 8’221,02212064. Letzter Kurs 0,04332000 USDT (09.12.2026 18:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 2,66049959. Letzter Kurs 348,89500000 USDT (09.12.2026 18:31 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 6’065,81471551. Letzter Kurs 0,16890000 USDT (09.12.2026 18:31 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 17:36 UTC, Stop 431,36571429 USDT, Menge 0,50571337. Letzter Kurs 457,12500000 USDT (09.12.2026 18:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 37,45630787. Letzter Kurs 25,50700000 USDT (09.12.2026 18:31 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 254,05500000 USDT (09.12.2026 18:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 53,37350000 USDT (09.12.2026 18:31 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 91,91900000 USDT (09.12.2026 18:31 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · c/aggressiv**. Einstieg 09.12.2026 15:46 UTC, Stop 40,03407143 USDT, Menge 2,80455919. Letzter Kurs 34,85100000 USDT (09.12.2026 18:31 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:16 UTC, Stop 13,63264286 USDT, Menge 0,00000000. Letzter Kurs 17,05500000 USDT (09.12.2026 18:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:21 UTC, Stop 122,78071429 USDT, Menge 0,13300480. Letzter Kurs 132,50500000 USDT (09.12.2026 18:31 UTC).
- **xyz:KORU (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 16:51 UTC, Stop 6,67853571 USDT, Menge 1,19676820. Letzter Kurs 7,67695000 USDT (09.12.2026 18:31 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 17:26 UTC, Stop 59,49121429 USDT, Menge 21,07427689. Letzter Kurs 49,95500000 USDT (09.12.2026 18:31 UTC).
- **STRK (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 0,03122143 USDT, Menge 16’233,36934119. Letzter Kurs 0,04332000 USDT (09.12.2026 18:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 17:31 UTC, Stop 316,71571429 USDT, Menge 5,25327851. Letzter Kurs 348,89500000 USDT (09.12.2026 18:31 UTC).
- **MET (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 17:36 UTC, Stop 0,15085714 USDT, Menge 9’612,97346914. Letzter Kurs 0,16890000 USDT (09.12.2026 18:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 18:06 UTC, Stop 22,90342857 USDT, Menge 18,45151022. Letzter Kurs 25,50700000 USDT (09.12.2026 18:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,78400000 USDT (09.12.2026 18:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,78400000 USDT (09.12.2026 18:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,78400000 USDT (09.12.2026 18:31 UTC).

## Letzte 15 Trades

- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 18:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 253,13000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 274,94428571 USDT aus 3 × ATR (3,63571429), Menge 2,21876126, Einsatz 561,64 USDT, geplantes Verlustrisiko 49,46 USDT, Einstiegsgebühr 0,51 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 18:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 253,13000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 274,94428571 USDT aus 3 × ATR (3,63571429), Menge 3,03691046, Einsatz 768,73 USDT, geplantes Verlustrisiko 67,69 USDT, Einstiegsgebühr 0,69 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 253,87500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 232,06071429 USDT aus 3 × ATR (3,63571429), Menge 2,22130441, Einsatz 563,93 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 09.12.2026 18:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 253,68500000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren -0,42 USDT, nach Gebühren -1,44 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 253,87500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 232,06071429 USDT aus 3 × ATR (3,63571429), Menge 3,08029521, Einsatz 782,01 USDT, geplantes Verlustrisiko 68,54 USDT, Einstiegsgebühr 0,70 USDT.
  - Ausstieg 09.12.2026 18:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 253,68500000 USDT, Gebühr 0,70 USDT, Ergebnis vor Gebühren -0,59 USDT, nach Gebühren -1,99 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,49200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 24,19771429 USDT aus 3 × ATR (0,43142857), Menge 4,92611079, Einsatz 125,58 USDT, geplantes Verlustrisiko 6,60 USDT, Einstiegsgebühr 0,11 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,49200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 24,19771429 USDT aus 3 × ATR (0,43142857), Menge 0,05325957, Einsatz 1,36 USDT, geplantes Verlustrisiko 0,07 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,49200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 22,90342857 USDT aus 3 × ATR (0,43142857), Menge 18,77940826, Einsatz 478,72 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 0,43 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,49200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 22,90342857 USDT aus 3 × ATR (0,43142857), Menge 37,45630787, Einsatz 954,84 USDT, geplantes Verlustrisiko 98,59 USDT, Einstiegsgebühr 0,86 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 18:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,49200000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 22,90342857 USDT aus 3 × ATR (0,43142857), Menge 18,45151022, Einsatz 470,37 USDT, geplantes Verlustrisiko 48,57 USDT, Einstiegsgebühr 0,42 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 26,87685714 USDT aus 3 × ATR (0,40978571), Menge 4,77832336, Einsatz 122,55 USDT, geplantes Verlustrisiko 6,10 USDT, Einstiegsgebühr 0,11 USDT.
  - Ausstieg 09.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,46650000 USDT, Gebühr 0,11 USDT, Ergebnis vor Gebühren 0,86 USDT, nach Gebühren 0,65 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 264,64500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 279,76500000 USDT aus 3 × ATR (2,52000000), Menge 3,16679911, Einsatz 838,08 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 0,75 USDT.
  - Ausstieg 09.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 253,45500000 USDT, Gebühr 0,72 USDT, Ergebnis vor Gebühren 35,44 USDT, nach Gebühren 33,96 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 28,10621429 USDT aus 3 × ATR (0,40978571), Menge 9,81049877, Einsatz 251,61 USDT, geplantes Verlustrisiko 24,60 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 09.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,46650000 USDT, Gebühr 0,22 USDT, Ergebnis vor Gebühren 1,78 USDT, nach Gebühren 1,32 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 264,64500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 279,76500000 USDT aus 3 × ATR (2,52000000), Menge 6,07192134, Einsatz 1’606,90 USDT, geplantes Verlustrisiko 94,78 USDT, Einstiegsgebühr 1,45 USDT.
  - Ausstieg 09.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 253,45500000 USDT, Gebühr 1,39 USDT, Ergebnis vor Gebühren 67,94 USDT, nach Gebühren 65,11 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 17:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,64750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 28,10621429 USDT aus 3 × ATR (0,40978571), Menge 4,53580661, Einsatz 116,33 USDT, geplantes Verlustrisiko 11,37 USDT, Einstiegsgebühr 0,10 USDT.
  - Ausstieg 09.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,46650000 USDT, Gebühr 0,10 USDT, Ergebnis vor Gebühren 0,82 USDT, nach Gebühren 0,61 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 264,64500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 279,76500000 USDT aus 3 × ATR (2,52000000), Menge 0,87311451, Einsatz 231,07 USDT, geplantes Verlustrisiko 13,63 USDT, Einstiegsgebühr 0,21 USDT.
  - Ausstieg 09.12.2026 18:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 253,45500000 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren 9,77 USDT, nach Gebühren 9,36 USDT.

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
