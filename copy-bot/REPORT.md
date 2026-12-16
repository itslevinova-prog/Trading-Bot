# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 10:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’353,59 USDT wert (-6,46 %, Kursstand 16.12.2026 10:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’262,28 USDT | 2,62 % | 9,09 Pp. | 308 | 339,63 USDT | 1,12× |
| a | normal | 8’827,54 USDT | -11,72 % | -5,26 Pp. | 217 | 337,64 USDT | -3,03× |
| a | aggressiv | 8’535,58 USDT | -14,64 % | -8,18 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’831,33 USDT | -1,69 % | 4,78 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’742,74 USDT | -2,57 % | 3,89 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’483,66 USDT | -5,16 % | 1,30 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’960,77 USDT | -0,39 % | 9,64 Pp. | 366 | 273,02 USDT | 0,60× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’574,89 USDT | -4,25 % | 5,78 Pp. | 219 | 211,92 USDT | -1,83× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’349,51 USDT | -6,50 % | 3,52 Pp. | 119 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’123,43 USDT | 1,23 % | 11,26 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’264,86 USDT | 2,65 % | 12,68 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’676,08 USDT | 6,76 % | 16,79 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’364,62000000 USDT (16.12.2026 10:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73840000 USDT (16.12.2026 10:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54600000 USDT (16.12.2026 10:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231200 USDT (16.12.2026 10:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04184000 USDT (16.12.2026 10:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12020000 USDT (16.12.2026 10:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09810000 USDT (16.12.2026 10:36 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01117000 USDT (16.12.2026 10:36 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,31650000 USDT (16.12.2026 10:36 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 85,64000000 USDT (16.12.2026 10:36 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 10:16 UTC, Stop 0,89071429 USDT, Menge 520,01346947. Letzter Kurs 0,91100000 USDT (16.12.2026 10:36 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 10:21 UTC, Stop 0,06672143 USDT, Menge 6’765,76795952. Letzter Kurs 0,06940000 USDT (16.12.2026 10:36 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 10:31 UTC, Stop 0,04507143 USDT, Menge 62,84770194. Letzter Kurs 0,04820000 USDT (16.12.2026 10:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 10:31 UTC, Stop 0,10362143 USDT, Menge 0,00000000. Letzter Kurs 0,09790000 USDT (16.12.2026 10:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’364,62000000 USDT (16.12.2026 10:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73840000 USDT (16.12.2026 10:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54600000 USDT (16.12.2026 10:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231200 USDT (16.12.2026 10:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04184000 USDT (16.12.2026 10:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12020000 USDT (16.12.2026 10:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09810000 USDT (16.12.2026 10:36 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01117000 USDT (16.12.2026 10:36 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,31650000 USDT (16.12.2026 10:36 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 85,64000000 USDT (16.12.2026 10:36 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 10:16 UTC, Stop 0,89071429 USDT, Menge 386,82930762. Letzter Kurs 0,91100000 USDT (16.12.2026 10:36 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 10:21 UTC, Stop 0,06672143 USDT, Menge 102,75428537. Letzter Kurs 0,06940000 USDT (16.12.2026 10:36 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 10:31 UTC, Stop 0,04507143 USDT, Menge 136,62443898. Letzter Kurs 0,04820000 USDT (16.12.2026 10:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’364,62000000 USDT (16.12.2026 10:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73840000 USDT (16.12.2026 10:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04184000 USDT (16.12.2026 10:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12020000 USDT (16.12.2026 10:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09810000 USDT (16.12.2026 10:36 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,31650000 USDT (16.12.2026 10:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’675,51000000 USDT (16.12.2026 10:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’675,51000000 USDT (16.12.2026 10:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’675,51000000 USDT (16.12.2026 10:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’364,62000000 USDT (16.12.2026 10:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73840000 USDT (16.12.2026 10:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09790000 USDT (16.12.2026 10:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54600000 USDT (16.12.2026 10:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,78000000 USDT (16.12.2026 10:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231200 USDT (16.12.2026 10:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04184000 USDT (16.12.2026 10:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12020000 USDT (16.12.2026 10:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09810000 USDT (16.12.2026 10:36 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01651000 USDT (16.12.2026 10:36 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01117000 USDT (16.12.2026 10:36 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,31650000 USDT (16.12.2026 10:36 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 85,64000000 USDT (16.12.2026 10:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:26 UTC, Stop 0,08495714 USDT, Menge 3’525,79721345. Letzter Kurs 0,09670000 USDT (16.12.2026 10:36 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 10:16 UTC, Stop 0,86242857 USDT, Menge 602,86184036. Letzter Kurs 0,91100000 USDT (16.12.2026 10:36 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 10:21 UTC, Stop 0,06374286 USDT, Menge 4’563,37973128. Letzter Kurs 0,06940000 USDT (16.12.2026 10:36 UTC).
- **FOGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:26 UTC, Stop 0,00121000 USDT, Menge 326’934,45907405. Letzter Kurs 0,00106000 USDT (16.12.2026 10:36 UTC).
- **USELESS (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:26 UTC, Stop 0,09189057 USDT, Menge 1’531,94754757. Letzter Kurs 0,08118200 USDT (16.12.2026 10:36 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 10:31 UTC, Stop 0,04194286 USDT, Menge 7’844,83579836. Letzter Kurs 0,04820000 USDT (16.12.2026 10:36 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:31 UTC, Stop 0,38302857 USDT, Menge 891,70613556. Letzter Kurs 0,34920000 USDT (16.12.2026 10:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:36 UTC, Stop 0,00199514 USDT, Menge 1’926,45570798. Letzter Kurs 0,00186400 USDT (16.12.2026 10:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’364,62000000 USDT (16.12.2026 10:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73840000 USDT (16.12.2026 10:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09790000 USDT (16.12.2026 10:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54600000 USDT (16.12.2026 10:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,78000000 USDT (16.12.2026 10:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231200 USDT (16.12.2026 10:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04184000 USDT (16.12.2026 10:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12020000 USDT (16.12.2026 10:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09810000 USDT (16.12.2026 10:36 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01117000 USDT (16.12.2026 10:36 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,31650000 USDT (16.12.2026 10:36 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 85,64000000 USDT (16.12.2026 10:36 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 09:26 UTC, Stop 0,08495714 USDT, Menge 0,00000000. Letzter Kurs 0,09670000 USDT (16.12.2026 10:36 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 10:16 UTC, Stop 0,86242857 USDT, Menge 373,78131546. Letzter Kurs 0,91100000 USDT (16.12.2026 10:36 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 10:21 UTC, Stop 0,06374286 USDT, Menge 181,11315689. Letzter Kurs 0,06940000 USDT (16.12.2026 10:36 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 10:31 UTC, Stop 0,04194286 USDT, Menge 70,86707287. Letzter Kurs 0,04820000 USDT (16.12.2026 10:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’364,62000000 USDT (16.12.2026 10:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73840000 USDT (16.12.2026 10:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09790000 USDT (16.12.2026 10:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54600000 USDT (16.12.2026 10:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’675,51000000 USDT (16.12.2026 10:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,78000000 USDT (16.12.2026 10:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’675,51000000 USDT (16.12.2026 10:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,78000000 USDT (16.12.2026 10:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’675,51000000 USDT (16.12.2026 10:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,78000000 USDT (16.12.2026 10:36 UTC).

## Letzte 15 Trades

- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 10:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06700000, Hyperliquid-Kurs 0,06680000 USDT. Stop 0,06505000 USDT aus 3 × ATR (0,00065000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 10:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06700000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 10:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186400, Hyperliquid-Kurs 0,00186400 USDT. Stop 0,00199514 USDT aus 3 × ATR (0,00002186), Menge 1’926,45570798, Einsatz 3,59 USDT, geplantes Verlustrisiko 0,26 USDT, Einstiegsgebühr 0,00 USDT.
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 10:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12220000, Hyperliquid-Kurs 0,12220000 USDT. Stop 0,13248571 USDT aus 3 × ATR (0,00171429), Menge 1’916,68934241, Einsatz 234,22 USDT, geplantes Verlustrisiko 20,20 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 16.12.2026 10:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12200000 USDT, Gebühr 0,23 USDT, Ergebnis vor Gebühren 0,38 USDT, nach Gebühren -0,08 USDT.
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 10:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04320000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,03851143 USDT aus 3 × ATR (0,00078143), Menge 10’534,81035775, Einsatz 455,10 USDT, geplantes Verlustrisiko 49,78 USDT, Einstiegsgebühr 0,20 USDT.
  - Ausstieg 16.12.2026 10:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04312000 USDT, Gebühr 0,20 USDT, Ergebnis vor Gebühren -0,84 USDT, nach Gebühren -1,25 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 10:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04801000 USDT. Stop 0,04507143 USDT aus 3 × ATR (0,00104286), Menge 62,84770194, Einsatz 3,03 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 10:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09820000, Hyperliquid-Kurs 0,09827700 USDT. Stop 0,10362143 USDT aus 3 × ATR (0,00180714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 10:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04801000 USDT. Stop 0,04507143 USDT aus 3 × ATR (0,00104286), Menge 136,62443898, Einsatz 6,59 USDT, geplantes Verlustrisiko 0,44 USDT, Einstiegsgebühr 0,01 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 10:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04801000 USDT. Stop 0,04194286 USDT aus 3 × ATR (0,00104286), Menge 7’844,83579836, Einsatz 378,12 USDT, geplantes Verlustrisiko 49,79 USDT, Einstiegsgebühr 0,38 USDT.
- **ETHFI (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 10:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,34990000, Hyperliquid-Kurs 0,35011000 USDT. Stop 0,38302857 USDT aus 3 × ATR (0,00552143), Menge 891,70613556, Einsatz 312,01 USDT, geplantes Verlustrisiko 30,19 USDT, Einstiegsgebühr 0,31 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 10:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04801000 USDT. Stop 0,04194286 USDT aus 3 × ATR (0,00104286), Menge 70,86707287, Einsatz 3,42 USDT, geplantes Verlustrisiko 0,45 USDT, Einstiegsgebühr 0,00 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 09:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04770000, Hyperliquid-Kurs 0,04768000 USDT. Stop 0,05074286 USDT aus 3 × ATR (0,00101429), Menge 23,62615241, Einsatz 1,13 USDT, geplantes Verlustrisiko 0,07 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 10:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04840000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,02 USDT.
- **APE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 09:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04770000, Hyperliquid-Kurs 0,04768000 USDT. Stop 0,05074286 USDT aus 3 × ATR (0,00101429), Menge 68,96143036, Einsatz 3,29 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 10:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04840000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,05 USDT, nach Gebühren -0,05 USDT.
- **SOPH (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 09:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00060000, Hyperliquid-Kurs 0,00059400 USDT. Stop 0,00069857 USDT aus 3 × ATR (0,00001643), Menge 499’092,83294174, Einsatz 299,46 USDT, geplantes Verlustrisiko 49,84 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 16.12.2026 10:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00059000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren 4,99 USDT, nach Gebühren 4,40 USDT.
- **VIRTUAL (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 09:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,24580000, Hyperliquid-Kurs 0,24576000 USDT. Stop 0,22471429 USDT aus 3 × ATR (0,00351429), Menge 2’312,22747440, Einsatz 568,35 USDT, geplantes Verlustrisiko 49,84 USDT, Einstiegsgebühr 0,57 USDT.
  - Ausstieg 16.12.2026 10:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,24950000 USDT, Gebühr 0,58 USDT, Ergebnis vor Gebühren 8,56 USDT, nach Gebühren 7,41 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 09:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04770000, Hyperliquid-Kurs 0,04768000 USDT. Stop 0,05378571 USDT aus 3 × ATR (0,00101429), Menge 848,82558871, Einsatz 40,49 USDT, geplantes Verlustrisiko 5,25 USDT, Einstiegsgebühr 0,04 USDT.
  - Ausstieg 16.12.2026 10:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04840000 USDT, Gebühr 0,04 USDT, Ergebnis vor Gebühren -0,59 USDT, nach Gebühren -0,68 USDT.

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
