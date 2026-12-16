# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 00:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’513,50 USDT wert (-4,87 %, Kursstand 16.12.2026 00:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’309,53 USDT | 3,10 % | 7,96 Pp. | 218 | 300,66 USDT | 1,26× |
| a | normal | 8’869,51 USDT | -11,30 % | -6,44 Pp. | 142 | 301,77 USDT | -3,45× |
| a | aggressiv | 8’486,98 USDT | -15,13 % | -10,27 Pp. | 95 | 334,65 USDT | -4,48× |
| b | vorsichtig | 9’808,19 USDT | -1,92 % | 2,95 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’696,93 USDT | -3,03 % | 1,83 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’394,75 USDT | -6,05 % | -1,19 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’136,65 USDT | 1,37 % | 9,86 Pp. | 189 | 160,35 USDT | 1,13× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’645,38 USDT | -3,55 % | 4,94 Pp. | 142 | 188,73 USDT | -2,09× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’336,59 USDT | -6,63 % | 1,86 Pp. | 108 | 227,25 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’131,57 USDT | 1,32 % | 9,81 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’281,86 USDT | 2,82 % | 11,31 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’714,73 USDT | 7,15 % | 15,64 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’387,88000000 USDT (16.12.2026 00:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73690000 USDT (16.12.2026 00:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53800000 USDT (16.12.2026 00:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231300 USDT (16.12.2026 00:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04401000 USDT (16.12.2026 00:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12000000 USDT (16.12.2026 00:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09670000 USDT (16.12.2026 00:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,04514286 USDT, Menge 21’076,32851249. Letzter Kurs 0,04750000 USDT (16.12.2026 00:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,80300000 USDT (16.12.2026 00:56 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,89628571 USDT, Menge 0,00000000. Letzter Kurs 0,92500000 USDT (16.12.2026 00:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’387,88000000 USDT (16.12.2026 00:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73690000 USDT (16.12.2026 00:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53800000 USDT (16.12.2026 00:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231300 USDT (16.12.2026 00:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04401000 USDT (16.12.2026 00:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12000000 USDT (16.12.2026 00:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09670000 USDT (16.12.2026 00:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 0,04514286 USDT, Menge 36’266,24291464. Letzter Kurs 0,04750000 USDT (16.12.2026 00:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,80300000 USDT (16.12.2026 00:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’387,88000000 USDT (16.12.2026 00:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73690000 USDT (16.12.2026 00:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04401000 USDT (16.12.2026 00:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12000000 USDT (16.12.2026 00:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09670000 USDT (16.12.2026 00:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 00:51 UTC, Stop 0,04514286 USDT, Menge 1’126,98999897. Letzter Kurs 0,04750000 USDT (16.12.2026 00:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’422,20000000 USDT (16.12.2026 00:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’422,20000000 USDT (16.12.2026 00:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’422,20000000 USDT (16.12.2026 00:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’387,88000000 USDT (16.12.2026 00:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73690000 USDT (16.12.2026 00:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09640000 USDT (16.12.2026 00:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53800000 USDT (16.12.2026 00:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 61,57000000 USDT (16.12.2026 00:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231300 USDT (16.12.2026 00:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04401000 USDT (16.12.2026 00:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12000000 USDT (16.12.2026 00:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09670000 USDT (16.12.2026 00:56 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,10905714 USDT, Menge 3’764,34931564. Letzter Kurs 0,12250000 USDT (16.12.2026 00:56 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05838000 USDT (16.12.2026 00:56 UTC).
- **SYRUP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,07155714 USDT, Menge 115,72136517. Letzter Kurs 0,06390000 USDT (16.12.2026 00:56 UTC).
- **JUP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:41 UTC, Stop 0,16257143 USDT, Menge 2’659,94347081. Letzter Kurs 0,18100000 USDT (16.12.2026 00:56 UTC).
- **FET (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:46 UTC, Stop 0,07340000 USDT, Menge 6’894,21079959. Letzter Kurs 0,08070000 USDT (16.12.2026 00:56 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:46 UTC, Stop 0,62714286 USDT, Menge 517,09585037. Letzter Kurs 0,69600000 USDT (16.12.2026 00:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,04278571 USDT, Menge 10’558,05486555. Letzter Kurs 0,04750000 USDT (16.12.2026 00:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,80300000 USDT (16.12.2026 00:56 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,86757143 USDT, Menge 856,47312410. Letzter Kurs 0,92500000 USDT (16.12.2026 00:56 UTC).
- **BABY (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 0,00403286 USDT, Menge 131’533,28603295. Letzter Kurs 0,00439000 USDT (16.12.2026 00:56 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,54000000 USDT (16.12.2026 00:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’387,88000000 USDT (16.12.2026 00:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73690000 USDT (16.12.2026 00:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09640000 USDT (16.12.2026 00:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53800000 USDT (16.12.2026 00:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 61,57000000 USDT (16.12.2026 00:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231300 USDT (16.12.2026 00:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04401000 USDT (16.12.2026 00:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12000000 USDT (16.12.2026 00:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09670000 USDT (16.12.2026 00:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 0,04278571 USDT, Menge 20’107,64666275. Letzter Kurs 0,04750000 USDT (16.12.2026 00:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,80300000 USDT (16.12.2026 00:56 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 00:56 UTC, Stop 0,00172229 USDT, Menge 464,75462236. Letzter Kurs 0,00185600 USDT (16.12.2026 00:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’387,88000000 USDT (16.12.2026 00:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73690000 USDT (16.12.2026 00:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09640000 USDT (16.12.2026 00:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53800000 USDT (16.12.2026 00:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 00:51 UTC, Stop 0,04278571 USDT, Menge 36,21269487. Letzter Kurs 0,04750000 USDT (16.12.2026 00:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’422,20000000 USDT (16.12.2026 00:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 61,57000000 USDT (16.12.2026 00:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’422,20000000 USDT (16.12.2026 00:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 61,57000000 USDT (16.12.2026 00:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’422,20000000 USDT (16.12.2026 00:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 61,57000000 USDT (16.12.2026 00:56 UTC).

## Letzte 15 Trades

- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 00:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00172229 USDT aus 3 × ATR (0,00002229), Menge 464,75462236, Einsatz 0,86 USDT, geplantes Verlustrisiko 0,06 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00192286 USDT aus 3 × ATR (0,00002229), Menge 729’221,51250259, Einsatz 1’353,44 USDT, geplantes Verlustrisiko 51,51 USDT, Einstiegsgebühr 1,35 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00185400 USDT, Gebühr 1,35 USDT, Ergebnis vor Gebühren 1,46 USDT, nach Gebühren -1,25 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00291100 USDT. Stop 0,00277429 USDT aus 3 × ATR (0,00004857), Menge 191’630,59024184, Einsatz 559,56 USDT, geplantes Verlustrisiko 29,01 USDT, Einstiegsgebühr 0,56 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00290000 USDT, Gebühr 0,56 USDT, Ergebnis vor Gebühren -3,83 USDT, nach Gebühren -4,95 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00192286 USDT aus 3 × ATR (0,00002229), Menge 1’087’016,04571010, Einsatz 2’017,50 USDT, geplantes Verlustrisiko 76,78 USDT, Einstiegsgebühr 2,02 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00185400 USDT, Gebühr 2,02 USDT, Ergebnis vor Gebühren 2,17 USDT, nach Gebühren -1,86 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00192286 USDT aus 3 × ATR (0,00002229), Menge 28’869,25757792, Einsatz 53,58 USDT, geplantes Verlustrisiko 2,04 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00185400 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,06 USDT, nach Gebühren -0,05 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00198971 USDT aus 3 × ATR (0,00002229), Menge 368’767,08039914, Einsatz 684,43 USDT, geplantes Verlustrisiko 50,73 USDT, Einstiegsgebühr 0,68 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00185400 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren 0,74 USDT, nach Gebühren -0,63 USDT.
- **SEI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,02887000, Hyperliquid-Kurs 0,02884300 USDT. Stop 0,03118857 USDT aus 3 × ATR (0,00038643), Menge 21’317,95242974, Einsatz 615,45 USDT, geplantes Verlustrisiko 50,71 USDT, Einstiegsgebühr 0,62 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,02880000 USDT, Gebühr 0,61 USDT, Ergebnis vor Gebühren 1,49 USDT, nach Gebühren 0,26 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00291100 USDT. Stop 0,00262857 USDT aus 3 × ATR (0,00004857), Menge 170’736,74956696, Einsatz 498,55 USDT, geplantes Verlustrisiko 50,70 USDT, Einstiegsgebühr 0,50 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00290000 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren -3,41 USDT, nach Gebühren -4,41 USDT.
- **ETHFI (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34520000, Hyperliquid-Kurs 0,34518000 USDT. Stop 0,30928571 USDT aus 3 × ATR (0,00598571), Menge 1’386,49501555, Einsatz 478,62 USDT, geplantes Verlustrisiko 50,70 USDT, Einstiegsgebühr 0,48 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,34340000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren -2,50 USDT, nach Gebühren -3,45 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00108000, Hyperliquid-Kurs 0,00108900 USDT. Stop 0,00123857 USDT aus 3 × ATR (0,00002643), Menge 315’105,02736787, Einsatz 340,31 USDT, geplantes Verlustrisiko 50,70 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00109000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -3,15 USDT, nach Gebühren -3,83 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00198971 USDT aus 3 × ATR (0,00002229), Menge 684’060,62593713, Einsatz 1’269,62 USDT, geplantes Verlustrisiko 94,10 USDT, Einstiegsgebühr 1,27 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00185400 USDT, Gebühr 1,27 USDT, Ergebnis vor Gebühren 1,37 USDT, nach Gebühren -1,17 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 00:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00292000, Hyperliquid-Kurs 0,00291100 USDT. Stop 0,00262857 USDT aus 3 × ATR (0,00004857), Menge 134,20093623, Einsatz 0,39 USDT, geplantes Verlustrisiko 0,04 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00290000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 00:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00185600, Hyperliquid-Kurs 0,00185400 USDT. Stop 0,00198971 USDT aus 3 × ATR (0,00002229), Menge 927,63344547, Einsatz 1,72 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 00:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00185400 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04715000 USDT. Stop 0,04514286 USDT aus 3 × ATR (0,00078571), Menge 21’076,32851249, Einsatz 1’001,13 USDT, geplantes Verlustrisiko 51,63 USDT, Einstiegsgebühr 1,00 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 00:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80300000, Hyperliquid-Kurs 1,79960000 USDT. Stop 1,87478571 USDT aus 3 × ATR (0,02392857), Menge 505,14787330, Einsatz 910,78 USDT, geplantes Verlustrisiko 38,12 USDT, Einstiegsgebühr 0,91 USDT.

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
