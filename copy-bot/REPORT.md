# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 11:56 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’424,00 USDT wert (-5,76 %, Kursstand 16.12.2026 11:56 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’265,90 USDT | 2,66 % | 8,42 Pp. | 317 | 345,12 USDT | 1,03× |
| a | normal | 8’842,00 USDT | -11,58 % | -5,82 Pp. | 225 | 344,70 USDT | -3,07× |
| a | aggressiv | 8’527,34 USDT | -14,73 % | -8,97 Pp. | 105 | 335,72 USDT | -4,47× |
| b | vorsichtig | 9’821,14 USDT | -1,79 % | 3,97 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’722,57 USDT | -2,77 % | 2,99 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’444,51 USDT | -5,55 % | 0,21 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’967,85 USDT | -0,32 % | 9,03 Pp. | 390 | 286,44 USDT | 0,53× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’560,75 USDT | -4,39 % | 4,96 Pp. | 231 | 215,97 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’322,67 USDT | -6,77 % | 2,58 Pp. | 119 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’116,09 USDT | 1,16 % | 10,51 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’250,11 USDT | 2,50 % | 11,85 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’648,14 USDT | 6,48 % | 15,83 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’376,34000000 USDT (16.12.2026 11:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73670000 USDT (16.12.2026 11:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54000000 USDT (16.12.2026 11:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231900 USDT (16.12.2026 11:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04167000 USDT (16.12.2026 11:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11980000 USDT (16.12.2026 11:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09810000 USDT (16.12.2026 11:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01110000 USDT (16.12.2026 11:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 86,10000000 USDT (16.12.2026 11:56 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 10:41 UTC, Stop 0,06885000 USDT, Menge 7’031,28357215. Letzter Kurs 0,06680000 USDT (16.12.2026 11:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 262,34485766. Letzter Kurs 1,79300000 USDT (16.12.2026 11:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00193057 USDT, Menge 275,85381429. Letzter Kurs 0,00185700 USDT (16.12.2026 11:56 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:36 UTC, Stop 5,82192857 USDT, Menge 0,58729881. Letzter Kurs 5,60800000 USDT (16.12.2026 11:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 13’048,20799761. Letzter Kurs 0,06870000 USDT (16.12.2026 11:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’376,34000000 USDT (16.12.2026 11:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73670000 USDT (16.12.2026 11:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54000000 USDT (16.12.2026 11:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231900 USDT (16.12.2026 11:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04167000 USDT (16.12.2026 11:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11980000 USDT (16.12.2026 11:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09810000 USDT (16.12.2026 11:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01110000 USDT (16.12.2026 11:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 86,10000000 USDT (16.12.2026 11:56 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 10:41 UTC, Stop 0,06885000 USDT, Menge 155,37518093. Letzter Kurs 0,06680000 USDT (16.12.2026 11:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 194,36723783. Letzter Kurs 1,79300000 USDT (16.12.2026 11:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00193057 USDT, Menge 1’767,63411134. Letzter Kurs 0,00185700 USDT (16.12.2026 11:56 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:36 UTC, Stop 5,82192857 USDT, Menge 0,59115281. Letzter Kurs 5,60800000 USDT (16.12.2026 11:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 22’946,84580450. Letzter Kurs 0,06870000 USDT (16.12.2026 11:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’376,34000000 USDT (16.12.2026 11:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73670000 USDT (16.12.2026 11:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04167000 USDT (16.12.2026 11:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11980000 USDT (16.12.2026 11:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09810000 USDT (16.12.2026 11:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 762,22205843. Letzter Kurs 0,06870000 USDT (16.12.2026 11:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’004,31000000 USDT (16.12.2026 11:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’004,31000000 USDT (16.12.2026 11:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’004,31000000 USDT (16.12.2026 11:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’376,34000000 USDT (16.12.2026 11:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73670000 USDT (16.12.2026 11:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09870000 USDT (16.12.2026 11:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54000000 USDT (16.12.2026 11:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,00000000 USDT (16.12.2026 11:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231900 USDT (16.12.2026 11:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04167000 USDT (16.12.2026 11:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11980000 USDT (16.12.2026 11:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09810000 USDT (16.12.2026 11:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01110000 USDT (16.12.2026 11:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 86,10000000 USDT (16.12.2026 11:56 UTC).
- **USELESS (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:26 UTC, Stop 0,09189057 USDT, Menge 1’531,94754757. Letzter Kurs 0,08054100 USDT (16.12.2026 11:56 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:41 UTC, Stop 0,07080000 USDT, Menge 10’314,13472102. Letzter Kurs 0,06680000 USDT (16.12.2026 11:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 392,29564538. Letzter Kurs 1,79300000 USDT (16.12.2026 11:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00199614 USDT, Menge 180’339,65870170. Letzter Kurs 0,00185700 USDT (16.12.2026 11:56 UTC).
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:41 UTC, Stop 0,11148571 USDT, Menge 2’682,63764211. Letzter Kurs 0,12130000 USDT (16.12.2026 11:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 8’285,76408360. Letzter Kurs 0,06870000 USDT (16.12.2026 11:56 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,33930000 USDT, Menge 101,47229331. Letzter Kurs 0,31660000 USDT (16.12.2026 11:56 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06150000 USDT (16.12.2026 11:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:56 UTC, Stop 0,04181429 USDT, Menge 7’696,73507334. Letzter Kurs 0,04820000 USDT (16.12.2026 11:56 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:56 UTC, Stop 0,03764286 USDT, Menge 5’509,88187991. Letzter Kurs 0,03217000 USDT (16.12.2026 11:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’376,34000000 USDT (16.12.2026 11:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73670000 USDT (16.12.2026 11:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09870000 USDT (16.12.2026 11:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54000000 USDT (16.12.2026 11:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,00000000 USDT (16.12.2026 11:56 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231900 USDT (16.12.2026 11:56 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04167000 USDT (16.12.2026 11:56 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11980000 USDT (16.12.2026 11:56 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09810000 USDT (16.12.2026 11:56 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01110000 USDT (16.12.2026 11:56 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 86,10000000 USDT (16.12.2026 11:56 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 10:41 UTC, Stop 0,07080000 USDT, Menge 129,31050511. Letzter Kurs 0,06680000 USDT (16.12.2026 11:56 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 186,48629407. Letzter Kurs 1,79300000 USDT (16.12.2026 11:56 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00199614 USDT, Menge 503,95910123. Letzter Kurs 0,00185700 USDT (16.12.2026 11:56 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:36 UTC, Stop 6,00685714 USDT, Menge 0,33159053. Letzter Kurs 5,60800000 USDT (16.12.2026 11:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 12’126,03595605. Letzter Kurs 0,06870000 USDT (16.12.2026 11:56 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 11:56 UTC, Stop 0,04181429 USDT, Menge 42,39582223. Letzter Kurs 0,04820000 USDT (16.12.2026 11:56 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’376,34000000 USDT (16.12.2026 11:56 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73670000 USDT (16.12.2026 11:56 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09870000 USDT (16.12.2026 11:56 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54000000 USDT (16.12.2026 11:56 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 24,03345229. Letzter Kurs 0,06870000 USDT (16.12.2026 11:56 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,33930000 USDT, Menge 0,00000000. Letzter Kurs 0,31660000 USDT (16.12.2026 11:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’004,31000000 USDT (16.12.2026 11:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,00000000 USDT (16.12.2026 11:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’004,31000000 USDT (16.12.2026 11:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,00000000 USDT (16.12.2026 11:56 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’004,31000000 USDT (16.12.2026 11:56 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,00000000 USDT (16.12.2026 11:56 UTC).

## Letzte 15 Trades

- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90600000, Hyperliquid-Kurs 0,90390000 USDT. Stop 0,96471429 USDT aus 3 × ATR (0,00978571), Menge 605,82422161, Einsatz 548,88 USDT, geplantes Verlustrisiko 36,70 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 16.12.2026 11:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,90600000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -1,10 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90600000, Hyperliquid-Kurs 0,90390000 USDT. Stop 0,96471429 USDT aus 3 × ATR (0,00978571), Menge 1,30602451, Einsatz 1,18 USDT, geplantes Verlustrisiko 0,08 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,90600000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04796000 USDT. Stop 0,04181429 USDT aus 3 × ATR (0,00106429), Menge 7’696,73507334, Einsatz 370,98 USDT, geplantes Verlustrisiko 49,84 USDT, Einstiegsgebühr 0,37 USDT.
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03217000, Hyperliquid-Kurs 0,03242000 USDT. Stop 0,03764286 USDT aus 3 × ATR (0,00091214), Menge 5’509,88187991, Einsatz 177,25 USDT, geplantes Verlustrisiko 30,54 USDT, Einstiegsgebühr 0,18 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 11:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04820000, Hyperliquid-Kurs 0,04796000 USDT. Stop 0,04181429 USDT aus 3 × ATR (0,00106429), Menge 42,39582223, Einsatz 2,04 USDT, geplantes Verlustrisiko 0,27 USDT, Einstiegsgebühr 0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 10:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09670000, Hyperliquid-Kurs 0,09654900 USDT. Stop 0,10750000 USDT aus 3 × ATR (0,00180000), Menge 3’709,02137151, Einsatz 358,66 USDT, geplantes Verlustrisiko 40,81 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 16.12.2026 11:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09400000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren 10,01 USDT, nach Gebühren 9,31 USDT.
- **CFX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03164000, Hyperliquid-Kurs 0,03144400 USDT. Stop 0,02616714 USDT aus 3 × ATR (0,00091214), Menge 5’501,01100504, Einsatz 174,05 USDT, geplantes Verlustrisiko 30,42 USDT, Einstiegsgebühr 0,17 USDT.
  - Ausstieg 16.12.2026 11:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03265000 USDT, Gebühr 0,18 USDT, Ergebnis vor Gebühren 5,56 USDT, nach Gebühren 5,20 USDT.
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 26,56000000, Hyperliquid-Kurs 26,53800000 USDT. Stop 24,58428571 USDT aus 3 × ATR (0,32928571), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 26,44000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **CFX (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 11:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03164000, Hyperliquid-Kurs 0,03144400 USDT. Stop 0,02616714 USDT aus 3 × ATR (0,00091214), Menge 41,20340269, Einsatz 1,30 USDT, geplantes Verlustrisiko 0,23 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03265000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,04 USDT, nach Gebühren 0,04 USDT.
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06150000, Hyperliquid-Kurs 0,06147000 USDT. Stop 0,06655714 USDT aus 3 × ATR (0,00084286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 11:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06180000, Hyperliquid-Kurs 0,06174000 USDT. Stop 0,05927143 USDT aus 3 × ATR (0,00084286), Menge 14’488,10718426, Einsatz 895,37 USDT, geplantes Verlustrisiko 38,39 USDT, Einstiegsgebühr 0,90 USDT.
  - Ausstieg 16.12.2026 11:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06160000 USDT, Gebühr 0,89 USDT, Ergebnis vor Gebühren -2,90 USDT, nach Gebühren -4,69 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 11:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06180000, Hyperliquid-Kurs 0,06174000 USDT. Stop 0,05927143 USDT aus 3 × ATR (0,00084286), Menge 25’481,50845581, Einsatz 1’574,76 USDT, geplantes Verlustrisiko 67,52 USDT, Einstiegsgebühr 1,57 USDT.
  - Ausstieg 16.12.2026 11:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06160000 USDT, Gebühr 1,57 USDT, Ergebnis vor Gebühren -5,10 USDT, nach Gebühren -8,24 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 16.12.2026 11:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06180000, Hyperliquid-Kurs 0,06174000 USDT. Stop 0,05927143 USDT aus 3 × ATR (0,00084286), Menge 851,77742791, Einsatz 52,64 USDT, geplantes Verlustrisiko 2,26 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 11:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06160000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren -0,17 USDT, nach Gebühren -0,28 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06180000, Hyperliquid-Kurs 0,06174000 USDT. Stop 0,05674286 USDT aus 3 × ATR (0,00084286), Menge 9’617,57316114, Einsatz 594,37 USDT, geplantes Verlustrisiko 49,78 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 16.12.2026 11:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06160000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren -1,92 USDT, nach Gebühren -3,11 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 11:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06180000, Hyperliquid-Kurs 0,06174000 USDT. Stop 0,05674286 USDT aus 3 × ATR (0,00084286), Menge 13’394,74241493, Einsatz 827,80 USDT, geplantes Verlustrisiko 69,33 USDT, Einstiegsgebühr 0,83 USDT.
  - Ausstieg 16.12.2026 11:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06160000 USDT, Gebühr 0,83 USDT, Ergebnis vor Gebühren -2,68 USDT, nach Gebühren -4,33 USDT.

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
