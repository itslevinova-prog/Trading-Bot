# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 02:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’564,12 USDT wert (-4,36 %, Kursstand 16.12.2026 02:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’248,66 USDT | 2,49 % | 6,85 Pp. | 225 | 306,67 USDT | 1,28× |
| a | normal | 8’833,38 USDT | -11,67 % | -7,31 Pp. | 147 | 312,16 USDT | -3,26× |
| a | aggressiv | 8’440,20 USDT | -15,60 % | -11,24 Pp. | 98 | 334,98 USDT | -4,48× |
| b | vorsichtig | 9’800,86 USDT | -1,99 % | 2,37 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’682,43 USDT | -3,18 % | 1,18 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’366,60 USDT | -6,33 % | -1,98 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’076,81 USDT | 0,77 % | 8,77 Pp. | 207 | 174,12 USDT | 1,06× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’597,11 USDT | -4,03 % | 3,97 Pp. | 151 | 194,47 USDT | -1,96× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’300,42 USDT | -7,00 % | 1,01 Pp. | 110 | 227,25 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’122,52 USDT | 1,23 % | 9,23 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’263,57 USDT | 2,64 % | 10,64 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’679,13 USDT | 6,79 % | 14,79 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’391,05000000 USDT (16.12.2026 02:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74330000 USDT (16.12.2026 02:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54300000 USDT (16.12.2026 02:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233600 USDT (16.12.2026 02:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04376000 USDT (16.12.2026 02:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12070000 USDT (16.12.2026 02:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09830000 USDT (16.12.2026 02:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,82400000 USDT (16.12.2026 02:01 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,30982143 USDT, Menge 434,61403225. Letzter Kurs 0,32570000 USDT (16.12.2026 02:01 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 6’948,45359479. Letzter Kurs 0,09920000 USDT (16.12.2026 02:01 UTC).
- **GALA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,00109529 USDT, Menge 166’402,95340399. Letzter Kurs 0,00105200 USDT (16.12.2026 02:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’391,05000000 USDT (16.12.2026 02:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74330000 USDT (16.12.2026 02:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54300000 USDT (16.12.2026 02:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233600 USDT (16.12.2026 02:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04376000 USDT (16.12.2026 02:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12070000 USDT (16.12.2026 02:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09830000 USDT (16.12.2026 02:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,82400000 USDT (16.12.2026 02:01 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,30982143 USDT, Menge 768,26543918. Letzter Kurs 0,32570000 USDT (16.12.2026 02:01 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 11’975,91296924. Letzter Kurs 0,09920000 USDT (16.12.2026 02:01 UTC).
- **GALA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,00109529 USDT, Menge 287’536,98416836. Letzter Kurs 0,00105200 USDT (16.12.2026 02:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’391,05000000 USDT (16.12.2026 02:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74330000 USDT (16.12.2026 02:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04376000 USDT (16.12.2026 02:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12070000 USDT (16.12.2026 02:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09830000 USDT (16.12.2026 02:01 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 546,44681617. Letzter Kurs 0,09920000 USDT (16.12.2026 02:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’658,56000000 USDT (16.12.2026 02:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’658,56000000 USDT (16.12.2026 02:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’658,56000000 USDT (16.12.2026 02:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’391,05000000 USDT (16.12.2026 02:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74330000 USDT (16.12.2026 02:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09620000 USDT (16.12.2026 02:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54300000 USDT (16.12.2026 02:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,14000000 USDT (16.12.2026 02:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233600 USDT (16.12.2026 02:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04376000 USDT (16.12.2026 02:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12070000 USDT (16.12.2026 02:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09830000 USDT (16.12.2026 02:01 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05897000 USDT (16.12.2026 02:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,82400000 USDT (16.12.2026 02:01 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,57000000 USDT (16.12.2026 02:01 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00200200 USDT, Menge 349’751,18993656. Letzter Kurs 0,00187100 USDT (16.12.2026 02:01 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00288000 USDT (16.12.2026 02:01 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 12,08307143 USDT, Menge 14,59867729. Letzter Kurs 13,85450000 USDT (16.12.2026 02:01 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:26 UTC, Stop 0,29604286 USDT, Menge 1’795,24563886. Letzter Kurs 0,32570000 USDT (16.12.2026 02:01 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:36 UTC, Stop 0,38052857 USDT, Menge 1’381,72713832. Letzter Kurs 0,34770000 USDT (16.12.2026 02:01 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:36 UTC, Stop 0,07438571 USDT, Menge 1’402,55671406. Letzter Kurs 0,08180000 USDT (16.12.2026 02:01 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 3’459,78972848. Letzter Kurs 0,09920000 USDT (16.12.2026 02:01 UTC).
- **GALA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,00114457 USDT, Menge 501’711,24634828. Letzter Kurs 0,00105200 USDT (16.12.2026 02:01 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,76728571 USDT, Menge 492,46397012. Letzter Kurs 0,70300000 USDT (16.12.2026 02:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’391,05000000 USDT (16.12.2026 02:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74330000 USDT (16.12.2026 02:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09620000 USDT (16.12.2026 02:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54300000 USDT (16.12.2026 02:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,14000000 USDT (16.12.2026 02:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233600 USDT (16.12.2026 02:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04376000 USDT (16.12.2026 02:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12070000 USDT (16.12.2026 02:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09830000 USDT (16.12.2026 02:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,82400000 USDT (16.12.2026 02:01 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 01:26 UTC, Stop 0,29604286 USDT, Menge 409,24430854. Letzter Kurs 0,32570000 USDT (16.12.2026 02:01 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 6’595,24580893. Letzter Kurs 0,09920000 USDT (16.12.2026 02:01 UTC).
- **GALA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,00114457 USDT, Menge 163’204,56088044. Letzter Kurs 0,00105200 USDT (16.12.2026 02:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’391,05000000 USDT (16.12.2026 02:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74330000 USDT (16.12.2026 02:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09620000 USDT (16.12.2026 02:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54300000 USDT (16.12.2026 02:01 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 01:36 UTC, Stop 0,38052857 USDT, Menge 4,98603661. Letzter Kurs 0,34770000 USDT (16.12.2026 02:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’658,56000000 USDT (16.12.2026 02:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,14000000 USDT (16.12.2026 02:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’658,56000000 USDT (16.12.2026 02:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,14000000 USDT (16.12.2026 02:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’658,56000000 USDT (16.12.2026 02:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,14000000 USDT (16.12.2026 02:01 UTC).

## Letzte 15 Trades

- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05088571 USDT aus 3 × ATR (0,00092857), Menge 17’818,54574497, Einsatz 857,07 USDT, geplantes Verlustrisiko 51,40 USDT, Einstiegsgebühr 0,86 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04770000 USDT, Gebühr 0,85 USDT, Ergebnis vor Gebühren 7,13 USDT, nach Gebühren 5,42 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01221000, Hyperliquid-Kurs 0,01219100 USDT. Stop 0,01272214 USDT aus 3 × ATR (0,00017071), Menge 77,16177154, Einsatz 0,94 USDT, geplantes Verlustrisiko 0,04 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05088571 USDT aus 3 × ATR (0,00092857), Menge 30’697,73500807, Einsatz 1’476,56 USDT, geplantes Verlustrisiko 88,55 USDT, Einstiegsgebühr 1,48 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04770000 USDT, Gebühr 1,46 USDT, Ergebnis vor Gebühren 12,28 USDT, nach Gebühren 9,34 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01221000, Hyperliquid-Kurs 0,01219100 USDT. Stop 0,01272214 USDT aus 3 × ATR (0,00017071), Menge 4,27850539, Einsatz 0,05 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05088571 USDT aus 3 × ATR (0,00092857), Menge 1’116,51322454, Einsatz 53,70 USDT, geplantes Verlustrisiko 3,22 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04770000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,45 USDT, nach Gebühren 0,34 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05367143 USDT aus 3 × ATR (0,00092857), Menge 8’913,24607879, Einsatz 428,73 USDT, geplantes Verlustrisiko 50,57 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04770000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren 3,57 USDT, nach Gebühren 2,71 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 01:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01221000, Hyperliquid-Kurs 0,01219100 USDT. Stop 0,01323429 USDT aus 3 × ATR (0,00017071), Menge 48’160,61619180, Einsatz 588,04 USDT, geplantes Verlustrisiko 50,56 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 0,48 USDT, nach Gebühren -0,69 USDT.
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 01:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00435000, Hyperliquid-Kurs 0,00434100 USDT. Stop 0,00390000 USDT aus 3 × ATR (0,00007500), Menge 44’859,57885467, Einsatz 195,14 USDT, geplantes Verlustrisiko 20,56 USDT, Einstiegsgebühr 0,20 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00436000 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren 0,45 USDT, nach Gebühren 0,06 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04810000, Hyperliquid-Kurs 0,04777000 USDT. Stop 0,05367143 USDT aus 3 × ATR (0,00092857), Menge 16’959,48683046, Einsatz 815,75 USDT, geplantes Verlustrisiko 96,21 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04770000 USDT, Gebühr 0,81 USDT, Ergebnis vor Gebühren 6,78 USDT, nach Gebühren 5,16 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 01:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01221000, Hyperliquid-Kurs 0,01219100 USDT. Stop 0,01323429 USDT aus 3 × ATR (0,00017071), Menge 244,00052794, Einsatz 2,98 USDT, geplantes Verlustrisiko 0,26 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 01:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01220000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,10610000 USDT aus 3 × ATR (0,00240000), Menge 6’948,45359479, Einsatz 687,20 USDT, geplantes Verlustrisiko 51,45 USDT, Einstiegsgebühr 0,69 USDT.
- **GALA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104600, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00109529 USDT aus 3 × ATR (0,00001643), Menge 166’402,95340399, Einsatz 174,06 USDT, geplantes Verlustrisiko 8,56 USDT, Einstiegsgebühr 0,17 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,10610000 USDT aus 3 × ATR (0,00240000), Menge 11’975,91296924, Einsatz 1’184,42 USDT, geplantes Verlustrisiko 88,68 USDT, Einstiegsgebühr 1,18 USDT.
- **GALA (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104600, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00109529 USDT aus 3 × ATR (0,00001643), Menge 287’536,98416836, Einsatz 300,76 USDT, geplantes Verlustrisiko 14,79 USDT, Einstiegsgebühr 0,30 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 01:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09890000, Hyperliquid-Kurs 0,09898000 USDT. Stop 0,10610000 USDT aus 3 × ATR (0,00240000), Menge 546,44681617, Einsatz 54,04 USDT, geplantes Verlustrisiko 4,05 USDT, Einstiegsgebühr 0,05 USDT.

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
