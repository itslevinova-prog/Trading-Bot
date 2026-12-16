# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 08:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’534,33 USDT wert (-4,66 %, Kursstand 16.12.2026 08:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’219,18 USDT | 2,19 % | 6,85 Pp. | 286 | 329,06 USDT | 1,13× |
| a | normal | 8’812,79 USDT | -11,87 % | -7,22 Pp. | 196 | 332,43 USDT | -3,10× |
| a | aggressiv | 8’464,84 USDT | -15,35 % | -10,69 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’805,17 USDT | -1,95 % | 2,71 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’690,97 USDT | -3,09 % | 1,57 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’383,17 USDT | -6,17 % | -1,51 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’941,96 USDT | -0,58 % | 7,71 Pp. | 322 | 247,52 USDT | 0,56× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’543,78 USDT | -4,56 % | 3,73 Pp. | 199 | 206,88 USDT | -1,90× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’297,54 USDT | -7,02 % | 1,26 Pp. | 115 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’104,72 USDT | 1,05 % | 9,34 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’227,26 USDT | 2,27 % | 10,56 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’604,92 USDT | 6,05 % | 14,34 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’385,89000000 USDT (16.12.2026 08:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74410000 USDT (16.12.2026 08:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54900000 USDT (16.12.2026 08:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233100 USDT (16.12.2026 08:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04120000 USDT (16.12.2026 08:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12110000 USDT (16.12.2026 08:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09880000 USDT (16.12.2026 08:26 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04370314 USDT, Menge 0,00000000. Letzter Kurs 0,04600500 USDT (16.12.2026 08:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01117000 USDT (16.12.2026 08:26 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 120,35418866. Letzter Kurs 0,04820000 USDT (16.12.2026 08:26 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,68014286 USDT, Menge 662,20951611. Letzter Kurs 0,70800000 USDT (16.12.2026 08:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,32100000 USDT (16.12.2026 08:26 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06572857 USDT, Menge 0,00000000. Letzter Kurs 0,06670000 USDT (16.12.2026 08:26 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07192857 USDT, Menge 6’846,53628726. Letzter Kurs 0,06880000 USDT (16.12.2026 08:26 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:26 UTC, Stop 0,89278571 USDT, Menge 5,37118720. Letzter Kurs 0,92300000 USDT (16.12.2026 08:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’385,89000000 USDT (16.12.2026 08:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74410000 USDT (16.12.2026 08:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54900000 USDT (16.12.2026 08:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233100 USDT (16.12.2026 08:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04120000 USDT (16.12.2026 08:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12110000 USDT (16.12.2026 08:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09880000 USDT (16.12.2026 08:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01117000 USDT (16.12.2026 08:26 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 205,11078040. Letzter Kurs 0,04820000 USDT (16.12.2026 08:26 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 07:26 UTC, Stop 0,68014286 USDT, Menge 5,45214335. Letzter Kurs 0,70800000 USDT (16.12.2026 08:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,32100000 USDT (16.12.2026 08:26 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07192857 USDT, Menge 5’013,69362175. Letzter Kurs 0,06880000 USDT (16.12.2026 08:26 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:26 UTC, Stop 0,89278571 USDT, Menge 4,42121868. Letzter Kurs 0,92300000 USDT (16.12.2026 08:26 UTC).
- **BSV (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 16.12.2026 08:26 UTC, Stop 14,26642857 USDT, Menge 0,00000000. Letzter Kurs 13,84750000 USDT (16.12.2026 08:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’385,89000000 USDT (16.12.2026 08:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74410000 USDT (16.12.2026 08:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04120000 USDT (16.12.2026 08:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12110000 USDT (16.12.2026 08:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09880000 USDT (16.12.2026 08:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,32100000 USDT (16.12.2026 08:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’519,45000000 USDT (16.12.2026 08:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’519,45000000 USDT (16.12.2026 08:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’519,45000000 USDT (16.12.2026 08:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’385,89000000 USDT (16.12.2026 08:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74410000 USDT (16.12.2026 08:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09640000 USDT (16.12.2026 08:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54900000 USDT (16.12.2026 08:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,33000000 USDT (16.12.2026 08:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233100 USDT (16.12.2026 08:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04120000 USDT (16.12.2026 08:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12110000 USDT (16.12.2026 08:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09880000 USDT (16.12.2026 08:26 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01640000 USDT (16.12.2026 08:26 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04089729 USDT, Menge 2’495,70256682. Letzter Kurs 0,04600500 USDT (16.12.2026 08:26 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 119,51266806. Letzter Kurs 0,00189100 USDT (16.12.2026 08:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01117000 USDT (16.12.2026 08:26 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 3’275,22062527. Letzter Kurs 0,04820000 USDT (16.12.2026 08:26 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,65228571 USDT, Menge 874,21788430. Letzter Kurs 0,70800000 USDT (16.12.2026 08:26 UTC).
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:51 UTC, Stop 24,99857143 USDT, Menge 9,93593633. Letzter Kurs 26,98000000 USDT (16.12.2026 08:26 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:56 UTC, Stop 0,11311429 USDT, Menge 33,60082840. Letzter Kurs 0,12110000 USDT (16.12.2026 08:26 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:01 UTC, Stop 0,05735714 USDT, Menge 9’452,21639650. Letzter Kurs 0,06240000 USDT (16.12.2026 08:26 UTC).
- **ENS (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:01 UTC, Stop 3,08714286 USDT, Menge 9,45500685. Letzter Kurs 2,80000000 USDT (16.12.2026 08:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,32100000 USDT (16.12.2026 08:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:16 UTC, Stop 1,94728571 USDT, Menge 280,86534664. Letzter Kurs 1,81000000 USDT (16.12.2026 08:26 UTC).
- **CAKE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:16 UTC, Stop 1,44857143 USDT, Menge 0,00000000. Letzter Kurs 1,36100000 USDT (16.12.2026 08:26 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07505714 USDT, Menge 7’768,25523761. Letzter Kurs 0,06880000 USDT (16.12.2026 08:26 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:26 UTC, Stop 0,86257143 USDT, Menge 252,19273202. Letzter Kurs 0,92300000 USDT (16.12.2026 08:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’385,89000000 USDT (16.12.2026 08:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74410000 USDT (16.12.2026 08:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09640000 USDT (16.12.2026 08:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54900000 USDT (16.12.2026 08:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,33000000 USDT (16.12.2026 08:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233100 USDT (16.12.2026 08:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04120000 USDT (16.12.2026 08:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12110000 USDT (16.12.2026 08:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09880000 USDT (16.12.2026 08:26 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 236,84547978. Letzter Kurs 0,00189100 USDT (16.12.2026 08:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01117000 USDT (16.12.2026 08:26 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 325,31371279. Letzter Kurs 0,04820000 USDT (16.12.2026 08:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,32100000 USDT (16.12.2026 08:26 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06375714 USDT, Menge 0,00000000. Letzter Kurs 0,06670000 USDT (16.12.2026 08:26 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07505714 USDT, Menge 4’744,69575023. Letzter Kurs 0,06880000 USDT (16.12.2026 08:26 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:26 UTC, Stop 0,86257143 USDT, Menge 7,96146672. Letzter Kurs 0,92300000 USDT (16.12.2026 08:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’385,89000000 USDT (16.12.2026 08:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74410000 USDT (16.12.2026 08:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09640000 USDT (16.12.2026 08:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54900000 USDT (16.12.2026 08:26 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 30,13538223. Letzter Kurs 0,04820000 USDT (16.12.2026 08:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’519,45000000 USDT (16.12.2026 08:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,33000000 USDT (16.12.2026 08:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’519,45000000 USDT (16.12.2026 08:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,33000000 USDT (16.12.2026 08:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’519,45000000 USDT (16.12.2026 08:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,33000000 USDT (16.12.2026 08:26 UTC).

## Letzte 15 Trades

- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01198214 USDT aus 3 × ATR (0,00016929), Menge 221,42586662, Einsatz 2,77 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01246000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 08:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09760000, Hyperliquid-Kurs 0,09746300 USDT. Stop 0,10327857 USDT aus 3 × ATR (0,00189286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09760000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01198214 USDT aus 3 × ATR (0,00016929), Menge 520,30686774, Einsatz 6,50 USDT, geplantes Verlustrisiko 0,28 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01246000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,03 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01147429 USDT aus 3 × ATR (0,00016929), Menge 411,14761275, Einsatz 5,14 USDT, geplantes Verlustrisiko 0,43 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01246000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09760000, Hyperliquid-Kurs 0,09746300 USDT. Stop 0,10895714 USDT aus 3 × ATR (0,00189286), Menge 2’311,05844083, Einsatz 225,56 USDT, geplantes Verlustrisiko 26,72 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09760000 USDT, Gebühr 0,23 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,45 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01147429 USDT aus 3 × ATR (0,00016929), Menge 634,87307272, Einsatz 7,93 USDT, geplantes Verlustrisiko 0,66 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01246000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,03 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,89278571 USDT aus 3 × ATR (0,01007143), Menge 5,37118720, Einsatz 4,96 USDT, geplantes Verlustrisiko 0,17 USDT, Einstiegsgebühr 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,89278571 USDT aus 3 × ATR (0,01007143), Menge 4,42121868, Einsatz 4,08 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
- **BSV (Krypto, Hyperliquid), fallend · a/normal**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,84750000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 14,26642857 USDT aus 3 × ATR (0,13964286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,86257143 USDT aus 3 × ATR (0,01007143), Menge 252,19273202, Einsatz 232,77 USDT, geplantes Verlustrisiko 15,69 USDT, Einstiegsgebühr 0,23 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,86257143 USDT aus 3 × ATR (0,01007143), Menge 7,96146672, Einsatz 7,35 USDT, geplantes Verlustrisiko 0,50 USDT, Einstiegsgebühr 0,01 USDT.
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 05:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 14,05400000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 13,60657143 USDT aus 3 × ATR (0,14914286), Menge 33,76191680, Einsatz 474,49 USDT, geplantes Verlustrisiko 15,53 USDT, Einstiegsgebühr 0,21 USDT.
  - Ausstieg 16.12.2026 08:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,86050000 USDT, Gebühr 0,21 USDT, Ergebnis vor Gebühren -6,53 USDT, nach Gebühren -6,96 USDT.
- **BSV (Krypto, Hyperliquid), steigend · a/normal**
  - Einstieg 16.12.2026 05:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 14,05400000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 13,60657143 USDT aus 3 × ATR (0,14914286), Menge 24,65586686, Einsatz 346,51 USDT, geplantes Verlustrisiko 11,34 USDT, Einstiegsgebühr 0,16 USDT.
  - Ausstieg 16.12.2026 08:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,86050000 USDT, Gebühr 0,15 USDT, Ergebnis vor Gebühren -4,77 USDT, nach Gebühren -5,08 USDT.
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 14,05400000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 13,15914286 USDT aus 3 × ATR (0,14914286), Menge 54,66478723, Einsatz 768,26 USDT, geplantes Verlustrisiko 49,59 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 08:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 13,86050000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -10,58 USDT, nach Gebühren -11,26 USDT.
- **SYRUP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 07:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06330000, Hyperliquid-Kurs 0,06348400 USDT. Stop 0,05695714 USDT aus 3 × ATR (0,00105714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06430000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.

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
