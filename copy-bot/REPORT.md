# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 19:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’295,40 USDT wert (-7,05 %, Kursstand 16.12.2026 19:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’320,50 USDT | 3,21 % | 10,25 Pp. | 370 | 382,82 USDT | 0,89× |
| a | normal | 8’926,66 USDT | -10,73 % | -3,69 Pp. | 282 | 373,48 USDT | -2,95× |
| a | aggressiv | 8’660,69 USDT | -13,39 % | -6,35 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’839,75 USDT | -1,60 % | 5,44 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’759,41 USDT | -2,41 % | 4,64 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’516,02 USDT | -4,84 % | 2,21 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’847,65 USDT | -1,52 % | 9,06 Pp. | 538 | 387,17 USDT | 0,20× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’612,92 USDT | -3,87 % | 6,72 Pp. | 297 | 236,68 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’407,15 USDT | -5,93 % | 4,66 Pp. | 142 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’131,41 USDT | 1,31 % | 11,90 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’280,93 USDT | 2,81 % | 13,40 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’707,02 USDT | 7,07 % | 17,66 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’342,06000000 USDT (16.12.2026 19:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72920000 USDT (16.12.2026 19:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53400000 USDT (16.12.2026 19:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00234000 USDT (16.12.2026 19:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03908000 USDT (16.12.2026 19:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11950000 USDT (16.12.2026 19:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09930000 USDT (16.12.2026 19:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,31600000 USDT (16.12.2026 19:01 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05486100 USDT (16.12.2026 19:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01152857 USDT, Menge 68’036,18893723. Letzter Kurs 0,01212000 USDT (16.12.2026 19:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’342,06000000 USDT (16.12.2026 19:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72920000 USDT (16.12.2026 19:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53400000 USDT (16.12.2026 19:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00234000 USDT (16.12.2026 19:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03908000 USDT (16.12.2026 19:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11950000 USDT (16.12.2026 19:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09930000 USDT (16.12.2026 19:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,31600000 USDT (16.12.2026 19:01 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05486100 USDT (16.12.2026 19:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01152857 USDT, Menge 17’513,41294975. Letzter Kurs 0,01212000 USDT (16.12.2026 19:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’342,06000000 USDT (16.12.2026 19:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72920000 USDT (16.12.2026 19:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03908000 USDT (16.12.2026 19:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11950000 USDT (16.12.2026 19:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09930000 USDT (16.12.2026 19:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,31600000 USDT (16.12.2026 19:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’403,81000000 USDT (16.12.2026 19:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’403,81000000 USDT (16.12.2026 19:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’403,81000000 USDT (16.12.2026 19:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’342,06000000 USDT (16.12.2026 19:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72920000 USDT (16.12.2026 19:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10080000 USDT (16.12.2026 19:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53400000 USDT (16.12.2026 19:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,39000000 USDT (16.12.2026 19:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00234000 USDT (16.12.2026 19:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03908000 USDT (16.12.2026 19:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11950000 USDT (16.12.2026 19:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09930000 USDT (16.12.2026 19:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04402100 USDT (16.12.2026 19:01 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00280000 USDT (16.12.2026 19:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,31600000 USDT (16.12.2026 19:01 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05486100 USDT (16.12.2026 19:01 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:36 UTC, Stop 5,10000000 USDT, Menge 121,99342167. Letzter Kurs 5,57200000 USDT (16.12.2026 19:01 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,06485714 USDT, Menge 9’557,24871573. Letzter Kurs 0,06050000 USDT (16.12.2026 19:01 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:41 UTC, Stop 0,04091571 USDT, Menge 5’497,06267424. Letzter Kurs 0,03215000 USDT (16.12.2026 19:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 18:56 UTC, Stop 0,00174571 USDT, Menge 414’779,75934388. Letzter Kurs 0,00186100 USDT (16.12.2026 19:01 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 18:56 UTC, Stop 1,93371429 USDT, Menge 130,39031761. Letzter Kurs 1,80500000 USDT (16.12.2026 19:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01093714 USDT, Menge 40’834,84181179. Letzter Kurs 0,01212000 USDT (16.12.2026 19:01 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 19:01 UTC, Stop 0,34410000 USDT, Menge 1’637,27890765. Letzter Kurs 0,31680000 USDT (16.12.2026 19:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’342,06000000 USDT (16.12.2026 19:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72920000 USDT (16.12.2026 19:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10080000 USDT (16.12.2026 19:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53400000 USDT (16.12.2026 19:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,39000000 USDT (16.12.2026 19:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00234000 USDT (16.12.2026 19:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03908000 USDT (16.12.2026 19:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11950000 USDT (16.12.2026 19:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09930000 USDT (16.12.2026 19:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04402100 USDT (16.12.2026 19:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,31600000 USDT (16.12.2026 19:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 19:01 UTC, Stop 0,01093714 USDT, Menge 18’390,17690705. Letzter Kurs 0,01212000 USDT (16.12.2026 19:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’342,06000000 USDT (16.12.2026 19:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72920000 USDT (16.12.2026 19:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10080000 USDT (16.12.2026 19:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53400000 USDT (16.12.2026 19:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’403,81000000 USDT (16.12.2026 19:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,39000000 USDT (16.12.2026 19:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’403,81000000 USDT (16.12.2026 19:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,39000000 USDT (16.12.2026 19:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’403,81000000 USDT (16.12.2026 19:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,39000000 USDT (16.12.2026 19:01 UTC).

## Letzte 15 Trades

- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09340000, Hyperliquid-Kurs 0,09322400 USDT. Stop 0,08830000 USDT aus 3 × ATR (0,00170000), Menge 8’792,16160647, Einsatz 821,19 USDT, geplantes Verlustrisiko 46,44 USDT, Einstiegsgebühr 0,82 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,85 USDT, Ergebnis vor Gebühren 26,38 USDT, nach Gebühren 24,71 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09340000, Hyperliquid-Kurs 0,09322400 USDT. Stop 0,08830000 USDT aus 3 × ATR (0,00170000), Menge 2’523,18561212, Einsatz 235,67 USDT, geplantes Verlustrisiko 13,33 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,24 USDT, Ergebnis vor Gebühren 7,57 USDT, nach Gebühren 7,09 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09340000, Hyperliquid-Kurs 0,09322400 USDT. Stop 0,08320000 USDT aus 3 × ATR (0,00170000), Menge 4’784,27946625, Einsatz 446,85 USDT, geplantes Verlustrisiko 49,64 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,46 USDT, Ergebnis vor Gebühren 14,35 USDT, nach Gebühren 13,44 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,35140000, Hyperliquid-Kurs 0,35132000 USDT. Stop 0,38487143 USDT aus 3 × ATR (0,00557857), Menge 386,51592627, Einsatz 135,82 USDT, geplantes Verlustrisiko 13,22 USDT, Einstiegsgebühr 0,14 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,35650000 USDT, Gebühr 0,14 USDT, Ergebnis vor Gebühren -1,97 USDT, nach Gebühren -2,24 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06870000, Hyperliquid-Kurs 0,06851400 USDT. Stop 0,07427143 USDT aus 3 × ATR (0,00092857), Menge 6’060,30223337, Einsatz 416,34 USDT, geplantes Verlustrisiko 34,63 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06900000 USDT, Gebühr 0,42 USDT, Ergebnis vor Gebühren -1,82 USDT, nach Gebühren -2,65 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09340000, Hyperliquid-Kurs 0,09322400 USDT. Stop 0,08320000 USDT aus 3 × ATR (0,00170000), Menge 2’775,65620654, Einsatz 259,25 USDT, geplantes Verlustrisiko 28,80 USDT, Einstiegsgebühr 0,26 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,27 USDT, Ergebnis vor Gebühren 8,33 USDT, nach Gebühren 7,80 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 18:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09340000, Hyperliquid-Kurs 0,09322400 USDT. Stop 0,08320000 USDT aus 3 × ATR (0,00170000), Menge 16,84244920, Einsatz 1,57 USDT, geplantes Verlustrisiko 0,17 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 19:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09640000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,05 USDT, nach Gebühren 0,05 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 19:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01212000, Hyperliquid-Kurs 0,01211300 USDT. Stop 0,01152857 USDT aus 3 × ATR (0,00019714), Menge 68’036,18893723, Einsatz 824,60 USDT, geplantes Verlustrisiko 41,85 USDT, Einstiegsgebühr 0,82 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 19:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01212000, Hyperliquid-Kurs 0,01211300 USDT. Stop 0,01152857 USDT aus 3 × ATR (0,00019714), Menge 17’513,41294975, Einsatz 212,26 USDT, geplantes Verlustrisiko 10,77 USDT, Einstiegsgebühr 0,21 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 19:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01212000, Hyperliquid-Kurs 0,01211300 USDT. Stop 0,01093714 USDT aus 3 × ATR (0,00019714), Menge 40’834,84181179, Einsatz 494,92 USDT, geplantes Verlustrisiko 49,24 USDT, Einstiegsgebühr 0,49 USDT.
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 19:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31680000, Hyperliquid-Kurs 0,31640000 USDT. Stop 0,34410000 USDT aus 3 × ATR (0,00455000), Menge 1’637,27890765, Einsatz 518,69 USDT, geplantes Verlustrisiko 45,78 USDT, Einstiegsgebühr 0,52 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 19:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01212000, Hyperliquid-Kurs 0,01211300 USDT. Stop 0,01093714 USDT aus 3 × ATR (0,00019714), Menge 18’390,17690705, Einsatz 222,89 USDT, geplantes Verlustrisiko 22,18 USDT, Einstiegsgebühr 0,22 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 84,14000000, Hyperliquid-Kurs 84,09500000 USDT. Stop 77,90857143 USDT aus 3 × ATR (1,03857143), Menge 5,11961400, Einsatz 430,76 USDT, geplantes Verlustrisiko 32,73 USDT, Einstiegsgebühr 0,43 USDT.
  - Ausstieg 16.12.2026 18:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 84,96000000 USDT, Gebühr 0,43 USDT, Ergebnis vor Gebühren 4,20 USDT, nach Gebühren 3,33 USDT.
- **EIGEN (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06190000, Hyperliquid-Kurs 0,06180000 USDT. Stop 0,06790000 USDT aus 3 × ATR (0,00100000), Menge 1’948,30315376, Einsatz 120,60 USDT, geplantes Verlustrisiko 11,94 USDT, Einstiegsgebühr 0,12 USDT.
  - Ausstieg 16.12.2026 18:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06390000 USDT, Gebühr 0,12 USDT, Ergebnis vor Gebühren -3,90 USDT, nach Gebühren -4,14 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 18:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04793000 USDT. Stop 0,05325714 USDT aus 3 × ATR (0,00084286), Menge 9’600,67947872, Einsatz 462,75 USDT, geplantes Verlustrisiko 49,53 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 18:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04870000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren -4,80 USDT, nach Gebühren -5,73 USDT.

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
