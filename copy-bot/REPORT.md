# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 00:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’546,45 USDT wert (-4,54 %, Kursstand 16.12.2026 00:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’299,93 USDT | 3,00 % | 7,53 Pp. | 213 | 293,41 USDT | 1,31× |
| a | normal | 8’850,06 USDT | -11,50 % | -6,96 Pp. | 141 | 297,74 USDT | -3,51× |
| a | aggressiv | 8’443,80 USDT | -15,56 % | -11,03 Pp. | 94 | 334,55 USDT | -4,49× |
| b | vorsichtig | 9’803,42 USDT | -1,97 % | 2,57 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’687,49 USDT | -3,13 % | 1,41 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’376,42 USDT | -6,24 % | -1,70 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’140,88 USDT | 1,41 % | 9,58 Pp. | 175 | 146,76 USDT | 1,27× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’620,03 USDT | -3,80 % | 4,37 Pp. | 140 | 186,18 USDT | -2,13× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’315,11 USDT | -6,85 % | 1,32 Pp. | 107 | 227,24 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’124,59 USDT | 1,25 % | 9,42 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’267,74 USDT | 2,68 % | 10,85 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’687,07 USDT | 6,87 % | 15,04 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’390,44000000 USDT (16.12.2026 00:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74210000 USDT (16.12.2026 00:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53600000 USDT (16.12.2026 00:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00232400 USDT (16.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04441000 USDT (16.12.2026 00:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12020000 USDT (16.12.2026 00:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09700000 USDT (16.12.2026 00:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00192286 USDT, Menge 729’221,51250259. Letzter Kurs 0,00185600 USDT (16.12.2026 00:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,04554286 USDT, Menge 11’936,14958071. Letzter Kurs 0,04790000 USDT (16.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’390,44000000 USDT (16.12.2026 00:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74210000 USDT (16.12.2026 00:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53600000 USDT (16.12.2026 00:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00232400 USDT (16.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04441000 USDT (16.12.2026 00:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12020000 USDT (16.12.2026 00:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09700000 USDT (16.12.2026 00:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00192286 USDT, Menge 1’087’016,04571010. Letzter Kurs 0,00185600 USDT (16.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’390,44000000 USDT (16.12.2026 00:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74210000 USDT (16.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04441000 USDT (16.12.2026 00:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12020000 USDT (16.12.2026 00:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09700000 USDT (16.12.2026 00:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00192286 USDT, Menge 28’869,25757792. Letzter Kurs 0,00185600 USDT (16.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’576,06000000 USDT (16.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’576,06000000 USDT (16.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’576,06000000 USDT (16.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’390,44000000 USDT (16.12.2026 00:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74210000 USDT (16.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09630000 USDT (16.12.2026 00:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53600000 USDT (16.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,06000000 USDT (16.12.2026 00:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00232400 USDT (16.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04441000 USDT (16.12.2026 00:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12020000 USDT (16.12.2026 00:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09700000 USDT (16.12.2026 00:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00198971 USDT, Menge 368’767,08039914. Letzter Kurs 0,00185600 USDT (16.12.2026 00:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,04318571 USDT, Menge 10’555,72460426. Letzter Kurs 0,04790000 USDT (16.12.2026 00:31 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,10905714 USDT, Menge 3’764,34931564. Letzter Kurs 0,12230000 USDT (16.12.2026 00:31 UTC).
- **ETC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 4,21857143 USDT, Menge 153,60788124. Letzter Kurs 4,54000000 USDT (16.12.2026 00:31 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,38071429 USDT, Menge 1’384,17405462. Letzter Kurs 0,34480000 USDT (16.12.2026 00:31 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05859000 USDT (16.12.2026 00:31 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00094414 USDT, Menge 529’143,50273503. Letzter Kurs 0,00103800 USDT (16.12.2026 00:31 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,16498571 USDT, Menge 3’292,72814616. Letzter Kurs 0,14990000 USDT (16.12.2026 00:31 UTC).
- **SEI (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,03118857 USDT, Menge 21’317,95242974. Letzter Kurs 0,02887000 USDT (16.12.2026 00:31 UTC).
- **SYRUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,07155714 USDT, Menge 115,72136517. Letzter Kurs 0,06440000 USDT (16.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’390,44000000 USDT (16.12.2026 00:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74210000 USDT (16.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09630000 USDT (16.12.2026 00:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53600000 USDT (16.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,06000000 USDT (16.12.2026 00:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00232400 USDT (16.12.2026 00:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04441000 USDT (16.12.2026 00:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12020000 USDT (16.12.2026 00:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09700000 USDT (16.12.2026 00:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00198971 USDT, Menge 684’060,62593713. Letzter Kurs 0,00185600 USDT (16.12.2026 00:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’390,44000000 USDT (16.12.2026 00:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74210000 USDT (16.12.2026 00:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09630000 USDT (16.12.2026 00:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53600000 USDT (16.12.2026 00:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 00:31 UTC, Stop 0,00198971 USDT, Menge 927,63344547. Letzter Kurs 0,00185600 USDT (16.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’576,06000000 USDT (16.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,06000000 USDT (16.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’576,06000000 USDT (16.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,06000000 USDT (16.12.2026 00:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’576,06000000 USDT (16.12.2026 00:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,06000000 USDT (16.12.2026 00:31 UTC).

## Letzte 15 Trades

- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00192286 USDT aus 3 × ATR (0,00002229), Menge 729’221,51250259, Einsatz 1’353,44 USDT, geplantes Verlustrisiko 51,51 USDT, Einstiegsgebühr 1,35 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04790000, Hyperliquid-Kurs 0,04747000 USDT. Stop 0,04554286 USDT aus 3 × ATR (0,00078571), Menge 11’936,14958071, Einsatz 571,74 USDT, geplantes Verlustrisiko 29,25 USDT, Einstiegsgebühr 0,57 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00192286 USDT aus 3 × ATR (0,00002229), Menge 1’087’016,04571010, Einsatz 2’017,50 USDT, geplantes Verlustrisiko 76,78 USDT, Einstiegsgebühr 2,02 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00192286 USDT aus 3 × ATR (0,00002229), Menge 28’869,25757792, Einsatz 53,58 USDT, geplantes Verlustrisiko 2,04 USDT, Einstiegsgebühr 0,05 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00198971 USDT aus 3 × ATR (0,00002229), Menge 368’767,08039914, Einsatz 684,43 USDT, geplantes Verlustrisiko 50,73 USDT, Einstiegsgebühr 0,68 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04790000, Hyperliquid-Kurs 0,04747000 USDT. Stop 0,04318571 USDT aus 3 × ATR (0,00078571), Menge 10’555,72460426, Einsatz 505,62 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,51 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12230000, Hyperliquid-Kurs 0,12205000 USDT. Stop 0,10905714 USDT aus 3 × ATR (0,00220714), Menge 3’764,34931564, Einsatz 460,38 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,46 USDT.
- **ETC (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,54000000, Hyperliquid-Kurs 4,52980000 USDT. Stop 4,21857143 USDT aus 3 × ATR (0,05357143), Menge 153,60788124, Einsatz 697,38 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,70 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34480000, Hyperliquid-Kurs 0,34464000 USDT. Stop 0,38071429 USDT aus 3 × ATR (0,00598571), Menge 1’384,17405462, Einsatz 477,26 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,48 USDT.
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,05859000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,06758143 USDT aus 3 × ATR (0,00149857), Menge 5’604,81003770, Einsatz 328,39 USDT, geplantes Verlustrisiko 50,71 USDT, Einstiegsgebühr 0,15 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00103800, Hyperliquid-Kurs 0,00103600 USDT. Stop 0,00094414 USDT aus 3 × ATR (0,00001564), Menge 529’143,50273503, Einsatz 549,25 USDT, geplantes Verlustrisiko 50,71 USDT, Einstiegsgebühr 0,55 USDT.
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,14990000, Hyperliquid-Kurs 0,14975000 USDT. Stop 0,16498571 USDT aus 3 × ATR (0,00251429), Menge 3’292,72814616, Einsatz 493,58 USDT, geplantes Verlustrisiko 50,71 USDT, Einstiegsgebühr 0,49 USDT.
- **SEI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,02887000, Hyperliquid-Kurs 0,02884300 USDT. Stop 0,03118857 USDT aus 3 × ATR (0,00038643), Menge 21’317,95242974, Einsatz 615,45 USDT, geplantes Verlustrisiko 50,71 USDT, Einstiegsgebühr 0,62 USDT.
- **SYRUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06440000, Hyperliquid-Kurs 0,06439700 USDT. Stop 0,07155714 USDT aus 3 × ATR (0,00119286), Menge 115,72136517, Einsatz 7,45 USDT, geplantes Verlustrisiko 0,84 USDT, Einstiegsgebühr 0,01 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00198971 USDT aus 3 × ATR (0,00002229), Menge 684’060,62593713, Einsatz 1’269,62 USDT, geplantes Verlustrisiko 94,10 USDT, Einstiegsgebühr 1,27 USDT.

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
