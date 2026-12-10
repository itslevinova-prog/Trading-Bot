# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 16:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’153,93 USDT wert (1,54 %, Kursstand 10.12.2026 16:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’695,30 USDT | -3,05 % | -4,59 Pp. | 171 | 228,80 USDT | -0,46× |
| a | normal | 9’190,41 USDT | -8,10 % | -9,64 Pp. | 109 | 230,85 USDT | -2,71× |
| a | aggressiv | 8’955,78 USDT | -10,44 % | -11,98 Pp. | 75 | 267,90 USDT | -3,11× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -1,75 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -1,97 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -2,29 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’841,31 USDT | -1,59 % | 0,74 Pp. | 121 | 98,98 USDT | -1,22× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’700,13 USDT | -3,00 % | -0,67 Pp. | 101 | 132,30 USDT | -1,25× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’731,97 USDT | -2,68 % | -0,35 Pp. | 82 | 169,64 USDT | -0,78× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’011,94 USDT | 0,12 % | 2,45 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’023,88 USDT | 0,24 % | 2,57 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’047,75 USDT | 0,48 % | 2,81 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09910000 USDT (10.12.2026 16:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 59,20000000 USDT (10.12.2026 16:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 93,23750000 USDT (10.12.2026 16:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,26250000 USDT (10.12.2026 16:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 443,29000000 USDT (10.12.2026 16:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 343,36000000 USDT (10.12.2026 16:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 2,47521961. Letzter Kurs 308,76500000 USDT (10.12.2026 16:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’831,78571429 USDT, Menge 0,00015675. Letzter Kurs 26’355,50000000 USDT (10.12.2026 16:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 467,62000000 USDT, Menge 0,98934781. Letzter Kurs 451,84000000 USDT (10.12.2026 16:06 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 12,07152334. Letzter Kurs 99,09100000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 250,47857143 USDT, Menge 9,12731474. Letzter Kurs 252,56000000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:26 UTC, Stop 443,71500000 USDT, Menge 0,03370867. Letzter Kurs 418,94000000 USDT (10.12.2026 16:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09910000 USDT (10.12.2026 16:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 59,20000000 USDT (10.12.2026 16:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 93,23750000 USDT (10.12.2026 16:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,26250000 USDT (10.12.2026 16:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 443,29000000 USDT (10.12.2026 16:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,01586914. Letzter Kurs 308,76500000 USDT (10.12.2026 16:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 333,32500000 USDT, Menge 6,32857410. Letzter Kurs 343,36000000 USDT (10.12.2026 16:06 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 22,83195634. Letzter Kurs 99,09100000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 15:21 UTC, Stop 250,47857143 USDT, Menge 1,37100996. Letzter Kurs 252,56000000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:26 UTC, Stop 443,71500000 USDT, Menge 0,04272457. Letzter Kurs 418,94000000 USDT (10.12.2026 16:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,30116855. Letzter Kurs 308,76500000 USDT (10.12.2026 16:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 333,32500000 USDT, Menge 12,32468017. Letzter Kurs 343,36000000 USDT (10.12.2026 16:06 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 32,85018167. Letzter Kurs 99,09100000 USDT (10.12.2026 16:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 59,20000000 USDT (10.12.2026 16:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 93,23750000 USDT (10.12.2026 16:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 46,67600000 USDT (10.12.2026 16:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,26250000 USDT (10.12.2026 16:06 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,74020000 USDT (10.12.2026 16:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 443,29000000 USDT (10.12.2026 16:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 343,36000000 USDT (10.12.2026 16:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’143,00000000 USDT (10.12.2026 16:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 1,27406152. Letzter Kurs 308,76500000 USDT (10.12.2026 16:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’355,50000000 USDT (10.12.2026 16:06 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’412,60000000 USDT (10.12.2026 16:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,18278575. Letzter Kurs 451,84000000 USDT (10.12.2026 16:06 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 6,27868257. Letzter Kurs 99,09100000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 245,61214286 USDT, Menge 4,84480256. Letzter Kurs 252,56000000 USDT (10.12.2026 16:06 UTC).
- **xyz:NOW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 78,74592857 USDT, Menge 16,81370134. Letzter Kurs 80,53000000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:26 UTC, Stop 464,77500000 USDT, Menge 1,14841079. Letzter Kurs 418,94000000 USDT (10.12.2026 16:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 93,23750000 USDT (10.12.2026 16:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 46,67600000 USDT (10.12.2026 16:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,26250000 USDT (10.12.2026 16:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’143,00000000 USDT (10.12.2026 16:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 2,18239661. Letzter Kurs 308,76500000 USDT (10.12.2026 16:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’355,50000000 USDT (10.12.2026 16:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 0,86435441. Letzter Kurs 451,84000000 USDT (10.12.2026 16:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 319,42000000 USDT, Menge 3,43941441. Letzter Kurs 343,36000000 USDT (10.12.2026 16:06 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 12,42342665. Letzter Kurs 99,09100000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 15:21 UTC, Stop 245,61214286 USDT, Menge 9,58155158. Letzter Kurs 252,56000000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:26 UTC, Stop 464,77500000 USDT, Menge 0,05462610. Letzter Kurs 418,94000000 USDT (10.12.2026 16:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,26250000 USDT (10.12.2026 16:06 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’143,00000000 USDT (10.12.2026 16:06 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 4,28473310. Letzter Kurs 308,76500000 USDT (10.12.2026 16:06 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,21954916. Letzter Kurs 451,84000000 USDT (10.12.2026 16:06 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 319,42000000 USDT, Menge 6,86710414. Letzter Kurs 343,36000000 USDT (10.12.2026 16:06 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 24,80177409. Letzter Kurs 99,09100000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 15:21 UTC, Stop 245,61214286 USDT, Menge 2,23650984. Letzter Kurs 252,56000000 USDT (10.12.2026 16:06 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 15:26 UTC, Stop 464,77500000 USDT, Menge 0,04820519. Letzter Kurs 418,94000000 USDT (10.12.2026 16:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74400000 USDT (10.12.2026 16:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74400000 USDT (10.12.2026 16:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74400000 USDT (10.12.2026 16:06 UTC).

## Letzte 15 Trades

- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 20:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,20400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 26,56042857 USDT aus 3 × ATR (0,45214286), Menge 35,51132639, Einsatz 895,03 USDT, geplantes Verlustrisiko 49,82 USDT, Einstiegsgebühr 0,81 USDT.
  - Ausstieg 10.12.2026 15:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,15600000 USDT, Gebühr 0,80 USDT, Ergebnis vor Gebühren 1,70 USDT, nach Gebühren 0,10 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 20:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,20400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 26,56042857 USDT aus 3 × ATR (0,45214286), Menge 68,39804783, Einsatz 1’723,90 USDT, geplantes Verlustrisiko 95,96 USDT, Einstiegsgebühr 1,55 USDT.
  - Ausstieg 10.12.2026 15:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,15600000 USDT, Gebühr 1,55 USDT, Ergebnis vor Gebühren 3,28 USDT, nach Gebühren 0,18 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 20:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,20400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27,91685714 USDT aus 3 × ATR (0,45214286), Menge 17,91534461, Einsatz 451,54 USDT, geplantes Verlustrisiko 49,46 USDT, Einstiegsgebühr 0,41 USDT.
  - Ausstieg 10.12.2026 15:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,15600000 USDT, Gebühr 0,41 USDT, Ergebnis vor Gebühren 0,86 USDT, nach Gebühren 0,05 USDT.
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 20:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 25,20400000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 27,91685714 USDT aus 3 × ATR (0,45214286), Menge 30,19012687, Einsatz 760,91 USDT, geplantes Verlustrisiko 83,34 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 10.12.2026 15:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 25,15600000 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren 1,45 USDT, nach Gebühren 0,08 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 09:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 54,29800000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 57,47457143 USDT aus 3 × ATR (1,05885714), Menge 0,98486817, Einsatz 53,48 USDT, geplantes Verlustrisiko 3,23 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 55,26650000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,95 USDT, nach Gebühren -1,05 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 678,59071429 USDT aus 3 × ATR (5,78357143), Menge 2,18743563, Einsatz 1’446,42 USDT, geplantes Verlustrisiko 40,59 USDT, Einstiegsgebühr 1,30 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 658,49500000 USDT, Gebühr 1,30 USDT, Ergebnis vor Gebühren 6,00 USDT, nach Gebühren 3,41 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 09:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 54,29800000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 57,47457143 USDT aus 3 × ATR (1,05885714), Menge 0,94677379, Einsatz 51,41 USDT, geplantes Verlustrisiko 3,10 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 55,26650000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,92 USDT, nach Gebühren -1,01 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 678,59071429 USDT aus 3 × ATR (5,78357143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 658,49500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 09:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 54,29800000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 60,65114286 USDT aus 3 × ATR (1,05885714), Menge 0,38097130, Einsatz 20,69 USDT, geplantes Verlustrisiko 2,46 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 55,26650000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,37 USDT, nach Gebühren -0,41 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 695,94142857 USDT aus 3 × ATR (5,78357143), Menge 1,37328974, Einsatz 908,07 USDT, geplantes Verlustrisiko 49,33 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 658,49500000 USDT, Gebühr 0,81 USDT, Ergebnis vor Gebühren 3,77 USDT, nach Gebühren 2,14 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 695,94142857 USDT aus 3 × ATR (5,78357143), Menge 0,33203736, Einsatz 219,56 USDT, geplantes Verlustrisiko 11,93 USDT, Einstiegsgebühr 0,20 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 658,49500000 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren 0,91 USDT, nach Gebühren 0,52 USDT.
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 09:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 54,29800000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 60,65114286 USDT aus 3 × ATR (1,05885714), Menge 0,09853988, Einsatz 5,35 USDT, geplantes Verlustrisiko 0,64 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 15:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 55,26650000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,10 USDT, nach Gebühren -0,11 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,71500000 USDT aus 3 × ATR (7,02000000), Menge 0,03370867, Einsatz 14,25 USDT, geplantes Verlustrisiko 0,74 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,71500000 USDT aus 3 × ATR (7,02000000), Menge 0,04272457, Einsatz 18,06 USDT, geplantes Verlustrisiko 0,93 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 464,77500000 USDT aus 3 × ATR (7,02000000), Menge 1,14841079, Einsatz 485,38 USDT, geplantes Verlustrisiko 49,29 USDT, Einstiegsgebühr 0,44 USDT.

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
