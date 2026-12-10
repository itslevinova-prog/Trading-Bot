# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 15:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’199,11 USDT wert (1,99 %, Kursstand 10.12.2026 15:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’715,49 USDT | -2,85 % | -4,84 Pp. | 168 | 226,65 USDT | -0,50× |
| a | normal | 9’208,41 USDT | -7,92 % | -9,91 Pp. | 106 | 229,26 USDT | -2,76× |
| a | aggressiv | 8’975,06 USDT | -10,25 % | -12,24 Pp. | 75 | 267,90 USDT | -3,11× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -2,21 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -2,42 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -2,74 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’858,35 USDT | -1,42 % | 0,48 Pp. | 118 | 97,74 USDT | -1,30× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’742,67 USDT | -2,57 % | -0,68 Pp. | 99 | 131,42 USDT | -1,29× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’771,09 USDT | -2,29 % | -0,39 Pp. | 81 | 169,63 USDT | -0,78× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’007,06 USDT | 0,07 % | 1,97 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’014,12 USDT | 0,14 % | 2,04 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’028,25 USDT | 0,28 % | 2,18 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09910000 USDT (10.12.2026 15:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 59,34000000 USDT (10.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 94,32900000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,31850000 USDT (10.12.2026 15:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 444,21000000 USDT (10.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 346,76500000 USDT (10.12.2026 15:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 2,47521961. Letzter Kurs 311,96000000 USDT (10.12.2026 15:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’831,78571429 USDT, Menge 0,00015675. Letzter Kurs 26’545,50000000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,98486817. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 467,62000000 USDT, Menge 0,98934781. Letzter Kurs 454,89000000 USDT (10.12.2026 15:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 12,07152334. Letzter Kurs 100,20000000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 250,47857143 USDT, Menge 9,12731474. Letzter Kurs 253,74500000 USDT (10.12.2026 15:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 678,59071429 USDT, Menge 2,18743563. Letzter Kurs 659,55500000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 15:26 UTC, Stop 443,71500000 USDT, Menge 0,03370867. Letzter Kurs 426,16000000 USDT (10.12.2026 15:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09910000 USDT (10.12.2026 15:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 59,34000000 USDT (10.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 94,32900000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,31850000 USDT (10.12.2026 15:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 444,21000000 USDT (10.12.2026 15:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,01586914. Letzter Kurs 311,96000000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,94677379. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 333,32500000 USDT, Menge 6,32857410. Letzter Kurs 346,76500000 USDT (10.12.2026 15:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 22,83195634. Letzter Kurs 100,20000000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 15:21 UTC, Stop 250,47857143 USDT, Menge 1,37100996. Letzter Kurs 253,74500000 USDT (10.12.2026 15:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:21 UTC, Stop 678,59071429 USDT, Menge 0,00000000. Letzter Kurs 659,55500000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 15:26 UTC, Stop 443,71500000 USDT, Menge 0,04272457. Letzter Kurs 426,16000000 USDT (10.12.2026 15:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,30116855. Letzter Kurs 311,96000000 USDT (10.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 333,32500000 USDT, Menge 12,32468017. Letzter Kurs 346,76500000 USDT (10.12.2026 15:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 104,83285714 USDT, Menge 32,85018167. Letzter Kurs 100,20000000 USDT (10.12.2026 15:46 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 59,34000000 USDT (10.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 94,32900000 USDT (10.12.2026 15:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,09100000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,83250000 USDT (10.12.2026 15:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,31850000 USDT (10.12.2026 15:46 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 444,21000000 USDT (10.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 346,76500000 USDT (10.12.2026 15:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’506,50000000 USDT (10.12.2026 15:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 1,27406152. Letzter Kurs 311,96000000 USDT (10.12.2026 15:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’545,50000000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,38097130. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 47’623,56000000 USDT (10.12.2026 15:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,18278575. Letzter Kurs 454,89000000 USDT (10.12.2026 15:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 6,27868257. Letzter Kurs 100,20000000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 245,61214286 USDT, Menge 4,84480256. Letzter Kurs 253,74500000 USDT (10.12.2026 15:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 695,94142857 USDT, Menge 1,37328974. Letzter Kurs 659,55500000 USDT (10.12.2026 15:46 UTC).
- **xyz:NOW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 15:21 UTC, Stop 78,74592857 USDT, Menge 16,81370134. Letzter Kurs 81,45950000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 15:26 UTC, Stop 464,77500000 USDT, Menge 1,14841079. Letzter Kurs 426,16000000 USDT (10.12.2026 15:46 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 94,32900000 USDT (10.12.2026 15:46 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,09100000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,31850000 USDT (10.12.2026 15:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’506,50000000 USDT (10.12.2026 15:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 2,18239661. Letzter Kurs 311,96000000 USDT (10.12.2026 15:46 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’545,50000000 USDT (10.12.2026 15:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 0,86435441. Letzter Kurs 454,89000000 USDT (10.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 319,42000000 USDT, Menge 3,43941441. Letzter Kurs 346,76500000 USDT (10.12.2026 15:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 12,42342665. Letzter Kurs 100,20000000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 15:21 UTC, Stop 245,61214286 USDT, Menge 9,58155158. Letzter Kurs 253,74500000 USDT (10.12.2026 15:46 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:21 UTC, Stop 695,94142857 USDT, Menge 0,33203736. Letzter Kurs 659,55500000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 15:26 UTC, Stop 464,77500000 USDT, Menge 0,05462610. Letzter Kurs 426,16000000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’506,50000000 USDT (10.12.2026 15:46 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 4,28473310. Letzter Kurs 311,96000000 USDT (10.12.2026 15:46 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,09853988. Letzter Kurs 55,27000000 USDT (10.12.2026 15:46 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 14:46 UTC, Stop 475,07500000 USDT, Menge 2,21954916. Letzter Kurs 454,89000000 USDT (10.12.2026 15:46 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 319,42000000 USDT, Menge 6,86710414. Letzter Kurs 346,76500000 USDT (10.12.2026 15:46 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 15:16 UTC, Stop 108,67071429 USDT, Menge 24,80177409. Letzter Kurs 100,20000000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 15:21 UTC, Stop 245,61214286 USDT, Menge 2,23650984. Letzter Kurs 253,74500000 USDT (10.12.2026 15:46 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 15:26 UTC, Stop 464,77500000 USDT, Menge 0,04820519. Letzter Kurs 426,16000000 USDT (10.12.2026 15:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74900000 USDT (10.12.2026 15:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74900000 USDT (10.12.2026 15:46 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74900000 USDT (10.12.2026 15:46 UTC).

## Letzte 15 Trades

- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,71500000 USDT aus 3 × ATR (7,02000000), Menge 0,03370867, Einsatz 14,25 USDT, geplantes Verlustrisiko 0,74 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 443,71500000 USDT aus 3 × ATR (7,02000000), Menge 0,04272457, Einsatz 18,06 USDT, geplantes Verlustrisiko 0,93 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 464,77500000 USDT aus 3 × ATR (7,02000000), Menge 1,14841079, Einsatz 485,38 USDT, geplantes Verlustrisiko 49,29 USDT, Einstiegsgebühr 0,44 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 464,77500000 USDT aus 3 × ATR (7,02000000), Menge 0,05462610, Einsatz 23,09 USDT, geplantes Verlustrisiko 2,34 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 15:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 422,65500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 464,77500000 USDT aus 3 × ATR (7,02000000), Menge 0,04820519, Einsatz 20,37 USDT, geplantes Verlustrisiko 2,07 USDT, Einstiegsgebühr 0,02 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 14:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 426,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 408,63357143 USDT aus 3 × ATR (5,99714286), Menge 0,01289462, Einsatz 5,50 USDT, geplantes Verlustrisiko 0,24 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 10.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 424,43000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,04 USDT.
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 251,55000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 241,21714286 USDT aus 3 × ATR (1,72214286), Menge 4,61709363, Einsatz 1’161,43 USDT, geplantes Verlustrisiko 49,76 USDT, Einstiegsgebühr 1,05 USDT.
  - Ausstieg 10.12.2026 15:21 UTC. Stop erreicht. Kurs 241,09000000 USDT, Gebühr 1,00 USDT, Ergebnis vor Gebühren -48,29 USDT, nach Gebühren -50,34 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 14:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 426,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 390,64214286 USDT aus 3 × ATR (5,99714286), Menge 1,34575681, Einsatz 574,13 USDT, geplantes Verlustrisiko 49,41 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 10.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 424,43000000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren -2,95 USDT, nach Gebühren -3,98 USDT.
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 10.12.2026 14:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 426,62500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 390,64214286 USDT aus 3 × ATR (5,99714286), Menge 1,79049137, Einsatz 763,87 USDT, geplantes Verlustrisiko 65,74 USDT, Einstiegsgebühr 0,69 USDT.
  - Ausstieg 10.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 424,43000000 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren -3,93 USDT, nach Gebühren -5,30 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,34500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 250,47857143 USDT aus 3 × ATR (1,62214286), Menge 9,12731474, Einsatz 2’330,61 USDT, geplantes Verlustrisiko 48,57 USDT, Einstiegsgebühr 2,10 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 678,59071429 USDT aus 3 × ATR (5,78357143), Menge 2,18743563, Einsatz 1’446,42 USDT, geplantes Verlustrisiko 40,59 USDT, Einstiegsgebühr 1,30 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,34500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 250,47857143 USDT aus 3 × ATR (1,62214286), Menge 1,37100996, Einsatz 350,08 USDT, geplantes Verlustrisiko 7,30 USDT, Einstiegsgebühr 0,32 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 678,59071429 USDT aus 3 × ATR (5,78357143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,34500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 245,61214286 USDT aus 3 × ATR (1,62214286), Menge 4,84480256, Einsatz 1’237,10 USDT, geplantes Verlustrisiko 49,34 USDT, Einstiegsgebühr 1,11 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,24000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 695,94142857 USDT aus 3 × ATR (5,78357143), Menge 1,37328974, Einsatz 908,07 USDT, geplantes Verlustrisiko 49,33 USDT, Einstiegsgebühr 0,82 USDT.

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
