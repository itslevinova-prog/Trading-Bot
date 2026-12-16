# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 01:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’568,74 USDT wert (-4,31 %, Kursstand 16.12.2026 01:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’268,93 USDT | 2,69 % | 7,00 Pp. | 223 | 304,96 USDT | 1,27× |
| a | normal | 8’834,83 USDT | -11,65 % | -7,34 Pp. | 145 | 309,21 USDT | -3,33× |
| a | aggressiv | 8’446,67 USDT | -15,53 % | -11,22 Pp. | 97 | 334,87 USDT | -4,48× |
| b | vorsichtig | 9’800,19 USDT | -2,00 % | 2,31 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’681,11 USDT | -3,19 % | 1,12 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’364,03 USDT | -6,36 % | -2,05 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’100,88 USDT | 1,01 % | 8,97 Pp. | 201 | 169,45 USDT | 1,07× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’607,26 USDT | -3,93 % | 4,03 Pp. | 146 | 192,83 USDT | -2,01× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’307,09 USDT | -6,93 % | 1,03 Pp. | 110 | 227,25 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’123,08 USDT | 1,23 % | 9,19 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’264,74 USDT | 2,65 % | 10,61 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’681,60 USDT | 6,82 % | 14,77 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’390,29000000 USDT (16.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74230000 USDT (16.12.2026 01:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54000000 USDT (16.12.2026 01:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233000 USDT (16.12.2026 01:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04391000 USDT (16.12.2026 01:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12040000 USDT (16.12.2026 01:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09720000 USDT (16.12.2026 01:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,81300000 USDT (16.12.2026 01:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05088571 USDT, Menge 17’818,54574497. Letzter Kurs 0,04840000 USDT (16.12.2026 01:36 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,30982143 USDT, Menge 434,61403225. Letzter Kurs 0,32460000 USDT (16.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’390,29000000 USDT (16.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74230000 USDT (16.12.2026 01:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54000000 USDT (16.12.2026 01:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233000 USDT (16.12.2026 01:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04391000 USDT (16.12.2026 01:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12040000 USDT (16.12.2026 01:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09720000 USDT (16.12.2026 01:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,81300000 USDT (16.12.2026 01:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05088571 USDT, Menge 30’697,73500807. Letzter Kurs 0,04840000 USDT (16.12.2026 01:36 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,30982143 USDT, Menge 768,26543918. Letzter Kurs 0,32460000 USDT (16.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’390,29000000 USDT (16.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74230000 USDT (16.12.2026 01:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04391000 USDT (16.12.2026 01:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12040000 USDT (16.12.2026 01:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09720000 USDT (16.12.2026 01:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05088571 USDT, Menge 1’116,51322454. Letzter Kurs 0,04840000 USDT (16.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’680,14000000 USDT (16.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’680,14000000 USDT (16.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’680,14000000 USDT (16.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’390,29000000 USDT (16.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74230000 USDT (16.12.2026 01:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09640000 USDT (16.12.2026 01:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54000000 USDT (16.12.2026 01:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,04000000 USDT (16.12.2026 01:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233000 USDT (16.12.2026 01:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04391000 USDT (16.12.2026 01:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12040000 USDT (16.12.2026 01:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09720000 USDT (16.12.2026 01:36 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05859000 USDT (16.12.2026 01:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,81300000 USDT (16.12.2026 01:36 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,56000000 USDT (16.12.2026 01:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:01 UTC, Stop 0,11320000 USDT, Menge 3’471,36291292. Letzter Kurs 0,09890000 USDT (16.12.2026 01:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00200200 USDT, Menge 349’751,18993656. Letzter Kurs 0,00186400 USDT (16.12.2026 01:36 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00288000 USDT (16.12.2026 01:36 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 12,08307143 USDT, Menge 14,59867729. Letzter Kurs 13,77350000 USDT (16.12.2026 01:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05367143 USDT, Menge 8’913,24607879. Letzter Kurs 0,04840000 USDT (16.12.2026 01:36 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,29604286 USDT, Menge 1’795,24563886. Letzter Kurs 0,32460000 USDT (16.12.2026 01:36 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,87014286 USDT, Menge 469,74848458. Letzter Kurs 0,92900000 USDT (16.12.2026 01:36 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:36 UTC, Stop 0,38052857 USDT, Menge 1’381,72713832. Letzter Kurs 0,34470000 USDT (16.12.2026 01:36 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:36 UTC, Stop 0,07438571 USDT, Menge 1’402,55671406. Letzter Kurs 0,08150000 USDT (16.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’390,29000000 USDT (16.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74230000 USDT (16.12.2026 01:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09640000 USDT (16.12.2026 01:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54000000 USDT (16.12.2026 01:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,04000000 USDT (16.12.2026 01:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233000 USDT (16.12.2026 01:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04391000 USDT (16.12.2026 01:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12040000 USDT (16.12.2026 01:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09720000 USDT (16.12.2026 01:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,81300000 USDT (16.12.2026 01:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:01 UTC, Stop 0,11320000 USDT, Menge 21,57540556. Letzter Kurs 0,09890000 USDT (16.12.2026 01:36 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:21 UTC, Stop 0,05367143 USDT, Menge 16’959,48683046. Letzter Kurs 0,04840000 USDT (16.12.2026 01:36 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,29604286 USDT, Menge 409,24430854. Letzter Kurs 0,32460000 USDT (16.12.2026 01:36 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,87014286 USDT, Menge 0,00000000. Letzter Kurs 0,92900000 USDT (16.12.2026 01:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’390,29000000 USDT (16.12.2026 01:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74230000 USDT (16.12.2026 01:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09640000 USDT (16.12.2026 01:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54000000 USDT (16.12.2026 01:36 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 01:36 UTC, Stop 0,38052857 USDT, Menge 4,98603661. Letzter Kurs 0,34470000 USDT (16.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’680,14000000 USDT (16.12.2026 01:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,04000000 USDT (16.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’680,14000000 USDT (16.12.2026 01:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,04000000 USDT (16.12.2026 01:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’680,14000000 USDT (16.12.2026 01:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,04000000 USDT (16.12.2026 01:36 UTC).

## Letzte 15 Trades

- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06130000, Hyperliquid-Kurs 0,06135000 USDT. Stop 0,05883571 USDT aus 3 × ATR (0,00082143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06150000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07254800 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07916729 USDT aus 3 × ATR (0,00110321), Menge 7’584,50889222, Einsatz 550,24 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 01:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07281700 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -2,04 USDT, nach Gebühren -2,54 USDT.
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 01:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09670000, Hyperliquid-Kurs 0,09658500 USDT. Stop 0,08264286 USDT aus 3 × ATR (0,00234286), Menge 498,09747013, Einsatz 48,17 USDT, geplantes Verlustrisiko 7,09 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 01:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,15 USDT, nach Gebühren -0,25 USDT.
- **ARB (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09650000, Hyperliquid-Kurs 0,09636000 USDT. Stop 0,10901429 USDT aus 3 × ATR (0,00208571), Menge 17,97654309, Einsatz 1,73 USDT, geplantes Verlustrisiko 0,23 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09720000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34470000, Hyperliquid-Kurs 0,34445000 USDT. Stop 0,38052857 USDT aus 3 × ATR (0,00597143), Menge 1’381,72713832, Einsatz 476,28 USDT, geplantes Verlustrisiko 50,51 USDT, Einstiegsgebühr 0,48 USDT.
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 01:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,08150000, Hyperliquid-Kurs 0,08142600 USDT. Stop 0,07438571 USDT aus 3 × ATR (0,00118571), Menge 1’402,55671406, Einsatz 114,31 USDT, geplantes Verlustrisiko 10,20 USDT, Einstiegsgebühr 0,11 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 01:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34470000, Hyperliquid-Kurs 0,34445000 USDT. Stop 0,38052857 USDT aus 3 × ATR (0,00597143), Menge 4,98603661, Einsatz 1,72 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,00 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,50992857 USDT aus 3 × ATR (0,06735714), Menge 29,65447863, Einsatz 139,73 USDT, geplantes Verlustrisiko 6,27 USDT, Einstiegsgebühr 0,14 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,70100000 USDT, Gebühr 0,14 USDT, Ergebnis vor Gebühren -0,33 USDT, nach Gebühren -0,61 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,50992857 USDT aus 3 × ATR (0,06735714), Menge 52,88670692, Einsatz 249,20 USDT, geplantes Verlustrisiko 11,17 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,70100000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -0,58 USDT, nach Gebühren -1,08 USDT.
- **SYRUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06440000, Hyperliquid-Kurs 0,06439700 USDT. Stop 0,07155714 USDT aus 3 × ATR (0,00119286), Menge 115,72136517, Einsatz 7,45 USDT, geplantes Verlustrisiko 0,84 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06420000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,01 USDT.
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,69700000, Hyperliquid-Kurs 0,69704000 USDT. Stop 0,62714286 USDT aus 3 × ATR (0,01164286), Menge 517,09585037, Einsatz 360,42 USDT, geplantes Verlustrisiko 36,81 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,70200000 USDT, Gebühr 0,36 USDT, Ergebnis vor Gebühren 2,59 USDT, nach Gebühren 1,86 USDT.
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00441000, Hyperliquid-Kurs 0,00437600 USDT. Stop 0,00403286 USDT aus 3 × ATR (0,00006286), Menge 131’533,28603295, Einsatz 580,06 USDT, geplantes Verlustrisiko 50,72 USDT, Einstiegsgebühr 0,58 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00436000 USDT, Gebühr 0,57 USDT, Ergebnis vor Gebühren -6,58 USDT, nach Gebühren -7,73 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,30785714 USDT aus 3 × ATR (0,06735714), Menge 14,28726359, Einsatz 67,32 USDT, geplantes Verlustrisiko 5,90 USDT, Einstiegsgebühr 0,07 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,70100000 USDT, Gebühr 0,07 USDT, Ergebnis vor Gebühren -0,16 USDT, nach Gebühren -0,29 USDT.
- **INJ (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 4,71200000, Hyperliquid-Kurs 4,71145000 USDT. Stop 4,30785714 USDT aus 3 × ATR (0,06735714), Menge 28,26069366, Einsatz 133,16 USDT, geplantes Verlustrisiko 11,68 USDT, Einstiegsgebühr 0,13 USDT.
  - Ausstieg 16.12.2026 01:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 4,70100000 USDT, Gebühr 0,13 USDT, Ergebnis vor Gebühren -0,31 USDT, nach Gebühren -0,58 USDT.
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 01:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32360000, Hyperliquid-Kurs 0,32330000 USDT. Stop 0,30982143 USDT aus 3 × ATR (0,00459286), Menge 434,61403225, Einsatz 140,64 USDT, geplantes Verlustrisiko 6,26 USDT, Einstiegsgebühr 0,14 USDT.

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
