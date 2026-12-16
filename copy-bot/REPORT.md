# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 20:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’391,34 USDT wert (-6,09 %, Kursstand 16.12.2026 20:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’289,39 USDT | 2,89 % | 8,98 Pp. | 375 | 389,22 USDT | 0,85× |
| a | normal | 8’949,43 USDT | -10,51 % | -4,42 Pp. | 287 | 374,96 USDT | -2,95× |
| a | aggressiv | 8’626,85 USDT | -13,73 % | -7,64 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’825,87 USDT | -1,74 % | 4,35 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’731,92 USDT | -2,68 % | 3,41 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’462,67 USDT | -5,37 % | 0,71 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’802,09 USDT | -1,98 % | 7,69 Pp. | 570 | 410,32 USDT | 0,15× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’598,53 USDT | -4,01 % | 5,65 Pp. | 308 | 238,36 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’357,60 USDT | -6,42 % | 3,24 Pp. | 142 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’126,71 USDT | 1,27 % | 10,93 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’271,64 USDT | 2,72 % | 12,38 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’690,79 USDT | 6,91 % | 16,57 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’355,16000000 USDT (16.12.2026 20:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73140000 USDT (16.12.2026 20:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53100000 USDT (16.12.2026 20:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00235600 USDT (16.12.2026 20:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03864000 USDT (16.12.2026 20:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11990000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,34100000 USDT (16.12.2026 20:56 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05339700 USDT (16.12.2026 20:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00193500 USDT, Menge 411’833,21709686. Letzter Kurs 0,00187000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 20:56 UTC, Stop 0,09497143 USDT, Menge 48,16990333. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’355,16000000 USDT (16.12.2026 20:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73140000 USDT (16.12.2026 20:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53100000 USDT (16.12.2026 20:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00235600 USDT (16.12.2026 20:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03864000 USDT (16.12.2026 20:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11990000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,34100000 USDT (16.12.2026 20:56 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05339700 USDT (16.12.2026 20:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00193500 USDT, Menge 89’008,12300566. Letzter Kurs 0,00187000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 20:56 UTC, Stop 0,09497143 USDT, Menge 68,40688551. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 20:56 UTC, Stop 0,96235714 USDT, Menge 0,00000000. Letzter Kurs 0,92700000 USDT (16.12.2026 20:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’355,16000000 USDT (16.12.2026 20:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73140000 USDT (16.12.2026 20:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03864000 USDT (16.12.2026 20:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11990000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,34100000 USDT (16.12.2026 20:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’851,78000000 USDT (16.12.2026 20:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’851,78000000 USDT (16.12.2026 20:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’851,78000000 USDT (16.12.2026 20:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’355,16000000 USDT (16.12.2026 20:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73140000 USDT (16.12.2026 20:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10160000 USDT (16.12.2026 20:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53100000 USDT (16.12.2026 20:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,11000000 USDT (16.12.2026 20:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00235600 USDT (16.12.2026 20:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03864000 USDT (16.12.2026 20:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11990000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04477800 USDT (16.12.2026 20:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,34100000 USDT (16.12.2026 20:56 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05339700 USDT (16.12.2026 20:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:06 UTC, Stop 77,94000000 USDT, Menge 3,08241770. Letzter Kurs 85,34000000 USDT (16.12.2026 20:56 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:11 UTC, Stop 0,28910000 USDT, Menge 1’763,90250033. Letzter Kurs 0,31910000 USDT (16.12.2026 20:56 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,06028571 USDT, Menge 8’151,06337028. Letzter Kurs 0,06610000 USDT (16.12.2026 20:56 UTC).
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 20:31 UTC, Stop 0,13194286 USDT, Menge 104,08538645. Letzter Kurs 0,12180000 USDT (16.12.2026 20:56 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 20:41 UTC, Stop 0,05537143 USDT, Menge 8’298,64271595. Letzter Kurs 0,06070000 USDT (16.12.2026 20:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 20:46 UTC, Stop 0,07465714 USDT, Menge 8’042,78799040. Letzter Kurs 0,06870000 USDT (16.12.2026 20:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00199500 USDT, Menge 395’603,91683627. Letzter Kurs 0,00187000 USDT (16.12.2026 20:56 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 20:51 UTC, Stop 0,05372857 USDT, Menge 8’138,38253722. Letzter Kurs 0,04810000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 20:56 UTC, Stop 0,08944286 USDT, Menge 1’493,76664764. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’355,16000000 USDT (16.12.2026 20:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73140000 USDT (16.12.2026 20:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10160000 USDT (16.12.2026 20:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53100000 USDT (16.12.2026 20:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,11000000 USDT (16.12.2026 20:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00235600 USDT (16.12.2026 20:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03864000 USDT (16.12.2026 20:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11990000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04477800 USDT (16.12.2026 20:56 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,34100000 USDT (16.12.2026 20:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 20:51 UTC, Stop 0,00199500 USDT, Menge 97’985,28507657. Letzter Kurs 0,00187000 USDT (16.12.2026 20:56 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 20:51 UTC, Stop 0,05372857 USDT, Menge 0,00000000. Letzter Kurs 0,04810000 USDT (16.12.2026 20:56 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 20:56 UTC, Stop 0,08944286 USDT, Menge 55,15053254. Letzter Kurs 0,10050000 USDT (16.12.2026 20:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’355,16000000 USDT (16.12.2026 20:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73140000 USDT (16.12.2026 20:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10160000 USDT (16.12.2026 20:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53100000 USDT (16.12.2026 20:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’851,78000000 USDT (16.12.2026 20:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,11000000 USDT (16.12.2026 20:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’851,78000000 USDT (16.12.2026 20:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,11000000 USDT (16.12.2026 20:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’851,78000000 USDT (16.12.2026 20:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,11000000 USDT (16.12.2026 20:56 UTC).

## Letzte 15 Trades

- **PENGU (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 20:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00313000, Hyperliquid-Kurs 0,00312700 USDT. Stop 0,00285271 USDT aus 3 × ATR (0,00004621), Menge 46’585,48269514, Einsatz 145,81 USDT, geplantes Verlustrisiko 13,20 USDT, Einstiegsgebühr 0,15 USDT.
  - Ausstieg 16.12.2026 20:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00314700 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren 0,79 USDT, nach Gebühren 0,50 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 20:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10050000, Hyperliquid-Kurs 0,10040000 USDT. Stop 0,09497143 USDT aus 3 × ATR (0,00184286), Menge 48,16990333, Einsatz 4,84 USDT, geplantes Verlustrisiko 0,28 USDT, Einstiegsgebühr 0,00 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 20:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10050000, Hyperliquid-Kurs 0,10040000 USDT. Stop 0,09497143 USDT aus 3 × ATR (0,00184286), Menge 68,40688551, Einsatz 6,87 USDT, geplantes Verlustrisiko 0,39 USDT, Einstiegsgebühr 0,01 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 20:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92700000, Hyperliquid-Kurs 0,92470000 USDT. Stop 0,96235714 USDT aus 3 × ATR (0,01178571), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 20:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10050000, Hyperliquid-Kurs 0,10040000 USDT. Stop 0,08944286 USDT aus 3 × ATR (0,00184286), Menge 1’493,76664764, Einsatz 150,12 USDT, geplantes Verlustrisiko 16,80 USDT, Einstiegsgebühr 0,15 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 20:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,10050000, Hyperliquid-Kurs 0,10040000 USDT. Stop 0,08944286 USDT aus 3 × ATR (0,00184286), Menge 55,15053254, Einsatz 5,54 USDT, geplantes Verlustrisiko 0,62 USDT, Einstiegsgebühr 0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 20:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09680000, Hyperliquid-Kurs 0,09693300 USDT. Stop 0,09140000 USDT aus 3 × ATR (0,00180000), Menge 8’190,31945021, Einsatz 792,82 USDT, geplantes Verlustrisiko 45,77 USDT, Einstiegsgebühr 0,79 USDT.
  - Ausstieg 16.12.2026 20:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09610000 USDT, Gebühr 0,79 USDT, Ergebnis vor Gebühren -5,73 USDT, nach Gebühren -7,31 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 20:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09680000, Hyperliquid-Kurs 0,09693300 USDT. Stop 0,09140000 USDT aus 3 × ATR (0,00180000), Menge 1’830,92933082, Einsatz 177,23 USDT, geplantes Verlustrisiko 10,23 USDT, Einstiegsgebühr 0,18 USDT.
  - Ausstieg 16.12.2026 20:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09610000 USDT, Gebühr 0,18 USDT, Ergebnis vor Gebühren -1,28 USDT, nach Gebühren -1,63 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 20:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09680000, Hyperliquid-Kurs 0,09693300 USDT. Stop 0,08600000 USDT aus 3 × ATR (0,00180000), Menge 4’472,32234633, Einsatz 432,92 USDT, geplantes Verlustrisiko 49,12 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 16.12.2026 20:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09610000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren -3,13 USDT, nach Gebühren -3,99 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 20:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01220000, Hyperliquid-Kurs 0,01219600 USDT. Stop 0,01340857 USDT aus 3 × ATR (0,00020143), Menge 39’752,92537375, Einsatz 484,99 USDT, geplantes Verlustrisiko 49,06 USDT, Einstiegsgebühr 0,48 USDT.
  - Ausstieg 16.12.2026 20:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01223000 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren -1,19 USDT, nach Gebühren -2,16 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 20:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80500000, Hyperliquid-Kurs 1,80550000 USDT. Stop 1,94171429 USDT aus 3 × ATR (0,02278571), Menge 127,50925921, Einsatz 230,15 USDT, geplantes Verlustrisiko 17,91 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 16.12.2026 20:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80700000 USDT, Gebühr 0,23 USDT, Ergebnis vor Gebühren -0,26 USDT, nach Gebühren -0,72 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 20:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09680000, Hyperliquid-Kurs 0,09693300 USDT. Stop 0,08600000 USDT aus 3 × ATR (0,00180000), Menge 2’083,76296454, Einsatz 201,71 USDT, geplantes Verlustrisiko 22,89 USDT, Einstiegsgebühr 0,20 USDT.
  - Ausstieg 16.12.2026 20:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09610000 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren -1,46 USDT, nach Gebühren -1,86 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 20:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00187500, Hyperliquid-Kurs 0,00187100 USDT. Stop 0,00193500 USDT aus 3 × ATR (0,00002000), Menge 411’833,21709686, Einsatz 772,19 USDT, geplantes Verlustrisiko 26,28 USDT, Einstiegsgebühr 0,77 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 20:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00187500, Hyperliquid-Kurs 0,00187100 USDT. Stop 0,00193500 USDT aus 3 × ATR (0,00002000), Menge 89’008,12300566, Einsatz 166,89 USDT, geplantes Verlustrisiko 5,68 USDT, Einstiegsgebühr 0,17 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 20:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00187500, Hyperliquid-Kurs 0,00187100 USDT. Stop 0,00199500 USDT aus 3 × ATR (0,00002000), Menge 395’603,91683627, Einsatz 741,76 USDT, geplantes Verlustrisiko 49,00 USDT, Einstiegsgebühr 0,74 USDT.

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
