# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 14.12.2026 08:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’129,82 USDT wert (1,30 %, Kursstand 14.12.2026 08:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’120,54 USDT | 1,21 % | -0,09 Pp. | 199 | 267,90 USDT | 0,80× |
| a | normal | 8’931,56 USDT | -10,68 % | -11,98 Pp. | 129 | 266,37 USDT | -3,45× |
| a | aggressiv | 8’329,68 USDT | -16,70 % | -18,00 Pp. | 85 | 313,83 USDT | -4,22× |
| b | vorsichtig | 9’839,29 USDT | -1,61 % | -2,91 Pp. | 10 | 33,52 USDT | -3,09× |
| b | normal | 9’742,92 USDT | -2,57 % | -3,87 Pp. | 10 | 54,56 USDT | -3,42× |
| b | aggressiv | 9’433,07 USDT | -5,67 % | -6,97 Pp. | 10 | 92,92 USDT | -5,10× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’934,26 USDT | -0,66 % | 1,90 Pp. | 162 | 130,75 USDT | -0,33× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’432,18 USDT | -5,68 % | -3,12 Pp. | 129 | 167,96 USDT | -3,41× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’051,82 USDT | -9,48 % | -6,92 Pp. | 100 | 209,34 USDT | -3,50× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’920,32 USDT | -0,80 % | 1,76 Pp. | 4 | 10,28 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’845,60 USDT | -1,54 % | 1,02 Pp. | 4 | 19,98 USDT | -11,06× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’803,07 USDT | -1,97 % | 0,59 Pp. | 6 | 31,42 USDT | -9,61× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 4’843,71969064. Letzter Kurs 0,09480000 USDT (14.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 646,08742240. Letzter Kurs 1,92300000 USDT (14.12.2026 08:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 245,19163304. Letzter Kurs 5,75700000 USDT (14.12.2026 08:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 12’915,09413323. Letzter Kurs 0,06630000 USDT (14.12.2026 08:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 581,71999584. Letzter Kurs 0,02685000 USDT (14.12.2026 08:16 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 3’572,59152186. Letzter Kurs 0,22400000 USDT (14.12.2026 08:16 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 5’095,24585442. Letzter Kurs 0,19900000 USDT (14.12.2026 08:16 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 44’004,92463727. Letzter Kurs 0,00826300 USDT (14.12.2026 08:16 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 38’709,40581924. Letzter Kurs 0,00872000 USDT (14.12.2026 08:16 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00875600 USDT, Menge 170’474,57255846. Letzter Kurs 0,00863000 USDT (14.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’484,98000000 USDT (14.12.2026 08:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 8’992,08228509. Letzter Kurs 0,09480000 USDT (14.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’199,36370193. Letzter Kurs 1,92300000 USDT (14.12.2026 08:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 323,09296369. Letzter Kurs 5,75700000 USDT (14.12.2026 08:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 24’826,50512564. Letzter Kurs 0,06630000 USDT (14.12.2026 08:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 565,28508437. Letzter Kurs 0,02685000 USDT (14.12.2026 08:16 UTC).
- **UMA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 12.12.2026 02:06 UTC, Stop 0,19814286 USDT, Menge 2’959,62967231. Letzter Kurs 0,22400000 USDT (14.12.2026 08:16 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00897171 USDT, Menge 34’070,14227589. Letzter Kurs 0,00826300 USDT (14.12.2026 08:16 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01268643 USDT, Menge 3’992,82982360. Letzter Kurs 0,00872000 USDT (14.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’484,98000000 USDT (14.12.2026 08:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,08817857 USDT, Menge 17’404,64306531. Letzter Kurs 0,09480000 USDT (14.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 1,97464286 USDT, Menge 1’367,07517158. Letzter Kurs 1,92300000 USDT (14.12.2026 08:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,37021429 USDT, Menge 0,00000000. Letzter Kurs 5,75700000 USDT (14.12.2026 08:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,06265000 USDT, Menge 13’005,31653330. Letzter Kurs 0,06630000 USDT (14.12.2026 08:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,02122929 USDT, Menge 833,75955842. Letzter Kurs 0,02685000 USDT (14.12.2026 08:16 UTC).
- **STX (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 12.12.2026 09:11 UTC, Stop 0,19261429 USDT, Menge 2’268,41361156. Letzter Kurs 0,19900000 USDT (14.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’484,98000000 USDT (14.12.2026 08:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 21,82607903. Letzter Kurs 77,09700000 USDT (14.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’889,94071429 USDT, Menge 0,05488532. Letzter Kurs 47’300,04000000 USDT (14.12.2026 08:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · b/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 78,59185714 USDT, Menge 7,48182297. Letzter Kurs 77,09700000 USDT (14.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · b/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’889,94071429 USDT, Menge 0,05254356. Letzter Kurs 47’300,04000000 USDT (14.12.2026 08:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 2’502,78828564. Letzter Kurs 0,09480000 USDT (14.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 339,30923424. Letzter Kurs 1,92300000 USDT (14.12.2026 08:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 129,14216048. Letzter Kurs 5,75700000 USDT (14.12.2026 08:16 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07648571 USDT, Menge 5’536,61417275. Letzter Kurs 0,08620000 USDT (14.12.2026 08:16 UTC).
- **ZK (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 09:11 UTC, Stop 0,00525714 USDT, Menge 102’536,27328565. Letzter Kurs 0,00581000 USDT (14.12.2026 08:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 2’347,14836896. Letzter Kurs 0,05851000 USDT (14.12.2026 08:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 6’970,66557293. Letzter Kurs 0,06630000 USDT (14.12.2026 08:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 391,43128124. Letzter Kurs 0,02685000 USDT (14.12.2026 08:16 UTC).
- **GRIFFAIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 11:11 UTC, Stop 0,00927043 USDT, Menge 70’977,03604095. Letzter Kurs 0,00826300 USDT (14.12.2026 08:16 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 19’548,35461479. Letzter Kurs 0,00872000 USDT (14.12.2026 08:16 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 91’308,75336724. Letzter Kurs 0,00863000 USDT (14.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’484,98000000 USDT (14.12.2026 08:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 4’814,18939411. Letzter Kurs 0,09480000 USDT (14.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 652,65519726. Letzter Kurs 1,92300000 USDT (14.12.2026 08:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 248,38609872. Letzter Kurs 5,75700000 USDT (14.12.2026 08:16 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 758,19332772. Letzter Kurs 0,02777000 USDT (14.12.2026 08:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 16:11 UTC, Stop 0,05035857 USDT, Menge 8’456,98360132. Letzter Kurs 0,05851000 USDT (14.12.2026 08:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 13’378,97145102. Letzter Kurs 0,06630000 USDT (14.12.2026 08:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 383,96219894. Letzter Kurs 0,02685000 USDT (14.12.2026 08:16 UTC).
- **DYM (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 12.12.2026 14:11 UTC, Stop 0,01395286 USDT, Menge 37’042,74859219. Letzter Kurs 0,00872000 USDT (14.12.2026 08:16 UTC).
- **AZTEC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 12.12.2026 15:16 UTC, Stop 0,00902600 USDT, Menge 15’575,76937971. Letzter Kurs 0,00863000 USDT (14.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’484,98000000 USDT (14.12.2026 08:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 0,07855714 USDT, Menge 9’541,10784757. Letzter Kurs 0,09480000 USDT (14.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 2,04428571 USDT, Menge 1’293,41400781. Letzter Kurs 1,92300000 USDT (14.12.2026 08:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 09:11 UTC, Stop 5,18742857 USDT, Menge 33,79568331. Letzter Kurs 5,75700000 USDT (14.12.2026 08:16 UTC).
- **ME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 13:11 UTC, Stop 0,03123714 USDT, Menge 1’240,42863329. Letzter Kurs 0,02777000 USDT (14.12.2026 08:16 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:21 UTC, Stop 0,05920000 USDT, Menge 26’679,75752394. Letzter Kurs 0,06630000 USDT (14.12.2026 08:16 UTC).
- **XPL (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 16:31 UTC, Stop 0,01965857 USDT, Menge 415,54323718. Letzter Kurs 0,02685000 USDT (14.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’484,98000000 USDT (14.12.2026 08:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 11,50714351. Letzter Kurs 83,70450000 USDT (14.12.2026 08:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 11,23183244. Letzter Kurs 77,09700000 USDT (14.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/vorsichtig**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,02891758. Letzter Kurs 47’300,04000000 USDT (14.12.2026 08:16 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/vorsichtig**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 13,29576057. Letzter Kurs 138,88000000 USDT (14.12.2026 08:16 UTC).
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 87,12278571 USDT, Menge 22,95167811. Letzter Kurs 83,70450000 USDT (14.12.2026 08:16 UTC).
- **xyz:CL (Rohstoff, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 12.12.2026 00:16 UTC, Stop 80,74071429 USDT, Menge 22,40062416. Letzter Kurs 77,09700000 USDT (14.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/normal**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,04609863. Letzter Kurs 47’300,04000000 USDT (14.12.2026 08:16 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/normal**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 26,38281531. Letzter Kurs 138,88000000 USDT (14.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · d/aggressiv**. Einstieg 13.12.2026 00:31 UTC, Stop 46’075,99142857 USDT, Menge 0,00012608. Letzter Kurs 47’300,04000000 USDT (14.12.2026 08:16 UTC).
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · d/aggressiv**. Einstieg 14.12.2026 00:16 UTC, Stop 143,87571429 USDT, Menge 49,84755459. Letzter Kurs 138,88000000 USDT (14.12.2026 08:16 UTC).

## Letzte 15 Trades

- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00723000, Hyperliquid-Kurs 0,00688500 USDT. Stop 0,00947571 USDT aus 3 × ATR (0,00037429), Menge 21’390,52109545, Einsatz 154,65 USDT, geplantes Verlustrisiko 48,39 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 14.12.2026 08:16 UTC. Drei Tage Haltedauer erreicht. Kurs 0,00488000 USDT, Gebühr 0,10 USDT, Ergebnis vor Gebühren 50,27 USDT, nach Gebühren 50,01 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 14.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xbe94f0…4a50`). Beim Folgecheck: Binance-Kurs 1’484,98000000, Hyperliquid-Kurs 1’484,75000000 USDT. Stop 1’520,81928571 USDT aus 3 × ATR (11,94642857), Menge 1,23192734, Einsatz 1’829,39 USDT, geplantes Verlustrisiko 47,85 USDT, Einstiegsgebühr 1,83 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 14.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xbe94f0…4a50`). Beim Folgecheck: Binance-Kurs 1’484,98000000, Hyperliquid-Kurs 1’484,75000000 USDT. Stop 1’520,81928571 USDT aus 3 × ATR (11,94642857), Menge 0,76274517, Einsatz 1’132,66 USDT, geplantes Verlustrisiko 29,63 USDT, Einstiegsgebühr 1,13 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 14.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xbe94f0…4a50`). Beim Folgecheck: Binance-Kurs 1’484,98000000, Hyperliquid-Kurs 1’484,75000000 USDT. Stop 1’520,81928571 USDT aus 3 × ATR (11,94642857), Menge 1,79299828, Einsatz 2’662,57 USDT, geplantes Verlustrisiko 69,65 USDT, Einstiegsgebühr 2,66 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 14.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xbe94f0…4a50`). Beim Folgecheck: Binance-Kurs 1’484,98000000, Hyperliquid-Kurs 1’484,75000000 USDT. Stop 1’556,65857143 USDT aus 3 × ATR (11,94642857), Menge 0,66483013, Einsatz 987,26 USDT, geplantes Verlustrisiko 49,68 USDT, Einstiegsgebühr 0,99 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 14.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xbe94f0…4a50`). Beim Folgecheck: Binance-Kurs 1’484,98000000, Hyperliquid-Kurs 1’484,75000000 USDT. Stop 1’556,65857143 USDT aus 3 × ATR (11,94642857), Menge 1,26258382, Einsatz 1’874,91 USDT, geplantes Verlustrisiko 94,34 USDT, Einstiegsgebühr 1,87 USDT.
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 14.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0xbe94f0…4a50`). Beim Folgecheck: Binance-Kurs 1’484,98000000, Hyperliquid-Kurs 1’484,75000000 USDT. Stop 1’556,65857143 USDT aus 3 × ATR (11,94642857), Menge 2,42382170, Einsatz 3’599,33 USDT, geplantes Verlustrisiko 181,11 USDT, Einstiegsgebühr 3,60 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03264286 USDT aus 3 × ATR (0,69671429), Menge 22,28814118, Einsatz 1’848,63 USDT, geplantes Verlustrisiko 49,95 USDT, Einstiegsgebühr 1,66 USDT.
  - Ausstieg 14.12.2026 04:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 83,86550000 USDT, Gebühr 1,68 USDT, Ergebnis vor Gebühren -20,57 USDT, nach Gebühren -23,92 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**
  - Einstieg 12.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 82,94250000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 85,03264286 USDT aus 3 × ATR (0,69671429), Menge 44,53479686, Einsatz 3’693,83 USDT, geplantes Verlustrisiko 99,82 USDT, Einstiegsgebühr 3,32 USDT.
  - Ausstieg 14.12.2026 04:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 83,86550000 USDT, Gebühr 3,36 USDT, Ergebnis vor Gebühren -41,11 USDT, nach Gebühren -47,79 USDT.
- **xyz:BRENTOIL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**
  - Einstieg 12.12.2026 05:41 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x377325…a3a6`, `0xaa8e44…876d`, `0xf20033…c917`). Beim Folgecheck: Hyperliquid-Kurs 83,00700000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 84,07521429 USDT aus 3 × ATR (0,35607143), Menge 51,24196569, Einsatz 4’253,44 USDT, geplantes Verlustrisiko 62,44 USDT, Einstiegsgebühr 3,83 USDT.
  - Ausstieg 14.12.2026 04:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 83,86550000 USDT, Gebühr 3,87 USDT, Ergebnis vor Gebühren -43,99 USDT, nach Gebühren -51,69 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/vorsichtig**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 142,13785714 USDT aus 3 × ATR (0,57928571), Menge 24,83587951, Einsatz 3’486,96 USDT, geplantes Verlustrisiko 49,48 USDT, Einstiegsgebühr 3,14 USDT.
  - Ausstieg 14.12.2026 04:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 140,57500000 USDT, Gebühr 3,14 USDT, Ergebnis vor Gebühren -4,35 USDT, nach Gebühren -10,63 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/normal**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 142,13785714 USDT aus 3 × ATR (0,57928571), Menge 21,34781336, Einsatz 2’997,23 USDT, geplantes Verlustrisiko 42,53 USDT, Einstiegsgebühr 2,70 USDT.
  - Ausstieg 14.12.2026 04:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 140,57500000 USDT, Gebühr 2,70 USDT, Ergebnis vor Gebühren -3,74 USDT, nach Gebühren -9,13 USDT.
- **xyz:EWY (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · b/aggressiv**
  - Einstieg 14.12.2026 00:16 UTC. 3 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x6a9c6c…4ebb`, `0x6cb748…ea08`, `0xb2b8a3…e298`). Beim Folgecheck: Hyperliquid-Kurs 140,40000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 142,13785714 USDT aus 3 × ATR (0,57928571), Menge 36,98705217, Einsatz 5’192,98 USDT, geplantes Verlustrisiko 73,68 USDT, Einstiegsgebühr 4,67 USDT.
  - Ausstieg 14.12.2026 04:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 140,57500000 USDT, Gebühr 4,68 USDT, Ergebnis vor Gebühren -6,47 USDT, nach Gebühren -15,83 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10505714 USDT aus 3 × ATR (0,00134286), Menge 5’180,26386132, Einsatz 502,49 USDT, geplantes Verlustrisiko 42,78 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 14.12.2026 02:41 UTC. Stop erreicht. Kurs 0,10560000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren -44,55 USDT, nach Gebühren -45,60 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 12.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09700000, Hyperliquid-Kurs 0,09691100 USDT. Stop 0,10505714 USDT aus 3 × ATR (0,00134286), Menge 9’990,54417810, Einsatz 969,08 USDT, geplantes Verlustrisiko 82,51 USDT, Einstiegsgebühr 0,97 USDT.
  - Ausstieg 14.12.2026 02:41 UTC. Stop erreicht. Kurs 0,10560000 USDT, Gebühr 1,06 USDT, Ergebnis vor Gebühren -85,92 USDT, nach Gebühren -87,94 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-14 (UTC).

- `0xbdc24f…20e9` · Kontowert 195’481,90 USD · Monatsrendite 3,19 % · Schwankung 0,01 % · 50 Trades in 30 Tagen
- `0x34808c…1b18` · Kontowert 190’222,32 USD · Monatsrendite 1,42 % · Schwankung 0,00 % · 32 Trades in 30 Tagen
- `0x6a9c6c…4ebb` · Kontowert 707’836,09 USD · Monatsrendite 1,12 % · Schwankung 0,00 % · 953 Trades in 30 Tagen
- `0xb2b8a3…e298` · Kontowert 150’377,72 USD · Monatsrendite 0,89 % · Schwankung 0,00 % · 673 Trades in 30 Tagen
- `0x6cb748…ea08` · Kontowert 111’198,99 USD · Monatsrendite 0,18 % · Schwankung 0,01 % · 424 Trades in 30 Tagen
- `0xe9e282…80a5` · Kontowert 231’802,38 USD · Monatsrendite 29,08 % · Schwankung 2,55 % · 719 Trades in 30 Tagen
- `0x6a336e…af3a` · Kontowert 211’954,98 USD · Monatsrendite 0,20 % · Schwankung 0,02 % · 34 Trades in 30 Tagen
- `0xbe94f0…4a50` · Kontowert 209’552,18 USD · Monatsrendite 4,72 % · Schwankung 0,75 % · 42 Trades in 30 Tagen
- `0x5afbef…0d42` · Kontowert 205’126,77 USD · Monatsrendite 1,63 % · Schwankung 0,28 % · 179 Trades in 30 Tagen
- `0x8c4933…8e9b` · Kontowert 228’181,56 USD · Monatsrendite 5,04 % · Schwankung 0,88 % · 36 Trades in 30 Tagen
