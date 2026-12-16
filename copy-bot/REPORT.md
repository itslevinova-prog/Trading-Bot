# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 06:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’592,12 USDT wert (-4,08 %, Kursstand 16.12.2026 06:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’202,66 USDT | 2,03 % | 6,11 Pp. | 263 | 324,21 USDT | 1,10× |
| a | normal | 8’807,24 USDT | -11,93 % | -7,85 Pp. | 180 | 328,62 USDT | -3,21× |
| a | aggressiv | 8’429,23 USDT | -15,71 % | -11,63 Pp. | 102 | 335,41 USDT | -4,47× |
| b | vorsichtig | 9’796,81 USDT | -2,03 % | 2,05 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’674,41 USDT | -3,26 % | 0,82 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’351,03 USDT | -6,49 % | -2,41 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’965,04 USDT | -0,35 % | 7,38 Pp. | 286 | 227,41 USDT | 0,55× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’537,49 USDT | -4,63 % | 3,11 Pp. | 180 | 204,59 USDT | -1,98× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’256,36 USDT | -7,44 % | 0,30 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’110,05 USDT | 1,10 % | 8,83 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’238,28 USDT | 2,38 % | 10,12 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’628,74 USDT | 6,29 % | 14,02 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’406,44000000 USDT (16.12.2026 06:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74230000 USDT (16.12.2026 06:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54200000 USDT (16.12.2026 06:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231800 USDT (16.12.2026 06:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04247000 USDT (16.12.2026 06:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12100000 USDT (16.12.2026 06:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09990000 USDT (16.12.2026 06:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 0,37580144. Letzter Kurs 0,92300000 USDT (16.12.2026 06:11 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 28,42642857 USDT, Menge 16,99322378. Letzter Kurs 27,11000000 USDT (16.12.2026 06:11 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,91171429 USDT, Menge 0,00000000. Letzter Kurs 0,86300000 USDT (16.12.2026 06:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 65,71307631. Letzter Kurs 0,07000000 USDT (16.12.2026 06:11 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 2’783,18725745. Letzter Kurs 0,32380000 USDT (16.12.2026 06:11 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,06620000 USDT, Menge 0,00000000. Letzter Kurs 0,06300000 USDT (16.12.2026 06:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 33,76191680. Letzter Kurs 14,03750000 USDT (16.12.2026 06:11 UTC).
- **FET (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:41 UTC, Stop 0,07890000 USDT, Menge 18,11625167. Letzter Kurs 0,08170000 USDT (16.12.2026 06:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00181843 USDT, Menge 2’104,28021603. Letzter Kurs 0,00189600 USDT (16.12.2026 06:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:56 UTC, Stop 0,01175571 USDT, Menge 479,83792383. Letzter Kurs 0,01227000 USDT (16.12.2026 06:11 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 16.12.2026 06:06 UTC, Stop 0,30418214 USDT, Menge 6,40235558. Letzter Kurs 0,29107000 USDT (16.12.2026 06:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05194286 USDT, Menge 91,33606424. Letzter Kurs 0,04890000 USDT (16.12.2026 06:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04370314 USDT, Menge 0,00000000. Letzter Kurs 0,04650900 USDT (16.12.2026 06:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’406,44000000 USDT (16.12.2026 06:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74230000 USDT (16.12.2026 06:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54200000 USDT (16.12.2026 06:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231800 USDT (16.12.2026 06:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04247000 USDT (16.12.2026 06:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12100000 USDT (16.12.2026 06:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09990000 USDT (16.12.2026 06:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 4,46062169. Letzter Kurs 0,92300000 USDT (16.12.2026 06:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 61,16765752. Letzter Kurs 0,07000000 USDT (16.12.2026 06:11 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 4’888,70838938. Letzter Kurs 0,32380000 USDT (16.12.2026 06:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 24,65586686. Letzter Kurs 14,03750000 USDT (16.12.2026 06:11 UTC).
- **FET (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:41 UTC, Stop 0,07890000 USDT, Menge 5,24699917. Letzter Kurs 0,08170000 USDT (16.12.2026 06:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00181843 USDT, Menge 3’556,88805548. Letzter Kurs 0,00189600 USDT (16.12.2026 06:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:56 UTC, Stop 0,01175571 USDT, Menge 817,18331912. Letzter Kurs 0,01227000 USDT (16.12.2026 06:11 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 16.12.2026 06:06 UTC, Stop 0,30418214 USDT, Menge 11,16510689. Letzter Kurs 0,29107000 USDT (16.12.2026 06:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05194286 USDT, Menge 125,73571083. Letzter Kurs 0,04890000 USDT (16.12.2026 06:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’406,44000000 USDT (16.12.2026 06:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74230000 USDT (16.12.2026 06:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04247000 USDT (16.12.2026 06:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12100000 USDT (16.12.2026 06:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09990000 USDT (16.12.2026 06:11 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 162,32825576. Letzter Kurs 0,32380000 USDT (16.12.2026 06:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’789,29000000 USDT (16.12.2026 06:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’789,29000000 USDT (16.12.2026 06:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’789,29000000 USDT (16.12.2026 06:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’406,44000000 USDT (16.12.2026 06:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74230000 USDT (16.12.2026 06:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09690000 USDT (16.12.2026 06:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54200000 USDT (16.12.2026 06:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,27000000 USDT (16.12.2026 06:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231800 USDT (16.12.2026 06:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04247000 USDT (16.12.2026 06:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12100000 USDT (16.12.2026 06:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09990000 USDT (16.12.2026 06:11 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01688000 USDT (16.12.2026 06:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,87228571 USDT, Menge 824,86591191. Letzter Kurs 0,92300000 USDT (16.12.2026 06:11 UTC).
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,03977857 USDT, Menge 1’763,16282381. Letzter Kurs 0,04385000 USDT (16.12.2026 06:11 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 29,54285714 USDT, Menge 21,72336028. Letzter Kurs 27,11000000 USDT (16.12.2026 06:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 9,57894062. Letzter Kurs 0,07000000 USDT (16.12.2026 06:11 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,35101429 USDT, Menge 1’881,15920674. Letzter Kurs 0,32380000 USDT (16.12.2026 06:11 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,06860000 USDT, Menge 6’427,81586150. Letzter Kurs 0,06300000 USDT (16.12.2026 06:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 54,66478723. Letzter Kurs 14,03750000 USDT (16.12.2026 06:11 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 0,05762857 USDT, Menge 719,81505963. Letzter Kurs 0,06370000 USDT (16.12.2026 06:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:36 UTC, Stop 0,08701429 USDT, Menge 1’882,95214703. Letzter Kurs 0,09970000 USDT (16.12.2026 06:11 UTC).
- **FIL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:36 UTC, Stop 0,42528571 USDT, Menge 0,00000000. Letzter Kurs 0,38450000 USDT (16.12.2026 06:11 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:41 UTC, Stop 0,07560000 USDT, Menge 18,48680418. Letzter Kurs 0,08170000 USDT (16.12.2026 06:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00174386 USDT, Menge 3’399,91822845. Letzter Kurs 0,00189600 USDT (16.12.2026 06:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:56 UTC, Stop 0,01124143 USDT, Menge 8’757,04584726. Letzter Kurs 0,01227000 USDT (16.12.2026 06:11 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:06 UTC, Stop 0,31654429 USDT, Menge 795,90788026. Letzter Kurs 0,29107000 USDT (16.12.2026 06:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05498571 USDT, Menge 8’050,18918357. Letzter Kurs 0,04890000 USDT (16.12.2026 06:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04089729 USDT, Menge 2’495,70256682. Letzter Kurs 0,04650900 USDT (16.12.2026 06:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’406,44000000 USDT (16.12.2026 06:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74230000 USDT (16.12.2026 06:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09690000 USDT (16.12.2026 06:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54200000 USDT (16.12.2026 06:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,27000000 USDT (16.12.2026 06:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231800 USDT (16.12.2026 06:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04247000 USDT (16.12.2026 06:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12100000 USDT (16.12.2026 06:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09990000 USDT (16.12.2026 06:11 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 12,93106847. Letzter Kurs 0,07000000 USDT (16.12.2026 06:11 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 05:16 UTC, Stop 0,35101429 USDT, Menge 2’634,24144858. Letzter Kurs 0,32380000 USDT (16.12.2026 06:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 23,74747730. Letzter Kurs 14,03750000 USDT (16.12.2026 06:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:36 UTC, Stop 0,08701429 USDT, Menge 1,58156791. Letzter Kurs 0,09970000 USDT (16.12.2026 06:11 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:41 UTC, Stop 0,07560000 USDT, Menge 30,17830921. Letzter Kurs 0,08170000 USDT (16.12.2026 06:11 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00174386 USDT, Menge 5’341,01566894. Letzter Kurs 0,00189600 USDT (16.12.2026 06:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:56 UTC, Stop 0,01124143 USDT, Menge 535,26969013. Letzter Kurs 0,01227000 USDT (16.12.2026 06:11 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 16.12.2026 06:06 UTC, Stop 0,31654429 USDT, Menge 8,94871514. Letzter Kurs 0,29107000 USDT (16.12.2026 06:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05498571 USDT, Menge 102,51782121. Letzter Kurs 0,04890000 USDT (16.12.2026 06:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’406,44000000 USDT (16.12.2026 06:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74230000 USDT (16.12.2026 06:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09690000 USDT (16.12.2026 06:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54200000 USDT (16.12.2026 06:11 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · c/aggressiv**. Einstieg 16.12.2026 06:06 UTC, Stop 0,31654429 USDT, Menge 0,76634967. Letzter Kurs 0,29107000 USDT (16.12.2026 06:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’789,29000000 USDT (16.12.2026 06:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,27000000 USDT (16.12.2026 06:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’789,29000000 USDT (16.12.2026 06:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,27000000 USDT (16.12.2026 06:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’789,29000000 USDT (16.12.2026 06:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,27000000 USDT (16.12.2026 06:11 UTC).

## Letzte 15 Trades

- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06680000, Hyperliquid-Kurs 0,06660000 USDT. Stop 0,06476429 USDT aus 3 × ATR (0,00067857), Menge 21,11731438, Einsatz 1,41 USDT, geplantes Verlustrisiko 0,05 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06720000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,01 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00292200 USDT. Stop 0,00277857 USDT aus 3 × ATR (0,00004714), Menge 1’022,62068507, Einsatz 2,99 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00294000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,01 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 02:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06680000, Hyperliquid-Kurs 0,06660000 USDT. Stop 0,06476429 USDT aus 3 × ATR (0,00067857), Menge 59,73789274, Einsatz 3,99 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06720000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,02 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00292200 USDT. Stop 0,00277857 USDT aus 3 × ATR (0,00004714), Menge 701,88085616, Einsatz 2,05 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00294000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,01 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00292200 USDT. Stop 0,00263714 USDT aus 3 × ATR (0,00004714), Menge 172’518,00103698, Einsatz 503,75 USDT, geplantes Verlustrisiko 49,76 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00294000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 3,45 USDT, nach Gebühren 2,44 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 02:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06680000, Hyperliquid-Kurs 0,06660000 USDT. Stop 0,06272857 USDT aus 3 × ATR (0,00067857), Menge 17,99340370, Einsatz 1,20 USDT, geplantes Verlustrisiko 0,08 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06720000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,00 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00292200 USDT. Stop 0,00263714 USDT aus 3 × ATR (0,00004714), Menge 1’455,26356017, Einsatz 4,25 USDT, geplantes Verlustrisiko 0,42 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00294000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 06:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04890000, Hyperliquid-Kurs 0,04877000 USDT. Stop 0,05194286 USDT aus 3 × ATR (0,00101429), Menge 91,33606424, Einsatz 4,47 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,00 USDT.
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 06:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04650900 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04370314 USDT aus 3 × ATR (0,00093529), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 06:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04890000, Hyperliquid-Kurs 0,04877000 USDT. Stop 0,05194286 USDT aus 3 × ATR (0,00101429), Menge 125,73571083, Einsatz 6,15 USDT, geplantes Verlustrisiko 0,40 USDT, Einstiegsgebühr 0,01 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 06:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04890000, Hyperliquid-Kurs 0,04877000 USDT. Stop 0,05498571 USDT aus 3 × ATR (0,00101429), Menge 8’050,18918357, Einsatz 393,65 USDT, geplantes Verlustrisiko 49,83 USDT, Einstiegsgebühr 0,39 USDT.
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 06:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04650900 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04089729 USDT aus 3 × ATR (0,00093529), Menge 2’495,70256682, Einsatz 116,07 USDT, geplantes Verlustrisiko 14,10 USDT, Einstiegsgebühr 0,05 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 06:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04890000, Hyperliquid-Kurs 0,04877000 USDT. Stop 0,05498571 USDT aus 3 × ATR (0,00101429), Menge 102,51782121, Einsatz 5,01 USDT, geplantes Verlustrisiko 0,63 USDT, Einstiegsgebühr 0,01 USDT.
- **CASHCAT (Krypto, Hyperliquid), fallend · a/normal**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04672600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,04950721 USDT aus 3 × ATR (0,00092707), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04667100 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **CASHCAT (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04672600 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,05228843 USDT aus 3 × ATR (0,00092707), Menge 5’029,08038006, Einsatz 234,99 USDT, geplantes Verlustrisiko 28,20 USDT, Einstiegsgebühr 0,11 USDT.
  - Ausstieg 16.12.2026 06:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04667100 USDT, Gebühr 0,11 USDT, Ergebnis vor Gebühren 0,28 USDT, nach Gebühren 0,07 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-16 (UTC).

- `0x94fe35…eb38` · Kontowert 168’928,69 USD · Monatsrendite 52,80 % · Schwankung 0,01 % · 109 Trades in 30 Tagen
- `0xd7fc41…1f1d` · Kontowert 458’643,79 USD · Monatsrendite 0,64 % · Schwankung 0,00 % · 61 Trades in 30 Tagen
- `0x135442…117c` · Kontowert 110’038,70 USD · Monatsrendite 1,60 % · Schwankung 0,05 % · 97 Trades in 30 Tagen
- `0x7a1042…4481` · Kontowert 379’767,37 USD · Monatsrendite 19,90 % · Schwankung 1,23 % · 674 Trades in 30 Tagen
- `0xefd5b7…f140` · Kontowert 1’083’478,07 USD · Monatsrendite 11,09 % · Schwankung 1,19 % · 77 Trades in 30 Tagen
- `0xae4dfc…0db9` · Kontowert 1’117’521,94 USD · Monatsrendite 10,29 % · Schwankung 1,21 % · 898 Trades in 30 Tagen
- `0x3fa3ab…5b92` · Kontowert 200’271,02 USD · Monatsrendite 0,15 % · Schwankung 0,02 % · 93 Trades in 30 Tagen
- `0xc916ba…1954` · Kontowert 1’449’781,77 USD · Monatsrendite 2,44 % · Schwankung 0,34 % · 53 Trades in 30 Tagen
- `0x18f857…b1df` · Kontowert 491’179,18 USD · Monatsrendite 4,86 % · Schwankung 0,87 % · 81 Trades in 30 Tagen
- `0x701919…bd36` · Kontowert 867’123,64 USD · Monatsrendite 6,07 % · Schwankung 1,20 % · 1668 Trades in 30 Tagen
