# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 15:21 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’240,93 USDT wert (-7,59 %, Kursstand 16.12.2026 15:21 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’351,85 USDT | 3,52 % | 11,11 Pp. | 344 | 361,58 USDT | 0,91× |
| a | normal | 8’922,19 USDT | -10,78 % | -3,19 Pp. | 252 | 361,47 USDT | -3,02× |
| a | aggressiv | 8’700,17 USDT | -13,00 % | -5,41 Pp. | 109 | 336,13 USDT | -4,47× |
| b | vorsichtig | 9’847,64 USDT | -1,52 % | 6,07 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’775,01 USDT | -2,25 % | 5,34 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’546,30 USDT | -4,54 % | 3,05 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’955,61 USDT | -0,44 % | 10,67 Pp. | 462 | 329,94 USDT | 0,36× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’674,68 USDT | -3,25 % | 7,86 Pp. | 269 | 227,04 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’480,49 USDT | -5,20 % | 5,92 Pp. | 125 | 227,28 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’150,36 USDT | 1,50 % | 12,61 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’319,37 USDT | 3,19 % | 14,30 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’783,26 USDT | 7,83 % | 18,94 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’326,46000000 USDT (16.12.2026 15:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72590000 USDT (16.12.2026 15:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52900000 USDT (16.12.2026 15:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00229700 USDT (16.12.2026 15:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04028000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09850000 USDT (16.12.2026 15:21 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06577143 USDT, Menge 6’722,38594541. Letzter Kurs 0,06840000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:16 UTC, Stop 0,11526429 USDT, Menge 8’013,66701127. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00178750 USDT, Menge 210’383,42723676. Letzter Kurs 0,00184900 USDT (16.12.2026 15:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’326,46000000 USDT (16.12.2026 15:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72590000 USDT (16.12.2026 15:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52900000 USDT (16.12.2026 15:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00229700 USDT (16.12.2026 15:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04028000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09850000 USDT (16.12.2026 15:21 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 5,39157143 USDT, Menge 0,00000000. Letzter Kurs 5,54300000 USDT (16.12.2026 15:21 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06577143 USDT, Menge 132,60987945. Letzter Kurs 0,06840000 USDT (16.12.2026 15:21 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:06 UTC, Stop 0,01173786 USDT, Menge 0,00000000. Letzter Kurs 0,01217000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:16 UTC, Stop 0,11526429 USDT, Menge 13’818,72584687. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00178750 USDT, Menge 134’531,43421304. Letzter Kurs 0,00184900 USDT (16.12.2026 15:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’326,46000000 USDT (16.12.2026 15:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72590000 USDT (16.12.2026 15:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04028000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09850000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 15:16 UTC, Stop 0,11526429 USDT, Menge 428,53941373. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’149,48000000 USDT (16.12.2026 15:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’149,48000000 USDT (16.12.2026 15:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’149,48000000 USDT (16.12.2026 15:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’326,46000000 USDT (16.12.2026 15:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72590000 USDT (16.12.2026 15:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09990000 USDT (16.12.2026 15:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52900000 USDT (16.12.2026 15:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,77000000 USDT (16.12.2026 15:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00229700 USDT (16.12.2026 15:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04028000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09850000 USDT (16.12.2026 15:21 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06070000 USDT (16.12.2026 15:21 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09280000 USDT (16.12.2026 15:21 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06640000 USDT (16.12.2026 15:21 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01093000 USDT (16.12.2026 15:21 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04398300 USDT (16.12.2026 15:21 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 14:46 UTC, Stop 0,29568571 USDT, Menge 0,00000000. Letzter Kurs 0,31780000 USDT (16.12.2026 15:21 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06294286 USDT, Menge 8’614,61461286. Letzter Kurs 0,06840000 USDT (16.12.2026 15:21 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:06 UTC, Stop 0,01119571 USDT, Menge 45’013,61073300. Letzter Kurs 0,01217000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:16 UTC, Stop 0,11142857 USDT, Menge 6’302,12382677. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:16 UTC, Stop 0,06543386 USDT, Menge 1’260,17497054. Letzter Kurs 0,07229600 USDT (16.12.2026 15:21 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00172600 USDT, Menge 393’323,88360412. Letzter Kurs 0,00184900 USDT (16.12.2026 15:21 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00500143 USDT, Menge 72’068,52593252. Letzter Kurs 0,00432000 USDT (16.12.2026 15:21 UTC).
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:21 UTC, Stop 0,05701429 USDT, Menge 5’529,22044210. Letzter Kurs 0,06280000 USDT (16.12.2026 15:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’326,46000000 USDT (16.12.2026 15:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72590000 USDT (16.12.2026 15:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09990000 USDT (16.12.2026 15:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52900000 USDT (16.12.2026 15:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,77000000 USDT (16.12.2026 15:21 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00229700 USDT (16.12.2026 15:21 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04028000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09850000 USDT (16.12.2026 15:21 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06640000 USDT (16.12.2026 15:21 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04398300 USDT (16.12.2026 15:21 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:06 UTC, Stop 0,06294286 USDT, Menge 427,02204498. Letzter Kurs 0,06840000 USDT (16.12.2026 15:21 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:16 UTC, Stop 0,11142857 USDT, Menge 7’557,86832849. Letzter Kurs 0,11880000 USDT (16.12.2026 15:21 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00172600 USDT, Menge 142’466,83512160. Letzter Kurs 0,00184900 USDT (16.12.2026 15:21 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’326,46000000 USDT (16.12.2026 15:21 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72590000 USDT (16.12.2026 15:21 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09990000 USDT (16.12.2026 15:21 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52900000 USDT (16.12.2026 15:21 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 15:21 UTC, Stop 0,00172600 USDT, Menge 870,36269454. Letzter Kurs 0,00184900 USDT (16.12.2026 15:21 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 15:21 UTC, Stop 0,10878571 USDT, Menge 0,00000000. Letzter Kurs 0,09850000 USDT (16.12.2026 15:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’149,48000000 USDT (16.12.2026 15:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,77000000 USDT (16.12.2026 15:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’149,48000000 USDT (16.12.2026 15:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,77000000 USDT (16.12.2026 15:21 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’149,48000000 USDT (16.12.2026 15:21 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,77000000 USDT (16.12.2026 15:21 UTC).

## Letzte 15 Trades

- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,89400000, Hyperliquid-Kurs 0,89210000 USDT. Stop 0,92635714 USDT aus 3 × ATR (0,01078571), Menge 435,50584766, Einsatz 389,34 USDT, geplantes Verlustrisiko 14,88 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 16.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,89500000 USDT, Gebühr 0,39 USDT, Ergebnis vor Gebühren -0,44 USDT, nach Gebühren -1,21 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,89400000, Hyperliquid-Kurs 0,89210000 USDT. Stop 0,92635714 USDT aus 3 × ATR (0,01078571), Menge 278,48784033, Einsatz 248,97 USDT, geplantes Verlustrisiko 9,52 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,89500000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -0,28 USDT, nach Gebühren -0,78 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 14:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,94000000, Hyperliquid-Kurs 84,90100000 USDT. Stop 79,03000000 USDT aus 3 × ATR (0,98500000), Menge 8,18835582, Einsatz 695,52 USDT, geplantes Verlustrisiko 49,74 USDT, Einstiegsgebühr 0,70 USDT.
  - Ausstieg 16.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,41000000 USDT, Gebühr 0,69 USDT, Ergebnis vor Gebühren -4,34 USDT, nach Gebühren -5,73 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,89400000, Hyperliquid-Kurs 0,89210000 USDT. Stop 0,95871429 USDT aus 3 × ATR (0,01078571), Menge 300,19003768, Einsatz 268,37 USDT, geplantes Verlustrisiko 19,98 USDT, Einstiegsgebühr 0,27 USDT.
  - Ausstieg 16.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,89500000 USDT, Gebühr 0,27 USDT, Ergebnis vor Gebühren -0,30 USDT, nach Gebühren -0,84 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04770000, Hyperliquid-Kurs 0,04749000 USDT. Stop 0,04221429 USDT aus 3 × ATR (0,00091429), Menge 8’930,89610175, Einsatz 426,00 USDT, geplantes Verlustrisiko 49,80 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 16.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04760000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren -0,89 USDT, nach Gebühren -1,74 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,89400000, Hyperliquid-Kurs 0,89210000 USDT. Stop 0,95871429 USDT aus 3 × ATR (0,01078571), Menge 287,20760699, Einsatz 256,76 USDT, geplantes Verlustrisiko 19,12 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 16.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,89500000 USDT, Gebühr 0,26 USDT, Ergebnis vor Gebühren -0,29 USDT, nach Gebühren -0,80 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184900, Hyperliquid-Kurs 0,00184600 USDT. Stop 0,00178750 USDT aus 3 × ATR (0,00002050), Menge 210’383,42723676, Einsatz 389,00 USDT, geplantes Verlustrisiko 13,70 USDT, Einstiegsgebühr 0,39 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184900, Hyperliquid-Kurs 0,00184600 USDT. Stop 0,00178750 USDT aus 3 × ATR (0,00002050), Menge 134’531,43421304, Einsatz 248,75 USDT, geplantes Verlustrisiko 8,76 USDT, Einstiegsgebühr 0,25 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184900, Hyperliquid-Kurs 0,00184600 USDT. Stop 0,00172600 USDT aus 3 × ATR (0,00002050), Menge 393’323,88360412, Einsatz 727,26 USDT, geplantes Verlustrisiko 49,78 USDT, Einstiegsgebühr 0,73 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00432000, Hyperliquid-Kurs 0,00430600 USDT. Stop 0,00500143 USDT aus 3 × ATR (0,00011357), Menge 72’068,52593252, Einsatz 311,34 USDT, geplantes Verlustrisiko 49,78 USDT, Einstiegsgebühr 0,31 USDT.
- **EIGEN (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06280000, Hyperliquid-Kurs 0,06270000 USDT. Stop 0,05701429 USDT aus 3 × ATR (0,00096429), Menge 5’529,22044210, Einsatz 347,24 USDT, geplantes Verlustrisiko 32,65 USDT, Einstiegsgebühr 0,35 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184900, Hyperliquid-Kurs 0,00184600 USDT. Stop 0,00172600 USDT aus 3 × ATR (0,00002050), Menge 142’466,83512160, Einsatz 263,42 USDT, geplantes Verlustrisiko 18,03 USDT, Einstiegsgebühr 0,26 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00184900, Hyperliquid-Kurs 0,00184600 USDT. Stop 0,00172600 USDT aus 3 × ATR (0,00002050), Menge 870,36269454, Einsatz 1,61 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09850000, Hyperliquid-Kurs 0,09838000 USDT. Stop 0,10878571 USDT aus 3 × ATR (0,00171429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 15:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09800000, Hyperliquid-Kurs 0,09789000 USDT. Stop 0,09285714 USDT aus 3 × ATR (0,00171429), Menge 9’708,01613458, Einsatz 951,39 USDT, geplantes Verlustrisiko 51,78 USDT, Einstiegsgebühr 0,95 USDT.
  - Ausstieg 16.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09860000 USDT, Gebühr 0,96 USDT, Ergebnis vor Gebühren 5,82 USDT, nach Gebühren 3,92 USDT.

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
