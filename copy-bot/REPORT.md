# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 21:51 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’425,74 USDT wert (-5,74 %, Kursstand 16.12.2026 21:51 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’317,65 USDT | 3,18 % | 8,92 Pp. | 380 | 389,31 USDT | 0,84× |
| a | normal | 8’961,88 USDT | -10,38 % | -4,64 Pp. | 292 | 375,03 USDT | -2,95× |
| a | aggressiv | 8’650,33 USDT | -13,50 % | -7,75 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’820,89 USDT | -1,79 % | 3,95 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’722,07 USDT | -2,78 % | 2,96 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’443,54 USDT | -5,56 % | 0,18 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’815,13 USDT | -1,85 % | 7,48 Pp. | 581 | 416,49 USDT | 0,14× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’645,92 USDT | -3,54 % | 5,79 Pp. | 314 | 238,54 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’406,62 USDT | -5,93 % | 3,40 Pp. | 143 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’131,71 USDT | 1,32 % | 10,65 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’281,90 USDT | 2,82 % | 12,15 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’712,47 USDT | 7,12 % | 16,46 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’351,06000000 USDT (16.12.2026 21:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72910000 USDT (16.12.2026 21:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52800000 USDT (16.12.2026 21:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00234400 USDT (16.12.2026 21:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03854000 USDT (16.12.2026 21:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11950000 USDT (16.12.2026 21:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09940000 USDT (16.12.2026 21:51 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,33100000 USDT (16.12.2026 21:51 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05306400 USDT (16.12.2026 21:51 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00193500 USDT, Menge 411’833,21709686. Letzter Kurs 0,00186900 USDT (16.12.2026 21:51 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:01 UTC, Stop 1,87407143 USDT, Menge 0,00000000. Letzter Kurs 1,80200000 USDT (16.12.2026 21:51 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 21:11 UTC, Stop 0,09055714 USDT, Menge 92,70024745. Letzter Kurs 0,09630000 USDT (16.12.2026 21:51 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 3’288,03772156. Letzter Kurs 0,00276000 USDT (16.12.2026 21:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:51 UTC, Stop 88,40857143 USDT, Menge 0,03262447. Letzter Kurs 85,01000000 USDT (16.12.2026 21:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’351,06000000 USDT (16.12.2026 21:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72910000 USDT (16.12.2026 21:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52800000 USDT (16.12.2026 21:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00234400 USDT (16.12.2026 21:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03854000 USDT (16.12.2026 21:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11950000 USDT (16.12.2026 21:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09940000 USDT (16.12.2026 21:51 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,33100000 USDT (16.12.2026 21:51 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05306400 USDT (16.12.2026 21:51 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00193500 USDT, Menge 89’008,12300566. Letzter Kurs 0,00186900 USDT (16.12.2026 21:51 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 20:56 UTC, Stop 0,96235714 USDT, Menge 0,00000000. Letzter Kurs 0,92700000 USDT (16.12.2026 21:51 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 21:11 UTC, Stop 0,09055714 USDT, Menge 79,62515243. Letzter Kurs 0,09630000 USDT (16.12.2026 21:51 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 4’195,40383249. Letzter Kurs 0,00276000 USDT (16.12.2026 21:51 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 21:46 UTC, Stop 0,01058643 USDT, Menge 0,00000000. Letzter Kurs 0,01106000 USDT (16.12.2026 21:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:51 UTC, Stop 88,40857143 USDT, Menge 0,02285261. Letzter Kurs 85,01000000 USDT (16.12.2026 21:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’351,06000000 USDT (16.12.2026 21:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72910000 USDT (16.12.2026 21:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03854000 USDT (16.12.2026 21:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11950000 USDT (16.12.2026 21:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09940000 USDT (16.12.2026 21:51 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,33100000 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’351,06000000 USDT (16.12.2026 21:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72910000 USDT (16.12.2026 21:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10010000 USDT (16.12.2026 21:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52800000 USDT (16.12.2026 21:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,28000000 USDT (16.12.2026 21:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00234400 USDT (16.12.2026 21:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03854000 USDT (16.12.2026 21:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11950000 USDT (16.12.2026 21:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09940000 USDT (16.12.2026 21:51 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04462500 USDT (16.12.2026 21:51 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,33100000 USDT (16.12.2026 21:51 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05306400 USDT (16.12.2026 21:51 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:11 UTC, Stop 0,28910000 USDT, Menge 1’763,90250033. Letzter Kurs 0,31670000 USDT (16.12.2026 21:51 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,06028571 USDT, Menge 8’151,06337028. Letzter Kurs 0,06610000 USDT (16.12.2026 21:51 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 20:46 UTC, Stop 0,07465714 USDT, Menge 8’042,78799040. Letzter Kurs 0,06890000 USDT (16.12.2026 21:51 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00199500 USDT, Menge 395’603,91683627. Letzter Kurs 0,00186900 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:06 UTC, Stop 47’273,31428571 USDT, Menge 0,00524045. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 21:11 UTC, Stop 0,08511429 USDT, Menge 130,31042379. Letzter Kurs 0,09630000 USDT (16.12.2026 21:51 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:31 UTC, Stop 0,04012714 USDT, Menge 116,02287766. Letzter Kurs 0,03185000 USDT (16.12.2026 21:51 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 175’579,91528531. Letzter Kurs 0,00276000 USDT (16.12.2026 21:51 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 21:41 UTC, Stop 0,01098714 USDT, Menge 27’872,03556683. Letzter Kurs 0,01215000 USDT (16.12.2026 21:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:51 UTC, Stop 91,80714286 USDT, Menge 3,15724939. Letzter Kurs 85,01000000 USDT (16.12.2026 21:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’351,06000000 USDT (16.12.2026 21:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72910000 USDT (16.12.2026 21:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10010000 USDT (16.12.2026 21:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52800000 USDT (16.12.2026 21:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,28000000 USDT (16.12.2026 21:51 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00234400 USDT (16.12.2026 21:51 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03854000 USDT (16.12.2026 21:51 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11950000 USDT (16.12.2026 21:51 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09940000 USDT (16.12.2026 21:51 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04462500 USDT (16.12.2026 21:51 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,33100000 USDT (16.12.2026 21:51 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00199500 USDT, Menge 97’985,28507657. Letzter Kurs 0,00186900 USDT (16.12.2026 21:51 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:01 UTC, Stop 1,94114286 USDT, Menge 0,00000000. Letzter Kurs 1,80200000 USDT (16.12.2026 21:51 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 21:11 UTC, Stop 0,08511429 USDT, Menge 173,44617953. Letzter Kurs 0,09630000 USDT (16.12.2026 21:51 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:31 UTC, Stop 0,04012714 USDT, Menge 138,13294756. Letzter Kurs 0,03185000 USDT (16.12.2026 21:51 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 5’909,16081743. Letzter Kurs 0,00276000 USDT (16.12.2026 21:51 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 21:41 UTC, Stop 0,01098714 USDT, Menge 0,67009393. Letzter Kurs 0,01215000 USDT (16.12.2026 21:51 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:51 UTC, Stop 91,80714286 USDT, Menge 0,11312649. Letzter Kurs 85,01000000 USDT (16.12.2026 21:51 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 21:51 UTC, Stop 0,11084286 USDT, Menge 0,00000000. Letzter Kurs 0,11950000 USDT (16.12.2026 21:51 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’351,06000000 USDT (16.12.2026 21:51 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72910000 USDT (16.12.2026 21:51 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10010000 USDT (16.12.2026 21:51 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52800000 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,28000000 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,28000000 USDT (16.12.2026 21:51 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’012,40000000 USDT (16.12.2026 21:51 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,28000000 USDT (16.12.2026 21:51 UTC).

## Letzte 15 Trades

- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06020000, Hyperliquid-Kurs 0,06002000 USDT. Stop 0,05773571 USDT aus 3 × ATR (0,00082143), Menge 51,46940188, Einsatz 3,10 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 21:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06020000, Hyperliquid-Kurs 0,06002000 USDT. Stop 0,05773571 USDT aus 3 × ATR (0,00082143), Menge 51,02577809, Einsatz 3,07 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 21:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06020000, Hyperliquid-Kurs 0,06002000 USDT. Stop 0,05527143 USDT aus 3 × ATR (0,00082143), Menge 4’488,79854520, Einsatz 270,23 USDT, geplantes Verlustrisiko 22,64 USDT, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 16.12.2026 21:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06000000 USDT, Gebühr 0,27 USDT, Ergebnis vor Gebühren -0,90 USDT, nach Gebühren -1,44 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06020000, Hyperliquid-Kurs 0,06002000 USDT. Stop 0,05527143 USDT aus 3 × ATR (0,00082143), Menge 168,89955839, Einsatz 10,17 USDT, geplantes Verlustrisiko 0,85 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 21:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,05 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06020000, Hyperliquid-Kurs 0,06002000 USDT. Stop 0,05527143 USDT aus 3 × ATR (0,00082143), Menge 26,91641400, Einsatz 1,62 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 21:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 21:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 85,01000000, Hyperliquid-Kurs 84,94150000 USDT. Stop 88,40857143 USDT aus 3 × ATR (1,13285714), Menge 0,03262447, Einsatz 2,77 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 21:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 85,01000000, Hyperliquid-Kurs 84,94150000 USDT. Stop 88,40857143 USDT aus 3 × ATR (1,13285714), Menge 0,02285261, Einsatz 1,94 USDT, geplantes Verlustrisiko 0,08 USDT, Einstiegsgebühr 0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 21:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 85,01000000, Hyperliquid-Kurs 84,94150000 USDT. Stop 91,80714286 USDT aus 3 × ATR (1,13285714), Menge 3,15724939, Einsatz 268,40 USDT, geplantes Verlustrisiko 22,02 USDT, Einstiegsgebühr 0,27 USDT.
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 21:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 85,01000000, Hyperliquid-Kurs 84,94150000 USDT. Stop 91,80714286 USDT aus 3 × ATR (1,13285714), Menge 0,11312649, Einsatz 9,62 USDT, geplantes Verlustrisiko 0,79 USDT, Einstiegsgebühr 0,01 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 21:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11950000, Hyperliquid-Kurs 0,11944500 USDT. Stop 0,11084286 USDT aus 3 × ATR (0,00144286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,90000000, Hyperliquid-Kurs 84,89500000 USDT. Stop 77,94000000 USDT aus 3 × ATR (1,16000000), Menge 3,08241770, Einsatz 261,70 USDT, geplantes Verlustrisiko 21,96 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 16.12.2026 21:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 85,13000000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren 0,71 USDT, nach Gebühren 0,18 USDT.
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 21:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01106000, Hyperliquid-Kurs 0,01104100 USDT. Stop 0,01058643 USDT aus 3 × ATR (0,00015786), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 21:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,11930000, Hyperliquid-Kurs 0,11915500 USDT. Stop 0,11064286 USDT aus 3 × ATR (0,00144286), Menge 2’873,33229630, Einsatz 342,79 USDT, geplantes Verlustrisiko 25,54 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 21:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,11960000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren 0,86 USDT, nach Gebühren 0,18 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 21:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01217000, Hyperliquid-Kurs 0,01218100 USDT. Stop 0,01098714 USDT aus 3 × ATR (0,00019714), Menge 27’872,03556683, Einsatz 339,20 USDT, geplantes Verlustrisiko 33,61 USDT, Einstiegsgebühr 0,34 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 21:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01217000, Hyperliquid-Kurs 0,01218100 USDT. Stop 0,01098714 USDT aus 3 × ATR (0,00019714), Menge 0,67009393, Einsatz 0,01 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.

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
