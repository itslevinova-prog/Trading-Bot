# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 06:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’564,67 USDT wert (-4,35 %, Kursstand 16.12.2026 06:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’228,57 USDT | 2,29 % | 6,64 Pp. | 265 | 324,23 USDT | 1,10× |
| a | normal | 8’826,14 USDT | -11,74 % | -7,39 Pp. | 182 | 328,64 USDT | -3,20× |
| a | aggressiv | 8’449,71 USDT | -15,50 % | -11,15 Pp. | 102 | 335,41 USDT | -4,47× |
| b | vorsichtig | 9’800,78 USDT | -1,99 % | 2,36 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’682,27 USDT | -3,18 % | 1,18 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’366,29 USDT | -6,34 % | -1,98 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’977,45 USDT | -0,23 % | 7,77 Pp. | 289 | 227,72 USDT | 0,55× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’555,44 USDT | -4,45 % | 3,55 Pp. | 182 | 204,61 USDT | -1,98× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’270,62 USDT | -7,29 % | 0,70 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’111,30 USDT | 1,11 % | 9,11 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’240,75 USDT | 2,41 % | 10,40 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’633,00 USDT | 6,33 % | 14,33 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’402,93000000 USDT (16.12.2026 06:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74080000 USDT (16.12.2026 06:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54200000 USDT (16.12.2026 06:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231200 USDT (16.12.2026 06:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04201000 USDT (16.12.2026 06:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12070000 USDT (16.12.2026 06:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09910000 USDT (16.12.2026 06:16 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 0,37580144. Letzter Kurs 0,92100000 USDT (16.12.2026 06:16 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 28,42642857 USDT, Menge 16,99322378. Letzter Kurs 27,10000000 USDT (16.12.2026 06:16 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:46 UTC, Stop 0,91171429 USDT, Menge 0,00000000. Letzter Kurs 0,86100000 USDT (16.12.2026 06:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 65,71307631. Letzter Kurs 0,07010000 USDT (16.12.2026 06:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 2’783,18725745. Letzter Kurs 0,32320000 USDT (16.12.2026 06:16 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,06620000 USDT, Menge 0,00000000. Letzter Kurs 0,06290000 USDT (16.12.2026 06:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 33,76191680. Letzter Kurs 14,03650000 USDT (16.12.2026 06:16 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00181843 USDT, Menge 2’104,28021603. Letzter Kurs 0,00189300 USDT (16.12.2026 06:16 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 16.12.2026 06:06 UTC, Stop 0,30418214 USDT, Menge 6,40235558. Letzter Kurs 0,29091000 USDT (16.12.2026 06:16 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05194286 USDT, Menge 91,33606424. Letzter Kurs 0,04880000 USDT (16.12.2026 06:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04370314 USDT, Menge 0,00000000. Letzter Kurs 0,04665700 USDT (16.12.2026 06:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 06:16 UTC, Stop 0,06910000 USDT, Menge 109,80439348. Letzter Kurs 0,06730000 USDT (16.12.2026 06:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’402,93000000 USDT (16.12.2026 06:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74080000 USDT (16.12.2026 06:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54200000 USDT (16.12.2026 06:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231200 USDT (16.12.2026 06:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04201000 USDT (16.12.2026 06:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12070000 USDT (16.12.2026 06:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09910000 USDT (16.12.2026 06:16 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 4,46062169. Letzter Kurs 0,92100000 USDT (16.12.2026 06:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07355000 USDT, Menge 61,16765752. Letzter Kurs 0,07010000 USDT (16.12.2026 06:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 4’888,70838938. Letzter Kurs 0,32320000 USDT (16.12.2026 06:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 24,65586686. Letzter Kurs 14,03650000 USDT (16.12.2026 06:16 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00181843 USDT, Menge 3’556,88805548. Letzter Kurs 0,00189300 USDT (16.12.2026 06:16 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 16.12.2026 06:06 UTC, Stop 0,30418214 USDT, Menge 11,16510689. Letzter Kurs 0,29091000 USDT (16.12.2026 06:16 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05194286 USDT, Menge 125,73571083. Letzter Kurs 0,04880000 USDT (16.12.2026 06:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 06:16 UTC, Stop 0,06910000 USDT, Menge 155,93975780. Letzter Kurs 0,06730000 USDT (16.12.2026 06:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’402,93000000 USDT (16.12.2026 06:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74080000 USDT (16.12.2026 06:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04201000 USDT (16.12.2026 06:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12070000 USDT (16.12.2026 06:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09910000 USDT (16.12.2026 06:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 162,32825576. Letzter Kurs 0,32320000 USDT (16.12.2026 06:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’661,15000000 USDT (16.12.2026 06:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’661,15000000 USDT (16.12.2026 06:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’661,15000000 USDT (16.12.2026 06:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’402,93000000 USDT (16.12.2026 06:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74080000 USDT (16.12.2026 06:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09690000 USDT (16.12.2026 06:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54200000 USDT (16.12.2026 06:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,36000000 USDT (16.12.2026 06:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231200 USDT (16.12.2026 06:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04201000 USDT (16.12.2026 06:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12070000 USDT (16.12.2026 06:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09910000 USDT (16.12.2026 06:16 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01684000 USDT (16.12.2026 06:16 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,87228571 USDT, Menge 824,86591191. Letzter Kurs 0,92100000 USDT (16.12.2026 06:16 UTC).
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,03977857 USDT, Menge 1’763,16282381. Letzter Kurs 0,04394000 USDT (16.12.2026 06:16 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 29,54285714 USDT, Menge 21,72336028. Letzter Kurs 27,10000000 USDT (16.12.2026 06:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 9,57894062. Letzter Kurs 0,07010000 USDT (16.12.2026 06:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,35101429 USDT, Menge 1’881,15920674. Letzter Kurs 0,32320000 USDT (16.12.2026 06:16 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,06860000 USDT, Menge 6’427,81586150. Letzter Kurs 0,06290000 USDT (16.12.2026 06:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 54,66478723. Letzter Kurs 14,03650000 USDT (16.12.2026 06:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:36 UTC, Stop 0,08701429 USDT, Menge 1’882,95214703. Letzter Kurs 0,09960000 USDT (16.12.2026 06:16 UTC).
- **FIL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:36 UTC, Stop 0,42528571 USDT, Menge 0,00000000. Letzter Kurs 0,38360000 USDT (16.12.2026 06:16 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00174386 USDT, Menge 3’399,91822845. Letzter Kurs 0,00189300 USDT (16.12.2026 06:16 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:06 UTC, Stop 0,31654429 USDT, Menge 795,90788026. Letzter Kurs 0,29091000 USDT (16.12.2026 06:16 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05498571 USDT, Menge 8’050,18918357. Letzter Kurs 0,04880000 USDT (16.12.2026 06:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04089729 USDT, Menge 2’495,70256682. Letzter Kurs 0,04665700 USDT (16.12.2026 06:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:16 UTC, Stop 0,07090000 USDT, Menge 2’288,82545030. Letzter Kurs 0,06730000 USDT (16.12.2026 06:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’402,93000000 USDT (16.12.2026 06:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74080000 USDT (16.12.2026 06:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09690000 USDT (16.12.2026 06:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54200000 USDT (16.12.2026 06:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,36000000 USDT (16.12.2026 06:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231200 USDT (16.12.2026 06:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04201000 USDT (16.12.2026 06:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12070000 USDT (16.12.2026 06:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09910000 USDT (16.12.2026 06:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 04:56 UTC, Stop 0,07700000 USDT, Menge 12,93106847. Letzter Kurs 0,07010000 USDT (16.12.2026 06:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 05:16 UTC, Stop 0,35101429 USDT, Menge 2’634,24144858. Letzter Kurs 0,32320000 USDT (16.12.2026 06:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 23,74747730. Letzter Kurs 14,03650000 USDT (16.12.2026 06:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:36 UTC, Stop 0,08701429 USDT, Menge 1,58156791. Letzter Kurs 0,09960000 USDT (16.12.2026 06:16 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 05:46 UTC, Stop 0,00174386 USDT, Menge 5’341,01566894. Letzter Kurs 0,00189300 USDT (16.12.2026 06:16 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 16.12.2026 06:06 UTC, Stop 0,31654429 USDT, Menge 8,94871514. Letzter Kurs 0,29091000 USDT (16.12.2026 06:16 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:11 UTC, Stop 0,05498571 USDT, Menge 102,51782121. Letzter Kurs 0,04880000 USDT (16.12.2026 06:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:16 UTC, Stop 0,07090000 USDT, Menge 111,64717632. Letzter Kurs 0,06730000 USDT (16.12.2026 06:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’402,93000000 USDT (16.12.2026 06:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74080000 USDT (16.12.2026 06:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09690000 USDT (16.12.2026 06:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54200000 USDT (16.12.2026 06:16 UTC).
- **GRASS (Krypto, Hyperliquid), fallend · c/aggressiv**. Einstieg 16.12.2026 06:06 UTC, Stop 0,31654429 USDT, Menge 0,76634967. Letzter Kurs 0,29091000 USDT (16.12.2026 06:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’661,15000000 USDT (16.12.2026 06:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,36000000 USDT (16.12.2026 06:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’661,15000000 USDT (16.12.2026 06:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,36000000 USDT (16.12.2026 06:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’661,15000000 USDT (16.12.2026 06:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,36000000 USDT (16.12.2026 06:16 UTC).

## Letzte 15 Trades

- **FET (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,08220000, Hyperliquid-Kurs 0,08222100 USDT. Stop 0,07890000 USDT aus 3 × ATR (0,00110000), Menge 18,11625167, Einsatz 1,49 USDT, geplantes Verlustrisiko 0,06 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,08180000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01227000, Hyperliquid-Kurs 0,01226600 USDT. Stop 0,01175571 USDT aus 3 × ATR (0,00017143), Menge 479,83792383, Einsatz 5,89 USDT, geplantes Verlustrisiko 0,26 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01233000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **FET (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,08220000, Hyperliquid-Kurs 0,08222100 USDT. Stop 0,07890000 USDT aus 3 × ATR (0,00110000), Menge 5,24699917, Einsatz 0,43 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,08180000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 05:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01227000, Hyperliquid-Kurs 0,01226600 USDT. Stop 0,01175571 USDT aus 3 × ATR (0,00017143), Menge 817,18331912, Einsatz 10,03 USDT, geplantes Verlustrisiko 0,44 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01233000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,05 USDT, nach Gebühren 0,03 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06410000, Hyperliquid-Kurs 0,06400000 USDT. Stop 0,05762857 USDT aus 3 × ATR (0,00107857), Menge 719,81505963, Einsatz 46,14 USDT, geplantes Verlustrisiko 4,75 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06370000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,29 USDT, nach Gebühren -0,38 USDT.
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,08220000, Hyperliquid-Kurs 0,08222100 USDT. Stop 0,07560000 USDT aus 3 × ATR (0,00110000), Menge 18,48680418, Einsatz 1,52 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,08180000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01227000, Hyperliquid-Kurs 0,01226600 USDT. Stop 0,01124143 USDT aus 3 × ATR (0,00017143), Menge 8’757,04584726, Einsatz 107,45 USDT, geplantes Verlustrisiko 9,21 USDT, Einstiegsgebühr 0,11 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01233000 USDT, Gebühr 0,11 USDT, Ergebnis vor Gebühren 0,53 USDT, nach Gebühren 0,31 USDT.
- **FET (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,08220000, Hyperliquid-Kurs 0,08222100 USDT. Stop 0,07560000 USDT aus 3 × ATR (0,00110000), Menge 30,17830921, Einsatz 2,48 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,08180000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01227000, Hyperliquid-Kurs 0,01226600 USDT. Stop 0,01124143 USDT aus 3 × ATR (0,00017143), Menge 535,26969013, Einsatz 6,57 USDT, geplantes Verlustrisiko 0,56 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 06:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01233000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 06:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06730000, Hyperliquid-Kurs 0,06700000 USDT. Stop 0,06910000 USDT aus 3 × ATR (0,00060000), Menge 109,80439348, Einsatz 7,39 USDT, geplantes Verlustrisiko 0,21 USDT, Einstiegsgebühr 0,01 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 06:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06730000, Hyperliquid-Kurs 0,06700000 USDT. Stop 0,06910000 USDT aus 3 × ATR (0,00060000), Menge 155,93975780, Einsatz 10,49 USDT, geplantes Verlustrisiko 0,30 USDT, Einstiegsgebühr 0,01 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 06:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06730000, Hyperliquid-Kurs 0,06700000 USDT. Stop 0,07090000 USDT aus 3 × ATR (0,00060000), Menge 2’288,82545030, Einsatz 154,04 USDT, geplantes Verlustrisiko 8,56 USDT, Einstiegsgebühr 0,15 USDT.
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 06:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06730000, Hyperliquid-Kurs 0,06700000 USDT. Stop 0,07090000 USDT aus 3 × ATR (0,00060000), Menge 111,64717632, Einsatz 7,51 USDT, geplantes Verlustrisiko 0,42 USDT, Einstiegsgebühr 0,01 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06680000, Hyperliquid-Kurs 0,06660000 USDT. Stop 0,06476429 USDT aus 3 × ATR (0,00067857), Menge 21,11731438, Einsatz 1,41 USDT, geplantes Verlustrisiko 0,05 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06720000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,01 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00292200 USDT. Stop 0,00277857 USDT aus 3 × ATR (0,00004714), Menge 1’022,62068507, Einsatz 2,99 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00294000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,01 USDT.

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
