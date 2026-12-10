# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 15:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’233,04 USDT wert (2,33 %, Kursstand 10.12.2026 15:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’712,51 USDT | -2,87 % | -5,21 Pp. | 166 | 220,04 USDT | -0,52× |
| a | normal | 9’185,39 USDT | -8,15 % | -10,48 Pp. | 105 | 220,90 USDT | -2,89× |
| a | aggressiv | 8’948,25 USDT | -10,52 % | -12,85 Pp. | 74 | 254,23 USDT | -3,32× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -2,55 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -2,76 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -3,08 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’884,58 USDT | -1,15 % | 0,41 Pp. | 114 | 90,48 USDT | -0,85× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’775,66 USDT | -2,24 % | -0,68 Pp. | 97 | 123,91 USDT | -1,35× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’738,81 USDT | -2,61 % | -1,04 Pp. | 80 | 160,30 USDT | -0,86× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’007,06 USDT | 0,07 % | 1,64 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’014,12 USDT | 0,14 % | 1,71 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’028,25 USDT | 0,28 % | 1,85 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09940000 USDT (10.12.2026 15:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 59,64000000 USDT (10.12.2026 15:11 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 95,85900000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,31000000 USDT (10.12.2026 15:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 445,45000000 USDT (10.12.2026 15:11 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 349,08000000 USDT (10.12.2026 15:11 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 2,47521961. Letzter Kurs 309,49500000 USDT (10.12.2026 15:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’831,78571429 USDT, Menge 0,00015675. Letzter Kurs 26’663,50000000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,98486817. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 14:21 UTC, Stop 408,63357143 USDT, Menge 0,01289462. Letzter Kurs 430,98000000 USDT (10.12.2026 15:11 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 467,62000000 USDT, Menge 0,98934781. Letzter Kurs 457,60500000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:11 UTC, Stop 261,07642857 USDT, Menge 9,10974769. Letzter Kurs 256,21000000 USDT (10.12.2026 15:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09940000 USDT (10.12.2026 15:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 59,64000000 USDT (10.12.2026 15:11 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 95,85900000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,31000000 USDT (10.12.2026 15:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 445,45000000 USDT (10.12.2026 15:11 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,01586914. Letzter Kurs 309,49500000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,94677379. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:11 UTC, Stop 261,07642857 USDT, Menge 17,23440206. Letzter Kurs 256,21000000 USDT (10.12.2026 15:11 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,30116855. Letzter Kurs 309,49500000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 15:11 UTC, Stop 261,07642857 USDT, Menge 29,65008941. Letzter Kurs 256,21000000 USDT (10.12.2026 15:11 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 242,94500000 USDT (10.12.2026 15:11 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 59,64000000 USDT (10.12.2026 15:11 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 95,85900000 USDT (10.12.2026 15:11 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,66000000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,95820000 USDT (10.12.2026 15:11 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,31000000 USDT (10.12.2026 15:11 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 445,45000000 USDT (10.12.2026 15:11 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 349,08000000 USDT (10.12.2026 15:11 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’770,00000000 USDT (10.12.2026 15:11 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 1,27406152. Letzter Kurs 309,49500000 USDT (10.12.2026 15:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’663,50000000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,38097130. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’782,03000000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 14:21 UTC, Stop 390,64214286 USDT, Menge 1,34575681. Letzter Kurs 430,98000000 USDT (10.12.2026 15:11 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 14:21 UTC, Stop 628,32000000 USDT, Menge 0,76474997. Letzter Kurs 662,98500000 USDT (10.12.2026 15:11 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,18278575. Letzter Kurs 457,60500000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:11 UTC, Stop 265,94285714 USDT, Menge 4,84460129. Letzter Kurs 256,21000000 USDT (10.12.2026 15:11 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 95,85900000 USDT (10.12.2026 15:11 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,66000000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,31000000 USDT (10.12.2026 15:11 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’770,00000000 USDT (10.12.2026 15:11 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 2,18239661. Letzter Kurs 309,49500000 USDT (10.12.2026 15:11 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’663,50000000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 14:21 UTC, Stop 390,64214286 USDT, Menge 1,79049137. Letzter Kurs 430,98000000 USDT (10.12.2026 15:11 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 0,86435441. Letzter Kurs 457,60500000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:11 UTC, Stop 265,94285714 USDT, Menge 9,58352218. Letzter Kurs 256,21000000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’770,00000000 USDT (10.12.2026 15:11 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 4,28473310. Letzter Kurs 309,49500000 USDT (10.12.2026 15:11 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,09853988. Letzter Kurs 55,08300000 USDT (10.12.2026 15:11 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,21954916. Letzter Kurs 457,60500000 USDT (10.12.2026 15:11 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 15:11 UTC, Stop 265,94285714 USDT, Menge 19,09910131. Letzter Kurs 256,21000000 USDT (10.12.2026 15:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74900000 USDT (10.12.2026 15:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74900000 USDT (10.12.2026 15:11 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74900000 USDT (10.12.2026 15:11 UTC).

## Letzte 15 Trades

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 135,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 129,60571429 USDT aus 3 × ATR (2,01642857), Menge 7,78677645, Einsatz 1’056,32 USDT, geplantes Verlustrisiko 48,96 USDT, Einstiegsgebühr 0,95 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Stop erreicht. Kurs 128,61500000 USDT, Gebühr 0,90 USDT, Ergebnis vor Gebühren -54,82 USDT, nach Gebühren -56,67 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 94,95142857 USDT aus 3 × ATR (1,31485714), Menge 6,46433237, Einsatz 639,30 USDT, geplantes Verlustrisiko 26,63 USDT, Einstiegsgebühr 0,58 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 101,16500000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 14,67 USDT, nach Gebühren 13,50 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 14:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 355,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 367,14714286 USDT aus 3 × ATR (3,99071429), Menge 2,31755298, Einsatz 823,14 USDT, geplantes Verlustrisiko 29,25 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 349,08000000 USDT, Gebühr 0,73 USDT, Ergebnis vor Gebühren 14,13 USDT, nach Gebühren 12,66 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 135,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 129,60571429 USDT aus 3 × ATR (2,01642857), Menge 14,89867863, Einsatz 2’021,08 USDT, geplantes Verlustrisiko 93,68 USDT, Einstiegsgebühr 1,82 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Stop erreicht. Kurs 128,61500000 USDT, Gebühr 1,72 USDT, Ergebnis vor Gebühren -104,89 USDT, nach Gebühren -108,43 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 94,95142857 USDT aus 3 × ATR (1,31485714), Menge 0,19555821, Einsatz 19,34 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 101,16500000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,44 USDT, nach Gebühren 0,41 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xffd43c…251a`). Beim Folgecheck: Hyperliquid-Kurs 133,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 128,66428571 USDT aus 3 × ATR (1,61357143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Stop erreicht. Kurs 128,64500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 14:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 355,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 367,14714286 USDT aus 3 × ATR (3,99071429), Menge 1,13947008, Einsatz 404,71 USDT, geplantes Verlustrisiko 14,38 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 349,08000000 USDT, Gebühr 0,36 USDT, Ergebnis vor Gebühren 6,95 USDT, nach Gebühren 6,22 USDT.
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**
  - Einstieg 09.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 135,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 129,60571429 USDT aus 3 × ATR (2,01642857), Menge 29,48721067, Einsatz 4’000,09 USDT, geplantes Verlustrisiko 185,42 USDT, Einstiegsgebühr 3,60 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Stop erreicht. Kurs 128,61500000 USDT, Gebühr 3,41 USDT, Ergebnis vor Gebühren -207,59 USDT, nach Gebühren -214,60 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 94,95142857 USDT aus 3 × ATR (1,31485714), Menge 0,38900509, Einsatz 38,47 USDT, geplantes Verlustrisiko 1,60 USDT, Einstiegsgebühr 0,03 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 101,16500000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren 0,88 USDT, nach Gebühren 0,81 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 14:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 355,17500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 367,14714286 USDT aus 3 × ATR (3,99071429), Menge 2,79278181, Einsatz 991,93 USDT, geplantes Verlustrisiko 35,25 USDT, Einstiegsgebühr 0,89 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 349,08000000 USDT, Gebühr 0,88 USDT, Ergebnis vor Gebühren 17,02 USDT, nach Gebühren 15,25 USDT.
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 07:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 98,89600000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 91,00685714 USDT aus 3 × ATR (1,31485714), Menge 3,27483328, Einsatz 323,87 USDT, geplantes Verlustrisiko 26,40 USDT, Einstiegsgebühr 0,29 USDT.
  - Ausstieg 10.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 101,16500000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren 7,43 USDT, nach Gebühren 6,84 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 261,07642857 USDT aus 3 × ATR (1,62214286), Menge 9,10974769, Einsatz 2’334,01 USDT, geplantes Verlustrisiko 48,57 USDT, Einstiegsgebühr 2,10 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 261,07642857 USDT aus 3 × ATR (1,62214286), Menge 17,23440206, Einsatz 4’415,63 USDT, geplantes Verlustrisiko 91,89 USDT, Einstiegsgebühr 3,97 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 261,07642857 USDT aus 3 × ATR (1,62214286), Menge 29,65008941, Einsatz 7’596,65 USDT, geplantes Verlustrisiko 158,09 USDT, Einstiegsgebühr 6,84 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 256,21000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 265,94285714 USDT aus 3 × ATR (1,62214286), Menge 4,84460129, Einsatz 1’241,24 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 1,12 USDT.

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
