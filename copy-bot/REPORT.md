# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 19:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’333,89 USDT wert (-6,66 %, Kursstand 16.12.2026 19:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’330,20 USDT | 3,30 % | 9,96 Pp. | 371 | 382,82 USDT | 0,89× |
| a | normal | 8’937,80 USDT | -10,62 % | -3,96 Pp. | 283 | 373,48 USDT | -2,95× |
| a | aggressiv | 8’645,86 USDT | -13,54 % | -6,88 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’834,18 USDT | -1,66 % | 5,00 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’748,38 USDT | -2,52 % | 4,14 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’494,61 USDT | -5,05 % | 1,61 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’847,18 USDT | -1,53 % | 8,69 Pp. | 543 | 391,97 USDT | 0,19× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’621,13 USDT | -3,79 % | 6,43 Pp. | 298 | 236,69 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’392,11 USDT | -6,08 % | 4,14 Pp. | 142 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’129,96 USDT | 1,30 % | 11,52 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’278,09 USDT | 2,78 % | 13,00 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’702,30 USDT | 7,02 % | 17,24 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’344,37000000 USDT (16.12.2026 19:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73070000 USDT (16.12.2026 19:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53300000 USDT (16.12.2026 19:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233100 USDT (16.12.2026 19:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03920000 USDT (16.12.2026 19:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11950000 USDT (16.12.2026 19:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09910000 USDT (16.12.2026 19:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,32800000 USDT (16.12.2026 19:16 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05467300 USDT (16.12.2026 19:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01152857 USDT, Menge 68’036,18893723. Letzter Kurs 0,01213000 USDT (16.12.2026 19:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’344,37000000 USDT (16.12.2026 19:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73070000 USDT (16.12.2026 19:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53300000 USDT (16.12.2026 19:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233100 USDT (16.12.2026 19:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03920000 USDT (16.12.2026 19:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11950000 USDT (16.12.2026 19:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09910000 USDT (16.12.2026 19:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,32800000 USDT (16.12.2026 19:16 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05467300 USDT (16.12.2026 19:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01152857 USDT, Menge 17’513,41294975. Letzter Kurs 0,01213000 USDT (16.12.2026 19:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’344,37000000 USDT (16.12.2026 19:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73070000 USDT (16.12.2026 19:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03920000 USDT (16.12.2026 19:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11950000 USDT (16.12.2026 19:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09910000 USDT (16.12.2026 19:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,32800000 USDT (16.12.2026 19:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’583,53000000 USDT (16.12.2026 19:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’583,53000000 USDT (16.12.2026 19:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’583,53000000 USDT (16.12.2026 19:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’344,37000000 USDT (16.12.2026 19:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73070000 USDT (16.12.2026 19:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10110000 USDT (16.12.2026 19:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53300000 USDT (16.12.2026 19:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,23000000 USDT (16.12.2026 19:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233100 USDT (16.12.2026 19:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03920000 USDT (16.12.2026 19:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11950000 USDT (16.12.2026 19:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09910000 USDT (16.12.2026 19:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04417300 USDT (16.12.2026 19:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,32800000 USDT (16.12.2026 19:16 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05467300 USDT (16.12.2026 19:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:36 UTC, Stop 5,10000000 USDT, Menge 121,99342167. Letzter Kurs 5,58100000 USDT (16.12.2026 19:16 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,06485714 USDT, Menge 9’557,24871573. Letzter Kurs 0,06040000 USDT (16.12.2026 19:16 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,04091571 USDT, Menge 5’497,06267424. Letzter Kurs 0,03228000 USDT (16.12.2026 19:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01093714 USDT, Menge 40’834,84181179. Letzter Kurs 0,01213000 USDT (16.12.2026 19:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:06 UTC, Stop 77,94000000 USDT, Menge 3,08241770. Letzter Kurs 85,01000000 USDT (16.12.2026 19:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:11 UTC, Stop 0,08557143 USDT, Menge 4’430,41141088. Letzter Kurs 0,09660000 USDT (16.12.2026 19:16 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:11 UTC, Stop 0,28910000 USDT, Menge 1’763,90250033. Letzter Kurs 0,31590000 USDT (16.12.2026 19:16 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 19:11 UTC, Stop 0,01202429 USDT, Menge 1’550,57735797. Letzter Kurs 0,01101000 USDT (16.12.2026 19:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,06028571 USDT, Menge 8’151,06337028. Letzter Kurs 0,06620000 USDT (16.12.2026 19:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,00198100 USDT, Menge 13’418,03957322. Letzter Kurs 0,00186100 USDT (16.12.2026 19:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’344,37000000 USDT (16.12.2026 19:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73070000 USDT (16.12.2026 19:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10110000 USDT (16.12.2026 19:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53300000 USDT (16.12.2026 19:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,23000000 USDT (16.12.2026 19:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233100 USDT (16.12.2026 19:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03920000 USDT (16.12.2026 19:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11950000 USDT (16.12.2026 19:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09910000 USDT (16.12.2026 19:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04417300 USDT (16.12.2026 19:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,32800000 USDT (16.12.2026 19:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01093714 USDT, Menge 18’390,17690705. Letzter Kurs 0,01213000 USDT (16.12.2026 19:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’344,37000000 USDT (16.12.2026 19:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73070000 USDT (16.12.2026 19:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10110000 USDT (16.12.2026 19:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53300000 USDT (16.12.2026 19:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’583,53000000 USDT (16.12.2026 19:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,23000000 USDT (16.12.2026 19:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’583,53000000 USDT (16.12.2026 19:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,23000000 USDT (16.12.2026 19:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’583,53000000 USDT (16.12.2026 19:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,23000000 USDT (16.12.2026 19:16 UTC).

## Letzte 15 Trades

- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 19:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06880000, Hyperliquid-Kurs 0,06879000 USDT. Stop 0,06588571 USDT aus 3 × ATR (0,00097143), Menge 13,16606810, Einsatz 0,91 USDT, geplantes Verlustrisiko 0,04 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 19:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06850000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,01 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 19:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06880000, Hyperliquid-Kurs 0,06879000 USDT. Stop 0,06588571 USDT aus 3 × ATR (0,00097143), Menge 35,38419808, Einsatz 2,43 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 19:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06850000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06880000, Hyperliquid-Kurs 0,06879000 USDT. Stop 0,06297143 USDT aus 3 × ATR (0,00097143), Menge 8’257,50224926, Einsatz 568,12 USDT, geplantes Verlustrisiko 49,22 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 16.12.2026 19:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06850000 USDT, Gebühr 0,57 USDT, Ergebnis vor Gebühren -2,48 USDT, nach Gebühren -3,61 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 19:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06880000, Hyperliquid-Kurs 0,06879000 USDT. Stop 0,06297143 USDT aus 3 × ATR (0,00097143), Menge 60,04528422, Einsatz 4,13 USDT, geplantes Verlustrisiko 0,36 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 19:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06850000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,03 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06620000, Hyperliquid-Kurs 0,06600000 USDT. Stop 0,06028571 USDT aus 3 × ATR (0,00098571), Menge 8’151,06337028, Einsatz 539,60 USDT, geplantes Verlustrisiko 49,24 USDT, Einstiegsgebühr 0,54 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 19:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186100, Hyperliquid-Kurs 0,00186000 USDT. Stop 0,00198100 USDT aus 3 × ATR (0,00002000), Menge 13’418,03957322, Einsatz 24,97 USDT, geplantes Verlustrisiko 1,66 USDT, Einstiegsgebühr 0,02 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186100, Hyperliquid-Kurs 0,00185900 USDT. Stop 0,00174571 USDT aus 3 × ATR (0,00001921), Menge 414’779,75934388, Einsatz 771,91 USDT, geplantes Verlustrisiko 49,31 USDT, Einstiegsgebühr 0,77 USDT.
  - Ausstieg 16.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186300 USDT, Gebühr 0,77 USDT, Ergebnis vor Gebühren 0,83 USDT, nach Gebühren -0,72 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80300000, Hyperliquid-Kurs 1,80020000 USDT. Stop 1,93371429 USDT aus 3 × ATR (0,02178571), Menge 130,39031761, Einsatz 235,09 USDT, geplantes Verlustrisiko 17,53 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 19:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80600000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren -0,39 USDT, nach Gebühren -0,86 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09650000, Hyperliquid-Kurs 0,09637800 USDT. Stop 0,08557143 USDT aus 3 × ATR (0,00182143), Menge 4’430,41141088, Einsatz 427,53 USDT, geplantes Verlustrisiko 49,22 USDT, Einstiegsgebühr 0,43 USDT.
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31640000, Hyperliquid-Kurs 0,31590000 USDT. Stop 0,28910000 USDT aus 3 × ATR (0,00455000), Menge 1’763,90250033, Einsatz 558,10 USDT, geplantes Verlustrisiko 49,22 USDT, Einstiegsgebühr 0,56 USDT.
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 19:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01103000, Hyperliquid-Kurs 0,01102800 USDT. Stop 0,01202429 USDT aus 3 × ATR (0,00016571), Menge 1’550,57735797, Einsatz 17,10 USDT, geplantes Verlustrisiko 1,58 USDT, Einstiegsgebühr 0,02 USDT.
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 15:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00283000, Hyperliquid-Kurs 0,00282300 USDT. Stop 0,00259857 USDT aus 3 × ATR (0,00003857), Menge 111’731,83950544, Einsatz 316,20 USDT, geplantes Verlustrisiko 26,46 USDT, Einstiegsgebühr 0,32 USDT.
  - Ausstieg 16.12.2026 19:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00280000 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren -3,35 USDT, nach Gebühren -3,98 USDT.
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 19:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31680000, Hyperliquid-Kurs 0,31640000 USDT. Stop 0,34410000 USDT aus 3 × ATR (0,00455000), Menge 1’637,27890765, Einsatz 518,69 USDT, geplantes Verlustrisiko 45,78 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 16.12.2026 19:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31630000 USDT, Gebühr 0,52 USDT, Ergebnis vor Gebühren 0,82 USDT, nach Gebühren -0,22 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,90000000, Hyperliquid-Kurs 84,89500000 USDT. Stop 77,94000000 USDT aus 3 × ATR (1,16000000), Menge 3,08241770, Einsatz 261,70 USDT, geplantes Verlustrisiko 21,96 USDT, Einstiegsgebühr 0,26 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09340000, Hyperliquid-Kurs 0,09322400 USDT. Stop 0,08830000 USDT aus 3 × ATR (0,00170000), Menge 8’792,16160647, Einsatz 821,19 USDT, geplantes Verlustrisiko 46,44 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,85 USDT, Ergebnis vor Gebühren 26,38 USDT, nach Gebühren 24,71 USDT.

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
