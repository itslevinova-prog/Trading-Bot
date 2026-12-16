# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 17:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’199,69 USDT wert (-8,00 %, Kursstand 16.12.2026 17:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’391,86 USDT | 3,92 % | 11,92 Pp. | 364 | 376,17 USDT | 0,82× |
| a | normal | 8’947,45 USDT | -10,53 % | -2,52 Pp. | 272 | 371,51 USDT | -3,00× |
| a | aggressiv | 8’762,96 USDT | -12,37 % | -4,37 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’853,61 USDT | -1,46 % | 6,54 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’786,82 USDT | -2,13 % | 5,87 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’569,23 USDT | -4,31 % | 3,70 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’921,99 USDT | -0,78 % | 10,73 Pp. | 505 | 363,68 USDT | 0,17× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’724,89 USDT | -2,75 % | 8,76 Pp. | 289 | 234,55 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’586,07 USDT | -4,14 % | 7,37 Pp. | 134 | 227,31 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’149,64 USDT | 1,50 % | 13,00 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’317,78 USDT | 3,18 % | 14,69 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’778,94 USDT | 7,79 % | 19,30 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’316,28000000 USDT (16.12.2026 17:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,72020000 USDT (16.12.2026 17:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52400000 USDT (16.12.2026 17:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00228800 USDT (16.12.2026 17:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03947000 USDT (16.12.2026 17:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11750000 USDT (16.12.2026 17:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09730000 USDT (16.12.2026 17:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 8,58976757. Letzter Kurs 0,06520000 USDT (16.12.2026 17:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,26800000 USDT (16.12.2026 17:16 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,85871429 USDT, Menge 463,80559162. Letzter Kurs 0,80800000 USDT (16.12.2026 17:16 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05422100 USDT (16.12.2026 17:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 17:16 UTC, Stop 0,07055000 USDT, Menge 6’732,89596635. Letzter Kurs 0,06770000 USDT (16.12.2026 17:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’316,28000000 USDT (16.12.2026 17:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,72020000 USDT (16.12.2026 17:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52400000 USDT (16.12.2026 17:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00228800 USDT (16.12.2026 17:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03947000 USDT (16.12.2026 17:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11750000 USDT (16.12.2026 17:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09730000 USDT (16.12.2026 17:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06315714 USDT, Menge 14,81215066. Letzter Kurs 0,06520000 USDT (16.12.2026 17:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,26800000 USDT (16.12.2026 17:16 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,85871429 USDT, Menge 300,81187238. Letzter Kurs 0,80800000 USDT (16.12.2026 17:16 UTC).
- **PURR (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04980900 USDT, Menge 0,00000000. Letzter Kurs 0,05422100 USDT (16.12.2026 17:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 17:06 UTC, Stop 0,08734286 USDT, Menge 0,00000000. Letzter Kurs 0,09230000 USDT (16.12.2026 17:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 17:16 UTC, Stop 0,07055000 USDT, Menge 196,72368814. Letzter Kurs 0,06770000 USDT (16.12.2026 17:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’316,28000000 USDT (16.12.2026 17:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,72020000 USDT (16.12.2026 17:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03947000 USDT (16.12.2026 17:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11750000 USDT (16.12.2026 17:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09730000 USDT (16.12.2026 17:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,26800000 USDT (16.12.2026 17:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 42’956,91000000 USDT (16.12.2026 17:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 42’956,91000000 USDT (16.12.2026 17:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 42’956,91000000 USDT (16.12.2026 17:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’316,28000000 USDT (16.12.2026 17:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,72020000 USDT (16.12.2026 17:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09690000 USDT (16.12.2026 17:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52400000 USDT (16.12.2026 17:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,19000000 USDT (16.12.2026 17:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00228800 USDT (16.12.2026 17:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03947000 USDT (16.12.2026 17:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11750000 USDT (16.12.2026 17:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09730000 USDT (16.12.2026 17:16 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,05980000 USDT (16.12.2026 17:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04317000 USDT (16.12.2026 17:16 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:26 UTC, Stop 0,28522857 USDT, Menge 1’632,24461504. Letzter Kurs 0,31030000 USDT (16.12.2026 17:16 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 15:46 UTC, Stop 0,00259857 USDT, Menge 111’731,83950544. Letzter Kurs 0,00276000 USDT (16.12.2026 17:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 11’293,59102171. Letzter Kurs 0,06520000 USDT (16.12.2026 17:16 UTC).
- **BCH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:36 UTC, Stop 188,38571429 USDT, Menge 1,68460629. Letzter Kurs 177,00000000 USDT (16.12.2026 17:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,26800000 USDT (16.12.2026 17:16 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,90242857 USDT, Menge 557,05646099. Letzter Kurs 0,80800000 USDT (16.12.2026 17:16 UTC).
- **PURR (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 0,04570800 USDT, Menge 3’883,77523575. Letzter Kurs 0,05422100 USDT (16.12.2026 17:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:06 UTC, Stop 0,08228571 USDT, Menge 4’819,48947173. Letzter Kurs 0,09230000 USDT (16.12.2026 17:16 UTC).
- **CC (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 17:06 UTC, Stop 0,06266114 USDT, Menge 5’998,75320096. Letzter Kurs 0,07020600 USDT (16.12.2026 17:16 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:11 UTC, Stop 0,05310000 USDT, Menge 580,72978911. Letzter Kurs 0,04790000 USDT (16.12.2026 17:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:16 UTC, Stop 0,07340000 USDT, Menge 8’493,77457713. Letzter Kurs 0,06770000 USDT (16.12.2026 17:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 17:16 UTC, Stop 0,01314143 USDT, Menge 2’330,23664437. Letzter Kurs 0,01198000 USDT (16.12.2026 17:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’316,28000000 USDT (16.12.2026 17:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,72020000 USDT (16.12.2026 17:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09690000 USDT (16.12.2026 17:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52400000 USDT (16.12.2026 17:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,19000000 USDT (16.12.2026 17:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00228800 USDT (16.12.2026 17:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03947000 USDT (16.12.2026 17:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11750000 USDT (16.12.2026 17:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09730000 USDT (16.12.2026 17:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04317000 USDT (16.12.2026 17:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:11 UTC, Stop 0,06101429 USDT, Menge 121,99105235. Letzter Kurs 0,06520000 USDT (16.12.2026 17:16 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,26800000 USDT (16.12.2026 17:16 UTC).
- **PENDLE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 0,90242857 USDT, Menge 283,29617344. Letzter Kurs 0,80800000 USDT (16.12.2026 17:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 17:16 UTC, Stop 0,07340000 USDT, Menge 559,55087031. Letzter Kurs 0,06770000 USDT (16.12.2026 17:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’316,28000000 USDT (16.12.2026 17:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,72020000 USDT (16.12.2026 17:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09690000 USDT (16.12.2026 17:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52400000 USDT (16.12.2026 17:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 17:16 UTC, Stop 0,07340000 USDT, Menge 23,28169627. Letzter Kurs 0,06770000 USDT (16.12.2026 17:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 17:16 UTC, Stop 0,01314143 USDT, Menge 0,00000000. Letzter Kurs 0,01198000 USDT (16.12.2026 17:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 42’956,91000000 USDT (16.12.2026 17:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,19000000 USDT (16.12.2026 17:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 42’956,91000000 USDT (16.12.2026 17:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,19000000 USDT (16.12.2026 17:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 42’956,91000000 USDT (16.12.2026 17:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,19000000 USDT (16.12.2026 17:16 UTC).

## Letzte 15 Trades

- **AERO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,33027143 USDT aus 3 × ATR (0,00425714), Menge 1’434,44415514, Einsatz 455,44 USDT, geplantes Verlustrisiko 19,25 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31660000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren 1,29 USDT, nach Gebühren 0,38 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,33027143 USDT aus 3 × ATR (0,00425714), Menge 41,91200132, Einsatz 13,31 USDT, geplantes Verlustrisiko 0,56 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31660000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,04 USDT, nach Gebühren 0,01 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,34304286 USDT aus 3 × ATR (0,00425714), Menge 1’890,17815026, Einsatz 600,13 USDT, geplantes Verlustrisiko 49,53 USDT, Einstiegsgebühr 0,60 USDT.
  - Ausstieg 16.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31660000 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren 1,70 USDT, nach Gebühren 0,50 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,34304286 USDT aus 3 × ATR (0,00425714), Menge 115,95493169, Einsatz 36,82 USDT, geplantes Verlustrisiko 3,04 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 16.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31660000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren 0,10 USDT, nach Gebühren 0,03 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 17:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31750000, Hyperliquid-Kurs 0,31755000 USDT. Stop 0,34304286 USDT aus 3 × ATR (0,00425714), Menge 4,96016770, Einsatz 1,57 USDT, geplantes Verlustrisiko 0,13 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 17:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31660000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06747900 USDT. Stop 0,07055000 USDT aus 3 × ATR (0,00095000), Menge 6’732,89596635, Einsatz 455,82 USDT, geplantes Verlustrisiko 20,12 USDT, Einstiegsgebühr 0,46 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06747900 USDT. Stop 0,07055000 USDT aus 3 × ATR (0,00095000), Menge 196,72368814, Einsatz 13,32 USDT, geplantes Verlustrisiko 0,59 USDT, Einstiegsgebühr 0,01 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06747900 USDT. Stop 0,07340000 USDT aus 3 × ATR (0,00095000), Menge 8’493,77457713, Einsatz 575,03 USDT, geplantes Verlustrisiko 49,61 USDT, Einstiegsgebühr 0,58 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01198000, Hyperliquid-Kurs 0,01197700 USDT. Stop 0,01314143 USDT aus 3 × ATR (0,00019357), Menge 2’330,23664437, Einsatz 27,92 USDT, geplantes Verlustrisiko 2,76 USDT, Einstiegsgebühr 0,03 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06747900 USDT. Stop 0,07340000 USDT aus 3 × ATR (0,00095000), Menge 559,55087031, Einsatz 37,88 USDT, geplantes Verlustrisiko 3,27 USDT, Einstiegsgebühr 0,04 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06747900 USDT. Stop 0,07340000 USDT aus 3 × ATR (0,00095000), Menge 23,28169627, Einsatz 1,58 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 17:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01198000, Hyperliquid-Kurs 0,01197700 USDT. Stop 0,01314143 USDT aus 3 × ATR (0,00019357), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01148929 USDT aus 3 × ATR (0,00019357), Menge 37’618,21514263, Einsatz 454,05 USDT, geplantes Verlustrisiko 22,73 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren -0,38 USDT, nach Gebühren -1,28 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01148929 USDT aus 3 × ATR (0,00019357), Menge 765,49263578, Einsatz 9,24 USDT, geplantes Verlustrisiko 0,46 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,03 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 17:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01207000, Hyperliquid-Kurs 0,01206300 USDT. Stop 0,01090857 USDT aus 3 × ATR (0,00019357), Menge 41’869,14658272, Einsatz 505,36 USDT, geplantes Verlustrisiko 49,59 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 17:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01206000 USDT, Gebühr 0,50 USDT, Ergebnis vor Gebühren -0,42 USDT, nach Gebühren -1,43 USDT.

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
