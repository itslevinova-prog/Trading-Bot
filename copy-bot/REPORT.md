# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 10.12.2026 13:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’296,04 USDT wert (2,96 %, Kursstand 10.12.2026 13:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’758,19 USDT | -2,42 % | -5,38 Pp. | 157 | 208,24 USDT | -0,32× |
| a | normal | 9’249,98 USDT | -7,50 % | -10,46 Pp. | 96 | 208,39 USDT | -2,52× |
| a | aggressiv | 9’116,93 USDT | -8,83 % | -11,79 Pp. | 66 | 233,91 USDT | -2,61× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -3,18 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -3,39 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -3,71 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’898,36 USDT | -1,02 % | -0,05 Pp. | 104 | 79,99 USDT | -1,12× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’810,43 USDT | -1,90 % | -0,93 Pp. | 90 | 111,50 USDT | -1,48× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’697,51 USDT | -3,02 % | -2,06 Pp. | 76 | 142,95 USDT | -1,22× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’004,14 USDT | 0,04 % | 1,00 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’008,27 USDT | 0,08 % | 1,04 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’016,55 USDT | 0,17 % | 1,13 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10000000 USDT (10.12.2026 13:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 59,83000000 USDT (10.12.2026 13:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,26250000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 35,51132639. Letzter Kurs 25,38000000 USDT (10.12.2026 13:31 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 446,92000000 USDT (10.12.2026 13:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 7,78677645. Letzter Kurs 132,39500000 USDT (10.12.2026 13:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 331,14857143 USDT, Menge 2,27151363. Letzter Kurs 354,35500000 USDT (10.12.2026 13:31 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 2,56517346. Letzter Kurs 322,53500000 USDT (10.12.2026 13:31 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 1,27344769. Letzter Kurs 454,58500000 USDT (10.12.2026 13:31 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 2,47521961. Letzter Kurs 307,52000000 USDT (10.12.2026 13:31 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 07:11 UTC, Stop 94,95142857 USDT, Menge 6,46433237. Letzter Kurs 98,63200000 USDT (10.12.2026 13:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’831,78571429 USDT, Menge 0,00015675. Letzter Kurs 26’610,50000000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,98486817. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 10.12.2026 10:06 UTC, Stop 451,82071429 USDT, Menge 1,72415426. Letzter Kurs 427,23500000 USDT (10.12.2026 13:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10000000 USDT (10.12.2026 13:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 59,83000000 USDT (10.12.2026 13:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,26250000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 26,56042857 USDT, Menge 68,39804783. Letzter Kurs 25,38000000 USDT (10.12.2026 13:31 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 446,92000000 USDT (10.12.2026 13:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 14,89867863. Letzter Kurs 132,39500000 USDT (10.12.2026 13:31 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 1,49797243. Letzter Kurs 322,53500000 USDT (10.12.2026 13:31 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,01921910. Letzter Kurs 454,58500000 USDT (10.12.2026 13:31 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,01586914. Letzter Kurs 307,52000000 USDT (10.12.2026 13:31 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 07:11 UTC, Stop 94,95142857 USDT, Menge 0,19555821. Letzter Kurs 98,63200000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 09:21 UTC, Stop 57,47457143 USDT, Menge 0,94677379. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 10.12.2026 10:06 UTC, Stop 451,82071429 USDT, Menge 3,20149850. Letzter Kurs 427,23500000 USDT (10.12.2026 13:31 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 13:26 UTC, Stop 648,27357143 USDT, Menge 0,00379437. Letzter Kurs 660,31000000 USDT (10.12.2026 13:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 10.12.2026 13:26 UTC, Stop 128,66428571 USDT, Menge 0,00000000. Letzter Kurs 132,27500000 USDT (10.12.2026 13:31 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/aggressiv**. Einstieg 09.12.2026 21:46 UTC, Stop 129,60571429 USDT, Menge 29,48721067. Letzter Kurs 132,39500000 USDT (10.12.2026 13:31 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 09.12.2026 22:51 UTC, Stop 343,13071429 USDT, Menge 3,23499647. Letzter Kurs 322,53500000 USDT (10.12.2026 13:31 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 443,04285714 USDT, Menge 0,02136582. Letzter Kurs 454,58500000 USDT (10.12.2026 13:31 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 285,65285714 USDT, Menge 4,30116855. Letzter Kurs 307,52000000 USDT (10.12.2026 13:31 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 10.12.2026 07:11 UTC, Stop 94,95142857 USDT, Menge 0,38900509. Letzter Kurs 98,63200000 USDT (10.12.2026 13:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/aggressiv**. Einstieg 10.12.2026 10:06 UTC, Stop 451,82071429 USDT, Menge 6,28392713. Letzter Kurs 427,23500000 USDT (10.12.2026 13:31 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 246,35500000 USDT (10.12.2026 13:31 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 59,83000000 USDT (10.12.2026 13:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,26250000 USDT (10.12.2026 13:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 47,68000000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 17:36 UTC, Stop 5,68898571 USDT, Menge 2,54726350. Letzter Kurs 6,94810000 USDT (10.12.2026 13:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 17,91534461. Letzter Kurs 25,38000000 USDT (10.12.2026 13:31 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 446,92000000 USDT (10.12.2026 13:31 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 144,87357143 USDT, Menge 1,50989459. Letzter Kurs 132,27500000 USDT (10.12.2026 13:31 UTC).
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 22:41 UTC, Stop 310,15714286 USDT, Menge 0,06635091. Letzter Kurs 354,35500000 USDT (10.12.2026 13:31 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 1,72660644. Letzter Kurs 322,53500000 USDT (10.12.2026 13:31 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00511888. Letzter Kurs 59’881,00000000 USDT (10.12.2026 13:31 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,07162032. Letzter Kurs 454,58500000 USDT (10.12.2026 13:31 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 1,27406152. Letzter Kurs 307,52000000 USDT (10.12.2026 13:31 UTC).
- **xyz:ORCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 07:11 UTC, Stop 91,00685714 USDT, Menge 3,27483328. Letzter Kurs 98,63200000 USDT (10.12.2026 13:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 26’610,50000000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,38097130. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 10.12.2026 10:06 UTC, Stop 475,99642857 USDT, Menge 0,88692884. Letzter Kurs 427,23500000 USDT (10.12.2026 13:31 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 48’076,20000000 USDT (10.12.2026 13:31 UTC).
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:26 UTC, Stop 635,15714286 USDT, Menge 1,00498193. Letzter Kurs 660,31000000 USDT (10.12.2026 13:31 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,26250000 USDT (10.12.2026 13:31 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 47,68000000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:GME (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 20:31 UTC, Stop 27,91685714 USDT, Menge 30,19012687. Letzter Kurs 25,38000000 USDT (10.12.2026 13:31 UTC).
- **xyz:AVGO (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 22:51 UTC, Stop 357,12142857 USDT, Menge 3,42778508. Letzter Kurs 322,53500000 USDT (10.12.2026 13:31 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,01038303. Letzter Kurs 59’881,00000000 USDT (10.12.2026 13:31 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 1,30270415. Letzter Kurs 454,58500000 USDT (10.12.2026 13:31 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 2,18239661. Letzter Kurs 307,52000000 USDT (10.12.2026 13:31 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 26’610,50000000 USDT (10.12.2026 13:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 10.12.2026 10:06 UTC, Stop 475,99642857 USDT, Menge 1,78841728. Letzter Kurs 427,23500000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:JP225 (Index, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 23:11 UTC, Stop 58’237,14285714 USDT, Menge 0,00046425. Letzter Kurs 59’881,00000000 USDT (10.12.2026 13:31 UTC).
- **xyz:MSFT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 05:06 UTC, Stop 432,66071429 USDT, Menge 2,53281945. Letzter Kurs 454,58500000 USDT (10.12.2026 13:31 UTC).
- **xyz:WDC (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 10.12.2026 06:31 UTC, Stop 266,55571429 USDT, Menge 4,28473310. Letzter Kurs 307,52000000 USDT (10.12.2026 13:31 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 09:21 UTC, Stop 60,65114286 USDT, Menge 0,09853988. Letzter Kurs 54,73550000 USDT (10.12.2026 13:31 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 10.12.2026 10:06 UTC, Stop 475,99642857 USDT, Menge 3,52783324. Letzter Kurs 427,23500000 USDT (10.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,75200000 USDT (10.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,75200000 USDT (10.12.2026 13:31 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,75200000 USDT (10.12.2026 13:31 UTC).

## Letzte 15 Trades

- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 13:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 259,37500000 USDT aus 3 × ATR (1,29000000), Menge 6,41906298, Einsatz 1’640,10 USDT, geplantes Verlustrisiko 27,82 USDT, Einstiegsgebühr 1,48 USDT.
  - Ausstieg 10.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 254,90000000 USDT, Gebühr 1,47 USDT, Ergebnis vor Gebühren 3,88 USDT, nach Gebühren 0,93 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 13:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 259,37500000 USDT aus 3 × ATR (1,29000000), Menge 4,07101597, Einsatz 1’040,16 USDT, geplantes Verlustrisiko 17,64 USDT, Einstiegsgebühr 0,94 USDT.
  - Ausstieg 10.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 254,90000000 USDT, Gebühr 0,93 USDT, Ergebnis vor Gebühren 2,46 USDT, nach Gebühren 0,59 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 13:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 263,24500000 USDT aus 3 × ATR (1,29000000), Menge 6,03897442, Einsatz 1’542,99 USDT, geplantes Verlustrisiko 49,56 USDT, Einstiegsgebühr 1,39 USDT.
  - Ausstieg 10.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 254,90000000 USDT, Gebühr 1,39 USDT, Ergebnis vor Gebühren 3,65 USDT, nach Gebühren 0,88 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 13:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 263,24500000 USDT aus 3 × ATR (1,29000000), Menge 11,77566285, Einsatz 3’008,74 USDT, geplantes Verlustrisiko 96,64 USDT, Einstiegsgebühr 2,71 USDT.
  - Ausstieg 10.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 254,90000000 USDT, Gebühr 2,70 USDT, Ergebnis vor Gebühren 7,12 USDT, nach Gebühren 1,71 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 13:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 255,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 263,24500000 USDT aus 3 × ATR (1,29000000), Menge 14,84269448, Einsatz 3’792,38 USDT, geplantes Verlustrisiko 121,81 USDT, Einstiegsgebühr 3,41 USDT.
  - Ausstieg 10.12.2026 13:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 254,90000000 USDT, Gebühr 3,41 USDT, Ergebnis vor Gebühren 8,98 USDT, nach Gebühren 2,16 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,39000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 648,27357143 USDT aus 3 × ATR (4,37214286), Menge 0,00379437, Einsatz 2,51 USDT, geplantes Verlustrisiko 0,05 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xffd43c…251a`). Beim Folgecheck: Hyperliquid-Kurs 133,50500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 128,66428571 USDT aus 3 × ATR (1,61357143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 13:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 661,39000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 635,15714286 USDT aus 3 × ATR (4,37214286), Menge 1,00498193, Einsatz 664,68 USDT, geplantes Verlustrisiko 27,54 USDT, Einstiegsgebühr 0,60 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 10.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 657,86000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 670,43000000 USDT aus 3 × ATR (4,19000000), Menge 1,88261516, Einsatz 1’238,50 USDT, geplantes Verlustrisiko 25,92 USDT, Einstiegsgebühr 1,11 USDT.
  - Ausstieg 10.12.2026 13:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 660,48000000 USDT, Gebühr 1,12 USDT, Ergebnis vor Gebühren -4,93 USDT, nach Gebühren -7,17 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 10.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 657,86000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 670,43000000 USDT aus 3 × ATR (4,19000000), Menge 1,59063980, Einsatz 1’046,42 USDT, geplantes Verlustrisiko 21,90 USDT, Einstiegsgebühr 0,94 USDT.
  - Ausstieg 10.12.2026 13:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 660,48000000 USDT, Gebühr 0,95 USDT, Ergebnis vor Gebühren -4,17 USDT, nach Gebühren -6,05 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 10.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 657,86000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 683,00000000 USDT aus 3 × ATR (4,19000000), Menge 1,88052341, Einsatz 1’237,12 USDT, geplantes Verlustrisiko 49,55 USDT, Einstiegsgebühr 1,11 USDT.
  - Ausstieg 10.12.2026 13:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 660,48000000 USDT, Gebühr 1,12 USDT, Ergebnis vor Gebühren -4,93 USDT, nach Gebühren -7,16 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 10.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 657,86000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 683,00000000 USDT aus 3 × ATR (4,19000000), Menge 3,72852249, Einsatz 2’452,85 USDT, geplantes Verlustrisiko 98,23 USDT, Einstiegsgebühr 2,21 USDT.
  - Ausstieg 10.12.2026 13:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 660,48000000 USDT, Gebühr 2,22 USDT, Ergebnis vor Gebühren -9,77 USDT, nach Gebühren -14,19 USDT.
- **xyz:META (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 10.12.2026 12:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 657,86000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 683,00000000 USDT aus 3 × ATR (4,19000000), Menge 4,51618652, Einsatz 2’971,02 USDT, geplantes Verlustrisiko 118,99 USDT, Einstiegsgebühr 2,67 USDT.
  - Ausstieg 10.12.2026 13:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 660,48000000 USDT, Gebühr 2,68 USDT, Ergebnis vor Gebühren -11,83 USDT, nach Gebühren -17,19 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 248,58142857 USDT aus 3 × ATR (1,90285714), Menge 1,71604028, Einsatz 436,37 USDT, geplantes Verlustrisiko 10,57 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 10.12.2026 13:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,40500000 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren 1,91 USDT, nach Gebühren 1,13 USDT.
- **xyz:AMZN (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 10.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xc22e88…67ff`). Beim Folgecheck: Hyperliquid-Kurs 254,29000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 248,58142857 USDT aus 3 × ATR (1,90285714), Menge 0,03065998, Einsatz 7,80 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 10.12.2026 13:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 255,40500000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.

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
