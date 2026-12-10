# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 15:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’257,30 USDT wert (2,57 %, Kursstand 10.12.2026 15:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’711,90 USDT | -2,88 % | -5,45 Pp. | 167 | 223,24 USDT | -0,50× |
| a | normal | 9’183,45 USDT | -8,17 % | -10,74 Pp. | 106 | 228,93 USDT | -2,76× |
| a | aggressiv | 8’939,34 USDT | -10,61 % | -13,18 Pp. | 75 | 267,90 USDT | -3,11× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -2,79 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -3,01 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -3,32 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’875,06 USDT | -1,25 % | 0,09 Pp. | 116 | 92,63 USDT | -0,75× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’769,17 USDT | -2,31 % | -0,97 Pp. | 98 | 128,32 USDT | -1,27× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’750,32 USDT | -2,50 % | -1,16 Pp. | 81 | 169,10 USDT | -0,78× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’007,06 USDT | 0,07 % | 1,41 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’014,12 USDT | 0,14 % | 1,48 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’028,25 USDT | 0,28 % | 1,62 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09950000 USDT (10.12.2026 15:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 59,65000000 USDT (10.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 95,59500000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,35700000 USDT (10.12.2026 15:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 445,73000000 USDT (10.12.2026 15:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 347,23000000 USDT (10.12.2026 15:16 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 2,47521961. Letzter Kurs 308,39500000 USDT (10.12.2026 15:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’831,78571429 USDT, Menge 0,00015675. Letzter Kurs 26’597,50000000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,98486817. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 14:21 UTC, Stop 408,63357143 USDT, Menge 0,01289462. Letzter Kurs 427,29000000 USDT (10.12.2026 15:16 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 467,62000000 USDT, Menge 0,98934781. Letzter Kurs 456,78000000 USDT (10.12.2026 15:16 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 12,07152334. Letzter Kurs 100,99500000 USDT (10.12.2026 15:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09950000 USDT (10.12.2026 15:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 59,65000000 USDT (10.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 95,59500000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,35700000 USDT (10.12.2026 15:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 445,73000000 USDT (10.12.2026 15:16 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,01586914. Letzter Kurs 308,39500000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,94677379. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 333,32500000 USDT, Menge 6,32857410. Letzter Kurs 347,23000000 USDT (10.12.2026 15:16 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 22,83195634. Letzter Kurs 100,99500000 USDT (10.12.2026 15:16 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,30116855. Letzter Kurs 308,39500000 USDT (10.12.2026 15:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 333,32500000 USDT, Menge 12,32468017. Letzter Kurs 347,23000000 USDT (10.12.2026 15:16 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 32,85018167. Letzter Kurs 100,99500000 USDT (10.12.2026 15:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 241,71500000 USDT (10.12.2026 15:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 59,65000000 USDT (10.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 95,59500000 USDT (10.12.2026 15:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,66100000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 7,00220000 USDT (10.12.2026 15:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,35700000 USDT (10.12.2026 15:16 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 445,73000000 USDT (10.12.2026 15:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 347,23000000 USDT (10.12.2026 15:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’684,00000000 USDT (10.12.2026 15:16 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 1,27406152. Letzter Kurs 308,39500000 USDT (10.12.2026 15:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’597,50000000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,38097130. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’895,29000000 USDT (10.12.2026 15:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 14:21 UTC, Stop 390,64214286 USDT, Menge 1,34575681. Letzter Kurs 427,29000000 USDT (10.12.2026 15:16 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,18278575. Letzter Kurs 456,78000000 USDT (10.12.2026 15:16 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 6,27868257. Letzter Kurs 100,99500000 USDT (10.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 95,59500000 USDT (10.12.2026 15:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,66100000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,35700000 USDT (10.12.2026 15:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’684,00000000 USDT (10.12.2026 15:16 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 2,18239661. Letzter Kurs 308,39500000 USDT (10.12.2026 15:16 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’597,50000000 USDT (10.12.2026 15:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 14:21 UTC, Stop 390,64214286 USDT, Menge 1,79049137. Letzter Kurs 427,29000000 USDT (10.12.2026 15:16 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 0,86435441. Letzter Kurs 456,78000000 USDT (10.12.2026 15:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 319,42000000 USDT, Menge 3,43941441. Letzter Kurs 347,23000000 USDT (10.12.2026 15:16 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 12,42342665. Letzter Kurs 100,99500000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’684,00000000 USDT (10.12.2026 15:16 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 4,28473310. Letzter Kurs 308,39500000 USDT (10.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,09853988. Letzter Kurs 55,59400000 USDT (10.12.2026 15:16 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,21954916. Letzter Kurs 456,78000000 USDT (10.12.2026 15:16 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 319,42000000 USDT, Menge 6,86710414. Letzter Kurs 347,23000000 USDT (10.12.2026 15:16 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 24,80177409. Letzter Kurs 100,99500000 USDT (10.12.2026 15:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74900000 USDT (10.12.2026 15:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74900000 USDT (10.12.2026 15:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74900000 USDT (10.12.2026 15:16 UTC).

## Letzte 15 Trades

- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 261,07642857 USDT aus 3 × ATR (1,62214286), Menge 9,10974769, Einsatz 2’334,01 USDT, geplantes Verlustrisiko 48,57 USDT, Einstiegsgebühr 2,10 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,89000000 USDT, Gebühr 2,10 USDT, Ergebnis vor Gebühren 2,92 USDT, nach Gebühren -1,28 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 261,07642857 USDT aus 3 × ATR (1,62214286), Menge 17,23440206, Einsatz 4’415,63 USDT, geplantes Verlustrisiko 91,89 USDT, Einstiegsgebühr 3,97 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,89000000 USDT, Gebühr 3,97 USDT, Ergebnis vor Gebühren 5,52 USDT, nach Gebühren -2,43 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 261,07642857 USDT aus 3 × ATR (1,62214286), Menge 29,65008941, Einsatz 7’596,65 USDT, geplantes Verlustrisiko 158,09 USDT, Einstiegsgebühr 6,84 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,89000000 USDT, Gebühr 6,83 USDT, Ergebnis vor Gebühren 9,49 USDT, nach Gebühren -4,18 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 14:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 657,30000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 628,32000000 USDT aus 3 × ATR (4,83000000), Menge 0,76474997, Einsatz 502,67 USDT, geplantes Verlustrisiko 23,05 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 662,82000000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren 4,22 USDT, nach Gebühren 3,31 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 265,94285714 USDT aus 3 × ATR (1,62214286), Menge 4,84460129, Einsatz 1’241,24 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 1,12 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,89000000 USDT, Gebühr 1,12 USDT, Ergebnis vor Gebühren 1,55 USDT, nach Gebühren -0,68 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 265,94285714 USDT aus 3 × ATR (1,62214286), Menge 9,58352218, Einsatz 2’455,39 USDT, geplantes Verlustrisiko 97,78 USDT, Einstiegsgebühr 2,21 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,89000000 USDT, Gebühr 2,21 USDT, Ergebnis vor Gebühren 3,07 USDT, nach Gebühren -1,35 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 265,94285714 USDT aus 3 × ATR (1,62214286), Menge 19,09910131, Einsatz 4’893,38 USDT, geplantes Verlustrisiko 194,86 USDT, Einstiegsgebühr 4,40 USDT.
  - Ausstieg 10.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,89000000 USDT, Gebühr 4,40 USDT, Ergebnis vor Gebühren 6,11 USDT, nach Gebühren -2,69 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 100,99500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 104,83285714 USDT aus 3 × ATR (1,27928571), Menge 12,07152334, Einsatz 1’219,16 USDT, geplantes Verlustrisiko 48,56 USDT, Einstiegsgebühr 1,10 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 347,23000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 333,32500000 USDT aus 3 × ATR (4,63500000), Menge 6,32857410, Einsatz 2’197,47 USDT, geplantes Verlustrisiko 91,88 USDT, Einstiegsgebühr 1,98 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 100,99500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 104,83285714 USDT aus 3 × ATR (1,27928571), Menge 22,83195634, Einsatz 2’305,91 USDT, geplantes Verlustrisiko 91,86 USDT, Einstiegsgebühr 2,08 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 347,23000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 333,32500000 USDT aus 3 × ATR (4,63500000), Menge 12,32468017, Einsatz 4’279,50 USDT, geplantes Verlustrisiko 178,92 USDT, Einstiegsgebühr 3,85 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 100,99500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 104,83285714 USDT aus 3 × ATR (1,27928571), Menge 32,85018167, Einsatz 3’317,70 USDT, geplantes Verlustrisiko 132,16 USDT, Einstiegsgebühr 2,99 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 100,99500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 108,67071429 USDT aus 3 × ATR (1,27928571), Menge 6,27868257, Einsatz 634,12 USDT, geplantes Verlustrisiko 49,38 USDT, Einstiegsgebühr 0,57 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 347,23000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 319,42000000 USDT aus 3 × ATR (4,63500000), Menge 3,43941441, Einsatz 1’194,27 USDT, geplantes Verlustrisiko 97,71 USDT, Einstiegsgebühr 1,07 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 100,99500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 108,67071429 USDT aus 3 × ATR (1,27928571), Menge 12,42342665, Einsatz 1’254,70 USDT, geplantes Verlustrisiko 97,70 USDT, Einstiegsgebühr 1,13 USDT.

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
