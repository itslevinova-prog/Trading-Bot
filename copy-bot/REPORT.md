# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 02:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’459,23 USDT wert (4,59 %, Kursstand 10.12.2026 02:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’703,85 USDT | -2,96 % | -7,55 Pp. | 142 | 189,00 USDT | -0,79× |
| a | normal | 9’231,49 USDT | -7,69 % | -12,28 Pp. | 79 | 184,92 USDT | -2,92× |
| a | aggressiv | 9’060,72 USDT | -9,39 % | -13,99 Pp. | 56 | 213,50 USDT | -3,05× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -4,81 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -5,03 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -5,34 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’873,22 USDT | -1,27 % | -1,88 Pp. | 85 | 62,63 USDT | -2,61× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’814,49 USDT | -1,86 % | -2,46 Pp. | 70 | 83,64 USDT | -3,14× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’690,74 USDT | -3,09 % | -3,70 Pp. | 58 | 105,72 USDT | -2,89× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’986,59 USDT | -0,13 % | -0,74 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’973,17 USDT | -0,27 % | -0,88 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’946,34 USDT | -0,54 % | -1,14 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09970000 USDT (10.12.2026 02:26 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 117,65500000 USDT (10.12.2026 02:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 60,79000000 USDT (10.12.2026 02:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 96,67000000 USDT (10.12.2026 02:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 53,91450000 USDT (10.12.2026 02:26 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,56605913. Letzter Kurs 781,44000000 USDT (10.12.2026 02:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,19600000 USDT (10.12.2026 02:26 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 448,73000000 USDT (10.12.2026 02:26 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,12038132. Letzter Kurs 345,34500000 USDT (10.12.2026 02:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 131,50500000 USDT (10.12.2026 02:26 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 343,18500000 USDT (10.12.2026 02:26 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 320,27000000 USDT (10.12.2026 02:26 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 111,17728571 USDT, Menge 5,39410741. Letzter Kurs 96,72250000 USDT (10.12.2026 02:26 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 00:16 UTC, Stop 32,54942857 USDT, Menge 0,13231897. Letzter Kurs 33,64650000 USDT (10.12.2026 02:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09970000 USDT (10.12.2026 02:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 60,79000000 USDT (10.12.2026 02:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 96,67000000 USDT (10.12.2026 02:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 53,91450000 USDT (10.12.2026 02:26 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,08698696. Letzter Kurs 781,44000000 USDT (10.12.2026 02:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,19600000 USDT (10.12.2026 02:26 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 448,73000000 USDT (10.12.2026 02:26 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 21:31 UTC, Stop 339,77000000 USDT, Menge 0,14493381. Letzter Kurs 345,34500000 USDT (10.12.2026 02:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 131,50500000 USDT (10.12.2026 02:26 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 320,27000000 USDT (10.12.2026 02:26 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 00:16 UTC, Stop 32,54942857 USDT, Menge 0,22334720. Letzter Kurs 33,64650000 USDT (10.12.2026 02:26 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 693,56500000 USDT, Menge 0,14729028. Letzter Kurs 781,44000000 USDT (10.12.2026 02:26 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 131,50500000 USDT (10.12.2026 02:26 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 320,27000000 USDT (10.12.2026 02:26 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,36620000 USDT (10.12.2026 02:26 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 242,84000000 USDT (10.12.2026 02:26 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 60,79000000 USDT (10.12.2026 02:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 96,67000000 USDT (10.12.2026 02:26 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 48,03800000 USDT (10.12.2026 02:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 53,91450000 USDT (10.12.2026 02:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 90,38000000 USDT (10.12.2026 02:26 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,89120000 USDT (10.12.2026 02:26 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 2,21876126. Letzter Kurs 246,01000000 USDT (10.12.2026 02:26 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,24286239. Letzter Kurs 781,44000000 USDT (10.12.2026 02:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,19600000 USDT (10.12.2026 02:26 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 448,73000000 USDT (10.12.2026 02:26 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 131,54000000 USDT (10.12.2026 02:26 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 21:31 UTC, Stop 324,77000000 USDT, Menge 0,06312537. Letzter Kurs 345,34500000 USDT (10.12.2026 02:26 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 343,18500000 USDT (10.12.2026 02:26 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 320,27000000 USDT (10.12.2026 02:26 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,39489456. Letzter Kurs 45,17700000 USDT (10.12.2026 02:26 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’603,00000000 USDT (10.12.2026 02:26 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 2,75018784. Letzter Kurs 96,72250000 USDT (10.12.2026 02:26 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,09470569. Letzter Kurs 33,64650000 USDT (10.12.2026 02:26 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 96,67000000 USDT (10.12.2026 02:26 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 48,03800000 USDT (10.12.2026 02:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 53,91450000 USDT (10.12.2026 02:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 90,38000000 USDT (10.12.2026 02:26 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 18:21 UTC, Stop 274,94428571 USDT, Menge 3,03691046. Letzter Kurs 246,01000000 USDT (10.12.2026 02:26 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 0,51633840. Letzter Kurs 781,44000000 USDT (10.12.2026 02:26 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,19600000 USDT (10.12.2026 02:26 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 320,27000000 USDT (10.12.2026 02:26 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 0,59504321. Letzter Kurs 45,17700000 USDT (10.12.2026 02:26 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’603,00000000 USDT (10.12.2026 02:26 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 5,46837562. Letzter Kurs 96,72250000 USDT (10.12.2026 02:26 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,14805486. Letzter Kurs 33,64650000 USDT (10.12.2026 02:26 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 53,91450000 USDT (10.12.2026 02:26 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 90,38000000 USDT (10.12.2026 02:26 UTC).
- **ZEC (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 09.12.2026 20:01 UTC, Stop 642,19000000 USDT, Menge 1,17494766. Letzter Kurs 781,44000000 USDT (10.12.2026 02:26 UTC).
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:06 UTC, Stop 43,34121429 USDT, Menge 1,85965658. Letzter Kurs 45,17700000 USDT (10.12.2026 02:26 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’603,00000000 USDT (10.12.2026 02:26 UTC).
- **xyz:NBIS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 23:41 UTC, Stop 120,04957143 USDT, Menge 10,73370899. Letzter Kurs 96,72250000 USDT (10.12.2026 02:26 UTC).
- **xyz:SOXL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 00:16 UTC, Stop 27,47385714 USDT, Menge 0,53090449. Letzter Kurs 33,64650000 USDT (10.12.2026 02:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,77000000 USDT (10.12.2026 02:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,77000000 USDT (10.12.2026 02:26 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,77000000 USDT (10.12.2026 02:26 UTC).

## Letzte 15 Trades

- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 217,58642857 USDT aus 3 × ATR (1,51214286), Menge 0,04104006, Einsatz 8,74 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 209,94000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,13 USDT, nach Gebühren 0,11 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 217,58642857 USDT aus 3 × ATR (1,51214286), Menge 0,02991688, Einsatz 6,37 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 209,94000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,09 USDT, nach Gebühren 0,08 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 217,58642857 USDT aus 3 × ATR (1,51214286), Menge 0,03607726, Einsatz 7,69 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 209,94000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,11 USDT, nach Gebühren 0,10 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 222,12285714 USDT aus 3 × ATR (1,51214286), Menge 0,04557204, Einsatz 9,71 USDT, geplantes Verlustrisiko 0,43 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 209,94000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,14 USDT, nach Gebühren 0,12 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 222,12285714 USDT aus 3 × ATR (1,51214286), Menge 0,06682233, Einsatz 14,24 USDT, geplantes Verlustrisiko 0,63 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 209,94000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,21 USDT, nach Gebühren 0,18 USDT.
- **xyz:HYUNDAI (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 00:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 213,05000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 222,12285714 USDT aus 3 × ATR (1,51214286), Menge 0,12526397, Einsatz 26,69 USDT, geplantes Verlustrisiko 1,19 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 10.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 209,94000000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,39 USDT, nach Gebühren 0,34 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 40,19914286 USDT aus 3 × ATR (0,71078571), Menge 7,71113903, Einsatz 326,42 USDT, geplantes Verlustrisiko 17,02 USDT, Einstiegsgebühr 0,29 USDT.
  - Ausstieg 10.12.2026 02:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 40,99600000 USDT, Gebühr 0,28 USDT, Ergebnis vor Gebühren -10,30 USDT, nach Gebühren -10,88 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 38,06678571 USDT aus 3 × ATR (0,71078571), Menge 5,37489547, Einsatz 227,53 USDT, geplantes Verlustrisiko 23,31 USDT, Einstiegsgebühr 0,20 USDT.
  - Ausstieg 10.12.2026 02:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 40,99600000 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren -7,18 USDT, nach Gebühren -7,58 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 38,06678571 USDT aus 3 × ATR (0,71078571), Menge 8,51191075, Einsatz 360,32 USDT, geplantes Verlustrisiko 36,92 USDT, Einstiegsgebühr 0,32 USDT.
  - Ausstieg 10.12.2026 02:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 40,99600000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren -11,37 USDT, nach Gebühren -12,01 USDT.
- **io:DRAM (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**
  - Einstieg 09.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 42,33150000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 38,06678571 USDT aus 3 × ATR (0,71078571), Menge 16,95158847, Einsatz 717,59 USDT, geplantes Verlustrisiko 73,52 USDT, Einstiegsgebühr 0,65 USDT.
  - Ausstieg 10.12.2026 02:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 40,99600000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren -22,64 USDT, nach Gebühren -23,91 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 23:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’359,00000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59’298,07142857 USDT aus 3 × ATR (353,64285714), Menge 0,01852405, Einsatz 1’118,09 USDT, geplantes Verlustrisiko 21,65 USDT, Einstiegsgebühr 1,01 USDT.
  - Ausstieg 10.12.2026 01:51 UTC. Stop erreicht. Kurs 59’237,00000000 USDT, Gebühr 0,99 USDT, Ergebnis vor Gebühren -20,78 USDT, nach Gebühren -22,78 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 23:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’359,00000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59’298,07142857 USDT aus 3 × ATR (353,64285714), Menge 0,00875508, Einsatz 528,45 USDT, geplantes Verlustrisiko 10,23 USDT, Einstiegsgebühr 0,48 USDT.
  - Ausstieg 10.12.2026 01:51 UTC. Stop erreicht. Kurs 59’237,00000000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren -9,82 USDT, nach Gebühren -10,77 USDT.
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 23:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 60’359,00000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 59’298,07142857 USDT aus 3 × ATR (353,64285714), Menge 0,00621782, Einsatz 375,30 USDT, geplantes Verlustrisiko 7,27 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 10.12.2026 01:51 UTC. Stop erreicht. Kurs 59’237,00000000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren -6,98 USDT, nach Gebühren -7,65 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 45,06835714 USDT aus 3 × ATR (0,57571429), Menge 0,32375582, Einsatz 15,15 USDT, geplantes Verlustrisiko 0,59 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 01:46 UTC. Stop erreicht. Kurs 45,02600000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,57 USDT, nach Gebühren -0,60 USDT.
- **xyz:SILVER (Rohstoff, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 23:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 46,79550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 45,06835714 USDT aus 3 × ATR (0,57571429), Menge 0,45030112, Einsatz 21,07 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 10.12.2026 01:46 UTC. Stop erreicht. Kurs 45,02600000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,80 USDT, nach Gebühren -0,83 USDT.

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
