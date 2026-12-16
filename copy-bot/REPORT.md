# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 08:31 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’531,26 USDT wert (-4,69 %, Kursstand 16.12.2026 08:31 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’215,75 USDT | 2,16 % | 6,84 Pp. | 287 | 329,07 USDT | 1,13× |
| a | normal | 8’814,79 USDT | -11,85 % | -7,16 Pp. | 197 | 332,44 USDT | -3,10× |
| a | aggressiv | 8’462,49 USDT | -15,38 % | -10,69 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’805,62 USDT | -1,94 % | 2,74 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’691,84 USDT | -3,08 % | 1,61 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’384,87 USDT | -6,15 % | -1,46 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’935,02 USDT | -0,65 % | 7,67 Pp. | 325 | 250,18 USDT | 0,55× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’535,79 USDT | -4,64 % | 3,68 Pp. | 200 | 206,90 USDT | -1,90× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’286,75 USDT | -7,13 % | 1,19 Pp. | 115 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’104,67 USDT | 1,05 % | 9,37 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’227,17 USDT | 2,27 % | 10,59 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’604,65 USDT | 6,05 % | 14,37 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’385,34000000 USDT (16.12.2026 08:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74450000 USDT (16.12.2026 08:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54800000 USDT (16.12.2026 08:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233400 USDT (16.12.2026 08:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04128000 USDT (16.12.2026 08:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12120000 USDT (16.12.2026 08:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09910000 USDT (16.12.2026 08:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04370314 USDT, Menge 0,00000000. Letzter Kurs 0,04596600 USDT (16.12.2026 08:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01120000 USDT (16.12.2026 08:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 120,35418866. Letzter Kurs 0,04820000 USDT (16.12.2026 08:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,68014286 USDT, Menge 662,20951611. Letzter Kurs 0,70800000 USDT (16.12.2026 08:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,32140000 USDT (16.12.2026 08:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06572857 USDT, Menge 0,00000000. Letzter Kurs 0,06690000 USDT (16.12.2026 08:31 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07192857 USDT, Menge 6’846,53628726. Letzter Kurs 0,06890000 USDT (16.12.2026 08:31 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 86,52000000 USDT (16.12.2026 08:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’385,34000000 USDT (16.12.2026 08:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74450000 USDT (16.12.2026 08:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54800000 USDT (16.12.2026 08:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233400 USDT (16.12.2026 08:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04128000 USDT (16.12.2026 08:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12120000 USDT (16.12.2026 08:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09910000 USDT (16.12.2026 08:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01120000 USDT (16.12.2026 08:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 205,11078040. Letzter Kurs 0,04820000 USDT (16.12.2026 08:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 07:26 UTC, Stop 0,68014286 USDT, Menge 5,45214335. Letzter Kurs 0,70800000 USDT (16.12.2026 08:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,32140000 USDT (16.12.2026 08:31 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07192857 USDT, Menge 5’013,69362175. Letzter Kurs 0,06890000 USDT (16.12.2026 08:31 UTC).
- **BSV (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 16.12.2026 08:26 UTC, Stop 14,26642857 USDT, Menge 0,00000000. Letzter Kurs 13,88000000 USDT (16.12.2026 08:31 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 86,52000000 USDT (16.12.2026 08:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’385,34000000 USDT (16.12.2026 08:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74450000 USDT (16.12.2026 08:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04128000 USDT (16.12.2026 08:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12120000 USDT (16.12.2026 08:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09910000 USDT (16.12.2026 08:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,32140000 USDT (16.12.2026 08:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’505,14000000 USDT (16.12.2026 08:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’505,14000000 USDT (16.12.2026 08:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’505,14000000 USDT (16.12.2026 08:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’385,34000000 USDT (16.12.2026 08:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74450000 USDT (16.12.2026 08:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09710000 USDT (16.12.2026 08:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54800000 USDT (16.12.2026 08:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,36000000 USDT (16.12.2026 08:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233400 USDT (16.12.2026 08:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04128000 USDT (16.12.2026 08:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12120000 USDT (16.12.2026 08:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09910000 USDT (16.12.2026 08:31 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01642000 USDT (16.12.2026 08:31 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04089729 USDT, Menge 2’495,70256682. Letzter Kurs 0,04596600 USDT (16.12.2026 08:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 119,51266806. Letzter Kurs 0,00188900 USDT (16.12.2026 08:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01120000 USDT (16.12.2026 08:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 3’275,22062527. Letzter Kurs 0,04820000 USDT (16.12.2026 08:31 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,65228571 USDT, Menge 874,21788430. Letzter Kurs 0,70800000 USDT (16.12.2026 08:31 UTC).
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:51 UTC, Stop 24,99857143 USDT, Menge 9,93593633. Letzter Kurs 26,98000000 USDT (16.12.2026 08:31 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:56 UTC, Stop 0,11311429 USDT, Menge 33,60082840. Letzter Kurs 0,12120000 USDT (16.12.2026 08:31 UTC).
- **ENS (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:01 UTC, Stop 3,08714286 USDT, Menge 9,45500685. Letzter Kurs 2,80000000 USDT (16.12.2026 08:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,32140000 USDT (16.12.2026 08:31 UTC).
- **CAKE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:16 UTC, Stop 1,44857143 USDT, Menge 0,00000000. Letzter Kurs 1,36200000 USDT (16.12.2026 08:31 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07505714 USDT, Menge 7’768,25523761. Letzter Kurs 0,06890000 USDT (16.12.2026 08:31 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 86,52000000 USDT (16.12.2026 08:31 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 0,34532857 USDT, Menge 1’868,07470615. Letzter Kurs 0,31940000 USDT (16.12.2026 08:31 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 5,25928571 USDT, Menge 6,97785302. Letzter Kurs 5,63600000 USDT (16.12.2026 08:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’385,34000000 USDT (16.12.2026 08:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74450000 USDT (16.12.2026 08:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09710000 USDT (16.12.2026 08:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54800000 USDT (16.12.2026 08:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,36000000 USDT (16.12.2026 08:31 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233400 USDT (16.12.2026 08:31 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04128000 USDT (16.12.2026 08:31 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12120000 USDT (16.12.2026 08:31 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09910000 USDT (16.12.2026 08:31 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 236,84547978. Letzter Kurs 0,00188900 USDT (16.12.2026 08:31 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01120000 USDT (16.12.2026 08:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 325,31371279. Letzter Kurs 0,04820000 USDT (16.12.2026 08:31 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,32140000 USDT (16.12.2026 08:31 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06375714 USDT, Menge 0,00000000. Letzter Kurs 0,06690000 USDT (16.12.2026 08:31 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 08:21 UTC, Stop 0,07505714 USDT, Menge 4’744,69575023. Letzter Kurs 0,06890000 USDT (16.12.2026 08:31 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 86,52000000 USDT (16.12.2026 08:31 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’385,34000000 USDT (16.12.2026 08:31 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74450000 USDT (16.12.2026 08:31 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09710000 USDT (16.12.2026 08:31 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54800000 USDT (16.12.2026 08:31 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 30,13538223. Letzter Kurs 0,04820000 USDT (16.12.2026 08:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’505,14000000 USDT (16.12.2026 08:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,36000000 USDT (16.12.2026 08:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’505,14000000 USDT (16.12.2026 08:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,36000000 USDT (16.12.2026 08:31 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’505,14000000 USDT (16.12.2026 08:31 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,36000000 USDT (16.12.2026 08:31 UTC).

## Letzte 15 Trades

- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,89278571 USDT aus 3 × ATR (0,01007143), Menge 5,37118720, Einsatz 4,96 USDT, geplantes Verlustrisiko 0,17 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,01 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,89278571 USDT aus 3 × ATR (0,01007143), Menge 4,42121868, Einsatz 4,08 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,01 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06250000, Hyperliquid-Kurs 0,06241000 USDT. Stop 0,05735714 USDT aus 3 × ATR (0,00085714), Menge 9’452,21639650, Einsatz 590,76 USDT, geplantes Verlustrisiko 49,74 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 16.12.2026 08:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06250000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -1,18 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,81700000, Hyperliquid-Kurs 1,81650000 USDT. Stop 1,94728571 USDT aus 3 × ATR (0,02171429), Menge 280,86534664, Einsatz 510,33 USDT, geplantes Verlustrisiko 37,65 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 08:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,81600000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 0,28 USDT, nach Gebühren -0,74 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,86257143 USDT aus 3 × ATR (0,01007143), Menge 252,19273202, Einsatz 232,77 USDT, geplantes Verlustrisiko 15,69 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 16.12.2026 08:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92300000 USDT, Gebühr 0,23 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,47 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,92300000, Hyperliquid-Kurs 0,92120000 USDT. Stop 0,86257143 USDT aus 3 × ATR (0,01007143), Menge 7,96146672, Einsatz 7,35 USDT, geplantes Verlustrisiko 0,50 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 08:31 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92300000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,01 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 83,50285714 USDT aus 3 × ATR (1,00571429), Menge 0,05749917, Einsatz 4,97 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,00 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 83,50285714 USDT aus 3 × ATR (1,00571429), Menge 0,07488961, Einsatz 6,48 USDT, geplantes Verlustrisiko 0,24 USDT, Einstiegsgebühr 0,01 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 80,48571429 USDT aus 3 × ATR (1,00571429), Menge 8,01151461, Einsatz 693,16 USDT, geplantes Verlustrisiko 49,68 USDT, Einstiegsgebühr 0,69 USDT.
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,31940000, Hyperliquid-Kurs 0,31910000 USDT. Stop 0,34532857 USDT aus 3 × ATR (0,00432143), Menge 1’868,07470615, Einsatz 596,66 USDT, geplantes Verlustrisiko 49,68 USDT, Einstiegsgebühr 0,60 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,63600000, Hyperliquid-Kurs 5,63280000 USDT. Stop 5,25928571 USDT aus 3 × ATR (0,06278571), Menge 6,97785302, Einsatz 39,33 USDT, geplantes Verlustrisiko 2,70 USDT, Einstiegsgebühr 0,04 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 80,48571429 USDT aus 3 × ATR (1,00571429), Menge 0,08099819, Einsatz 7,01 USDT, geplantes Verlustrisiko 0,50 USDT, Einstiegsgebühr 0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01198214 USDT aus 3 × ATR (0,00016929), Menge 221,42586662, Einsatz 2,77 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01246000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 08:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09760000, Hyperliquid-Kurs 0,09746300 USDT. Stop 0,10327857 USDT aus 3 × ATR (0,00189286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09760000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01198214 USDT aus 3 × ATR (0,00016929), Menge 520,30686774, Einsatz 6,50 USDT, geplantes Verlustrisiko 0,28 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 08:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01246000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,03 USDT.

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
