# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 02:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’555,51 USDT wert (-4,44 %, Kursstand 16.12.2026 02:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’265,86 USDT | 2,66 % | 7,10 Pp. | 226 | 307,01 USDT | 1,28× |
| a | normal | 8’850,70 USDT | -11,49 % | -7,05 Pp. | 148 | 312,75 USDT | -3,26× |
| a | aggressiv | 8’466,05 USDT | -15,34 % | -10,89 Pp. | 98 | 334,98 USDT | -4,48× |
| b | vorsichtig | 9’802,11 USDT | -1,98 % | 2,47 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’684,90 USDT | -3,15 % | 1,29 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’371,38 USDT | -6,29 % | -1,84 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’082,36 USDT | 0,82 % | 8,91 Pp. | 213 | 179,09 USDT | 0,96× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’617,39 USDT | -3,83 % | 4,26 Pp. | 152 | 194,80 USDT | -1,96× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’326,08 USDT | -6,74 % | 1,35 Pp. | 111 | 227,25 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’125,09 USDT | 1,25 % | 9,34 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’268,79 USDT | 2,69 % | 10,77 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’689,44 USDT | 6,89 % | 14,98 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’387,34000000 USDT (16.12.2026 02:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74120000 USDT (16.12.2026 02:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54300000 USDT (16.12.2026 02:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00234000 USDT (16.12.2026 02:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04317000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09820000 USDT (16.12.2026 02:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,82200000 USDT (16.12.2026 02:16 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,30982143 USDT, Menge 434,61403225. Letzter Kurs 0,32600000 USDT (16.12.2026 02:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 6’948,45359479. Letzter Kurs 0,09920000 USDT (16.12.2026 02:16 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01158571 USDT, Menge 13’709,48879777. Letzter Kurs 0,01114000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:11 UTC, Stop 0,11577857 USDT, Menge 19,37731542. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 286,44358255. Letzter Kurs 0,01232000 USDT (16.12.2026 02:16 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,36626429 USDT, Menge 0,00000000. Letzter Kurs 0,34940000 USDT (16.12.2026 02:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’387,34000000 USDT (16.12.2026 02:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74120000 USDT (16.12.2026 02:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54300000 USDT (16.12.2026 02:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00234000 USDT (16.12.2026 02:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04317000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09820000 USDT (16.12.2026 02:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,82200000 USDT (16.12.2026 02:16 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,30982143 USDT, Menge 768,26543918. Letzter Kurs 0,32600000 USDT (16.12.2026 02:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 11’975,91296924. Letzter Kurs 0,09920000 USDT (16.12.2026 02:16 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01158571 USDT, Menge 24’684,62388051. Letzter Kurs 0,01114000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:11 UTC, Stop 0,11577857 USDT, Menge 28,64034847. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 427,37602266. Letzter Kurs 0,01232000 USDT (16.12.2026 02:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’387,34000000 USDT (16.12.2026 02:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74120000 USDT (16.12.2026 02:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04317000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09820000 USDT (16.12.2026 02:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 546,44681617. Letzter Kurs 0,09920000 USDT (16.12.2026 02:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’618,38000000 USDT (16.12.2026 02:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’618,38000000 USDT (16.12.2026 02:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’618,38000000 USDT (16.12.2026 02:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’387,34000000 USDT (16.12.2026 02:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74120000 USDT (16.12.2026 02:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09570000 USDT (16.12.2026 02:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54300000 USDT (16.12.2026 02:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,93000000 USDT (16.12.2026 02:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00234000 USDT (16.12.2026 02:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04317000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09820000 USDT (16.12.2026 02:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05941000 USDT (16.12.2026 02:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,82200000 USDT (16.12.2026 02:16 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,58000000 USDT (16.12.2026 02:16 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00289000 USDT (16.12.2026 02:16 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,29604286 USDT, Menge 1’795,24563886. Letzter Kurs 0,32600000 USDT (16.12.2026 02:16 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:36 UTC, Stop 0,07438571 USDT, Menge 1’402,55671406. Letzter Kurs 0,08210000 USDT (16.12.2026 02:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 3’459,78972848. Letzter Kurs 0,09920000 USDT (16.12.2026 02:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,76728571 USDT, Menge 492,46397012. Letzter Kurs 0,70400000 USDT (16.12.2026 02:16 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01203143 USDT, Menge 55’050,68734302. Letzter Kurs 0,01114000 USDT (16.12.2026 02:16 UTC).
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:06 UTC, Stop 0,13572857 USDT, Menge 4’064,01775672. Letzter Kurs 0,12350000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:11 UTC, Stop 0,11095714 USDT, Menge 3’066,47612434. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 27’067,37669891. Letzter Kurs 0,01232000 USDT (16.12.2026 02:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’387,34000000 USDT (16.12.2026 02:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74120000 USDT (16.12.2026 02:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09570000 USDT (16.12.2026 02:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54300000 USDT (16.12.2026 02:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,93000000 USDT (16.12.2026 02:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00234000 USDT (16.12.2026 02:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04317000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09820000 USDT (16.12.2026 02:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,82200000 USDT (16.12.2026 02:16 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,29604286 USDT, Menge 409,24430854. Letzter Kurs 0,32600000 USDT (16.12.2026 02:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 6’595,24580893. Letzter Kurs 0,09920000 USDT (16.12.2026 02:16 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01203143 USDT, Menge 13’478,04101813. Letzter Kurs 0,01114000 USDT (16.12.2026 02:16 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:11 UTC, Stop 0,11095714 USDT, Menge 18,28988453. Letzter Kurs 0,12040000 USDT (16.12.2026 02:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 363,43648045. Letzter Kurs 0,01232000 USDT (16.12.2026 02:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’387,34000000 USDT (16.12.2026 02:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74120000 USDT (16.12.2026 02:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09570000 USDT (16.12.2026 02:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54300000 USDT (16.12.2026 02:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’618,38000000 USDT (16.12.2026 02:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,93000000 USDT (16.12.2026 02:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’618,38000000 USDT (16.12.2026 02:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,93000000 USDT (16.12.2026 02:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’618,38000000 USDT (16.12.2026 02:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,93000000 USDT (16.12.2026 02:16 UTC).

## Letzte 15 Trades

- **CHIP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01709000, Hyperliquid-Kurs 0,01709700 USDT. Stop 0,01966571 USDT aus 3 × ATR (0,00042929), Menge 19’271,52936518, Einsatz 329,35 USDT, geplantes Verlustrisiko 50,35 USDT, Einstiegsgebühr 0,33 USDT.
  - Ausstieg 16.12.2026 02:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01699000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 1,93 USDT, nach Gebühren 1,27 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01181857 USDT aus 3 × ATR (0,00016714), Menge 286,44358255, Einsatz 3,53 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34940000, Hyperliquid-Kurs 0,34940000 USDT. Stop 0,36626429 USDT aus 3 × ATR (0,00562143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01181857 USDT aus 3 × ATR (0,00016714), Menge 427,37602266, Einsatz 5,27 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01131714 USDT aus 3 × ATR (0,00016714), Menge 27’067,37669891, Einsatz 333,47 USDT, geplantes Verlustrisiko 27,78 USDT, Einstiegsgebühr 0,33 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 02:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01232000, Hyperliquid-Kurs 0,01231100 USDT. Stop 0,01131714 USDT aus 3 × ATR (0,00016714), Menge 363,43648045, Einsatz 4,48 USDT, geplantes Verlustrisiko 0,37 USDT, Einstiegsgebühr 0,00 USDT.
- **KAITO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10440000, Hyperliquid-Kurs 0,10434500 USDT. Stop 0,11588571 USDT aus 3 × ATR (0,00191429), Menge 3’523,21026210, Einsatz 367,82 USDT, geplantes Verlustrisiko 41,24 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 16.12.2026 02:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,10420000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren 0,70 USDT, nach Gebühren -0,03 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11577857 USDT aus 3 × ATR (0,00160714), Menge 19,37731542, Einsatz 2,34 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11577857 USDT aus 3 × ATR (0,00160714), Menge 28,64034847, Einsatz 3,45 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11095714 USDT aus 3 × ATR (0,00160714), Menge 3’066,47612434, Einsatz 369,82 USDT, geplantes Verlustrisiko 30,28 USDT, Einstiegsgebühr 0,37 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11095714 USDT aus 3 × ATR (0,00160714), Menge 18,28988453, Einsatz 2,21 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,00 USDT.
- **GALA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104600, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00109529 USDT aus 3 × ATR (0,00001643), Menge 166’402,95340399, Einsatz 174,06 USDT, geplantes Verlustrisiko 8,56 USDT, Einstiegsgebühr 0,17 USDT.
  - Ausstieg 16.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00105500 USDT, Gebühr 0,18 USDT, Ergebnis vor Gebühren -1,50 USDT, nach Gebühren -1,85 USDT.
- **GALA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104600, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00109529 USDT aus 3 × ATR (0,00001643), Menge 287’536,98416836, Einsatz 300,76 USDT, geplantes Verlustrisiko 14,79 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 16.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00105500 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -2,59 USDT, nach Gebühren -3,19 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186100, Hyperliquid-Kurs 0,00185800 USDT. Stop 0,00200200 USDT aus 3 × ATR (0,00002350), Menge 349’751,18993656, Einsatz 650,89 USDT, geplantes Verlustrisiko 50,67 USDT, Einstiegsgebühr 0,65 USDT.
  - Ausstieg 16.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00188100 USDT, Gebühr 0,66 USDT, Ergebnis vor Gebühren -7,00 USDT, nach Gebühren -8,30 USDT.
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,81750000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 12,08307143 USDT aus 3 × ATR (0,28907143), Menge 14,59867729, Einsatz 201,72 USDT, geplantes Verlustrisiko 25,49 USDT, Einstiegsgebühr 0,09 USDT.
  - Ausstieg 16.12.2026 02:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,89450000 USDT, Gebühr 0,09 USDT, Ergebnis vor Gebühren 1,12 USDT, nach Gebühren 0,94 USDT.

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
