# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 14:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’367,47 USDT wert (-6,33 %, Kursstand 16.12.2026 14:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’276,95 USDT | 2,77 % | 9,09 Pp. | 335 | 351,66 USDT | 0,99× |
| a | normal | 8’862,03 USDT | -11,38 % | -5,05 Pp. | 241 | 350,06 USDT | -3,06× |
| a | aggressiv | 8’589,59 USDT | -14,10 % | -7,78 Pp. | 106 | 335,83 USDT | -4,47× |
| b | vorsichtig | 9’829,32 USDT | -1,71 % | 4,62 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’738,76 USDT | -2,61 % | 3,71 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’475,94 USDT | -5,24 % | 1,08 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’949,12 USDT | -0,51 % | 9,39 Pp. | 431 | 309,19 USDT | 0,41× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’599,88 USDT | -4,00 % | 5,89 Pp. | 255 | 219,89 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’343,97 USDT | -6,56 % | 3,33 Pp. | 122 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’140,51 USDT | 1,41 % | 11,30 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’299,66 USDT | 3,00 % | 12,89 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’746,81 USDT | 7,47 % | 17,36 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’366,82000000 USDT (16.12.2026 14:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73170000 USDT (16.12.2026 14:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53900000 USDT (16.12.2026 14:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231200 USDT (16.12.2026 14:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04022000 USDT (16.12.2026 14:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11950000 USDT (16.12.2026 14:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09930000 USDT (16.12.2026 14:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 5,45165802. Letzter Kurs 85,17000000 USDT (16.12.2026 14:11 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 13:31 UTC, Stop 0,68135714 USDT, Menge 1’931,96346340. Letzter Kurs 0,70200000 USDT (16.12.2026 14:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 13:56 UTC, Stop 0,05200000 USDT, Menge 65,02805492. Letzter Kurs 0,04860000 USDT (16.12.2026 14:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’366,82000000 USDT (16.12.2026 14:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73170000 USDT (16.12.2026 14:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53900000 USDT (16.12.2026 14:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231200 USDT (16.12.2026 14:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04022000 USDT (16.12.2026 14:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11950000 USDT (16.12.2026 14:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09930000 USDT (16.12.2026 14:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 88,56428571 USDT, Menge 0,14085942. Letzter Kurs 85,17000000 USDT (16.12.2026 14:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:46 UTC, Stop 5,39157143 USDT, Menge 0,00000000. Letzter Kurs 5,59300000 USDT (16.12.2026 14:11 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 13:31 UTC, Stop 0,68135714 USDT, Menge 2’721,42586835. Letzter Kurs 0,70200000 USDT (16.12.2026 14:11 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 13:36 UTC, Stop 0,11595714 USDT, Menge 0,00000000. Letzter Kurs 0,11950000 USDT (16.12.2026 14:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 13:56 UTC, Stop 0,05200000 USDT, Menge 66,91296116. Letzter Kurs 0,04860000 USDT (16.12.2026 14:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’366,82000000 USDT (16.12.2026 14:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73170000 USDT (16.12.2026 14:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04022000 USDT (16.12.2026 14:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11950000 USDT (16.12.2026 14:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09930000 USDT (16.12.2026 14:11 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 13:31 UTC, Stop 0,68135714 USDT, Menge 73,48288909. Letzter Kurs 0,70200000 USDT (16.12.2026 14:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’740,31000000 USDT (16.12.2026 14:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’740,31000000 USDT (16.12.2026 14:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’740,31000000 USDT (16.12.2026 14:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’366,82000000 USDT (16.12.2026 14:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73170000 USDT (16.12.2026 14:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10000000 USDT (16.12.2026 14:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53900000 USDT (16.12.2026 14:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,80000000 USDT (16.12.2026 14:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231200 USDT (16.12.2026 14:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04022000 USDT (16.12.2026 14:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11950000 USDT (16.12.2026 14:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09930000 USDT (16.12.2026 14:11 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06160000 USDT (16.12.2026 14:11 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09280000 USDT (16.12.2026 14:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06700000 USDT (16.12.2026 14:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 8,05528120. Letzter Kurs 85,17000000 USDT (16.12.2026 14:11 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,00371286 USDT, Menge 64’007,67685097. Letzter Kurs 0,00443000 USDT (16.12.2026 14:11 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:36 UTC, Stop 0,01018714 USDT, Menge 23’059,59202900. Letzter Kurs 0,01109000 USDT (16.12.2026 14:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04482100 USDT (16.12.2026 14:11 UTC).
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:26 UTC, Stop 0,08206443 USDT, Menge 3’520,80817102. Letzter Kurs 0,07444700 USDT (16.12.2026 14:11 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:31 UTC, Stop 0,65671429 USDT, Menge 981,69901443. Letzter Kurs 0,70200000 USDT (16.12.2026 14:11 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:41 UTC, Stop 0,00200929 USDT, Menge 2’028,30825228. Letzter Kurs 0,00187300 USDT (16.12.2026 14:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:56 UTC, Stop 0,05530000 USDT, Menge 7’420,01504050. Letzter Kurs 0,04860000 USDT (16.12.2026 14:11 UTC).
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 13:56 UTC, Stop 0,13205714 USDT, Menge 4’919,39534168. Letzter Kurs 0,12190000 USDT (16.12.2026 14:11 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 14:01 UTC, Stop 0,29738571 USDT, Menge 839,41812486. Letzter Kurs 0,31990000 USDT (16.12.2026 14:11 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 14:06 UTC, Stop 0,06360000 USDT, Menge 162,68815571. Letzter Kurs 0,06920000 USDT (16.12.2026 14:11 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 14:11 UTC, Stop 0,01338429 USDT, Menge 17’292,53978501. Letzter Kurs 0,01227000 USDT (16.12.2026 14:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’366,82000000 USDT (16.12.2026 14:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73170000 USDT (16.12.2026 14:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10000000 USDT (16.12.2026 14:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53900000 USDT (16.12.2026 14:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,80000000 USDT (16.12.2026 14:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231200 USDT (16.12.2026 14:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04022000 USDT (16.12.2026 14:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11950000 USDT (16.12.2026 14:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09930000 USDT (16.12.2026 14:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06700000 USDT (16.12.2026 14:11 UTC).
- **AAVE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:21 UTC, Stop 91,56857143 USDT, Menge 0,15235160. Letzter Kurs 85,17000000 USDT (16.12.2026 14:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04482100 USDT (16.12.2026 14:11 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 13:31 UTC, Stop 0,65671429 USDT, Menge 1’658,57822909. Letzter Kurs 0,70200000 USDT (16.12.2026 14:11 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 13:41 UTC, Stop 0,00200929 USDT, Menge 3’648,41985777. Letzter Kurs 0,00187300 USDT (16.12.2026 14:11 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 13:56 UTC, Stop 0,05530000 USDT, Menge 49,47679904. Letzter Kurs 0,04860000 USDT (16.12.2026 14:11 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 14:06 UTC, Stop 0,06360000 USDT, Menge 66,67718046. Letzter Kurs 0,06920000 USDT (16.12.2026 14:11 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 14:11 UTC, Stop 0,01338429 USDT, Menge 1’216,28903737. Letzter Kurs 0,01227000 USDT (16.12.2026 14:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’366,82000000 USDT (16.12.2026 14:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73170000 USDT (16.12.2026 14:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10000000 USDT (16.12.2026 14:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53900000 USDT (16.12.2026 14:11 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 13:31 UTC, Stop 0,65671429 USDT, Menge 2,31697245. Letzter Kurs 0,70200000 USDT (16.12.2026 14:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’740,31000000 USDT (16.12.2026 14:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,80000000 USDT (16.12.2026 14:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’740,31000000 USDT (16.12.2026 14:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,80000000 USDT (16.12.2026 14:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’740,31000000 USDT (16.12.2026 14:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,80000000 USDT (16.12.2026 14:11 UTC).

## Letzte 15 Trades

- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 13:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03295000, Hyperliquid-Kurs 0,03266200 USDT. Stop 0,04019286 USDT aus 3 × ATR (0,00120714), Menge 6’500,57645861, Einsatz 214,19 USDT, geplantes Verlustrisiko 47,56 USDT, Einstiegsgebühr 0,21 USDT.
  - Ausstieg 16.12.2026 14:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03361000 USDT, Gebühr 0,22 USDT, Ergebnis vor Gebühren -4,29 USDT, nach Gebühren -4,72 USDT.
- **CFX (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 13:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03295000, Hyperliquid-Kurs 0,03266200 USDT. Stop 0,04019286 USDT aus 3 × ATR (0,00120714), Menge 370,85083546, Einsatz 12,22 USDT, geplantes Verlustrisiko 2,71 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 14:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03361000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,24 USDT, nach Gebühren -0,27 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01227000, Hyperliquid-Kurs 0,01225800 USDT. Stop 0,01338429 USDT aus 3 × ATR (0,00018571), Menge 17’292,53978501, Einsatz 212,18 USDT, geplantes Verlustrisiko 19,71 USDT, Einstiegsgebühr 0,21 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 14:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01227000, Hyperliquid-Kurs 0,01225800 USDT. Stop 0,01338429 USDT aus 3 × ATR (0,00018571), Menge 1’216,28903737, Einsatz 14,92 USDT, geplantes Verlustrisiko 1,39 USDT, Einstiegsgebühr 0,01 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06930000, Hyperliquid-Kurs 0,06920400 USDT. Stop 0,06360000 USDT aus 3 × ATR (0,00095000), Menge 162,68815571, Einsatz 11,27 USDT, geplantes Verlustrisiko 0,95 USDT, Einstiegsgebühr 0,01 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 14:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06930000, Hyperliquid-Kurs 0,06920400 USDT. Stop 0,06360000 USDT aus 3 × ATR (0,00095000), Menge 66,67718046, Einsatz 4,62 USDT, geplantes Verlustrisiko 0,39 USDT, Einstiegsgebühr 0,00 USDT.
- **FOGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 13:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00107000, Hyperliquid-Kurs 0,00107000 USDT. Stop 0,00091143 USDT aus 3 × ATR (0,00002643), Menge 263’834,94344677, Einsatz 282,30 USDT, geplantes Verlustrisiko 42,36 USDT, Einstiegsgebühr 0,28 USDT.
  - Ausstieg 16.12.2026 14:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00106000 USDT, Gebühr 0,28 USDT, Ergebnis vor Gebühren -2,64 USDT, nach Gebühren -3,20 USDT.
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 14:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32100000, Hyperliquid-Kurs 0,32094000 USDT. Stop 0,29738571 USDT aus 3 × ATR (0,00393571), Menge 839,41812486, Einsatz 269,45 USDT, geplantes Verlustrisiko 20,34 USDT, Einstiegsgebühr 0,27 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01234000, Hyperliquid-Kurs 0,01234200 USDT. Stop 0,01180643 USDT aus 3 × ATR (0,00017786), Menge 49,01308876, Einsatz 0,60 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01231000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 13:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06917100 USDT. Stop 0,06624286 USDT aus 3 × ATR (0,00098571), Menge 37,08304797, Einsatz 2,57 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06930000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01234000, Hyperliquid-Kurs 0,01234200 USDT. Stop 0,01180643 USDT aus 3 × ATR (0,00017786), Menge 58,95052471, Einsatz 0,73 USDT, geplantes Verlustrisiko 0,03 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01231000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 13:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06917100 USDT. Stop 0,06624286 USDT aus 3 × ATR (0,00098571), Menge 36,64508075, Einsatz 2,54 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06930000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01234000, Hyperliquid-Kurs 0,01234200 USDT. Stop 0,01127286 USDT aus 3 × ATR (0,00017786), Menge 45’498,11690647, Einsatz 561,45 USDT, geplantes Verlustrisiko 49,63 USDT, Einstiegsgebühr 0,56 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01231000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren -1,36 USDT, nach Gebühren -2,49 USDT.
- **JUP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 13:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,18170000, Hyperliquid-Kurs 0,18154500 USDT. Stop 0,16712857 USDT aus 3 × ATR (0,00242857), Menge 1’713,22898684, Einsatz 311,29 USDT, geplantes Verlustrisiko 25,56 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,18110000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren -1,03 USDT, nach Gebühren -1,65 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 13:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06920000, Hyperliquid-Kurs 0,06917100 USDT. Stop 0,06328571 USDT aus 3 × ATR (0,00098571), Menge 5’445,19190416, Einsatz 376,81 USDT, geplantes Verlustrisiko 32,93 USDT, Einstiegsgebühr 0,38 USDT.
  - Ausstieg 16.12.2026 13:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06930000 USDT, Gebühr 0,38 USDT, Ergebnis vor Gebühren 0,54 USDT, nach Gebühren -0,21 USDT.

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
