# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 08:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’527,70 USDT wert (-4,72 %, Kursstand 16.12.2026 08:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’208,86 USDT | 2,09 % | 6,81 Pp. | 283 | 328,37 USDT | 1,15× |
| a | normal | 8’806,82 USDT | -11,93 % | -7,21 Pp. | 194 | 331,92 USDT | -3,09× |
| a | aggressiv | 8’449,33 USDT | -15,51 % | -10,78 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’806,13 USDT | -1,94 % | 2,78 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’692,86 USDT | -3,07 % | 1,65 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’386,85 USDT | -6,13 % | -1,41 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’943,60 USDT | -0,56 % | 7,79 Pp. | 318 | 245,95 USDT | 0,60× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’530,71 USDT | -4,69 % | 3,66 Pp. | 197 | 206,39 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’271,79 USDT | -7,28 % | 1,07 Pp. | 115 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’106,50 USDT | 1,06 % | 9,42 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’230,88 USDT | 2,31 % | 10,66 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’612,05 USDT | 6,12 % | 14,47 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’390,30000000 USDT (16.12.2026 08:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74540000 USDT (16.12.2026 08:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,55000000 USDT (16.12.2026 08:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00234400 USDT (16.12.2026 08:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04107000 USDT (16.12.2026 08:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12120000 USDT (16.12.2026 08:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09890000 USDT (16.12.2026 08:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 33,76191680. Letzter Kurs 13,88950000 USDT (16.12.2026 08:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04370314 USDT, Menge 0,00000000. Letzter Kurs 0,04606000 USDT (16.12.2026 08:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01119000 USDT (16.12.2026 08:16 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 120,35418866. Letzter Kurs 0,04860000 USDT (16.12.2026 08:16 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,68014286 USDT, Menge 662,20951611. Letzter Kurs 0,71100000 USDT (16.12.2026 08:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,32180000 USDT (16.12.2026 08:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:11 UTC, Stop 0,01198214 USDT, Menge 221,42586662. Letzter Kurs 0,01250000 USDT (16.12.2026 08:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06572857 USDT, Menge 0,00000000. Letzter Kurs 0,06750000 USDT (16.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’390,30000000 USDT (16.12.2026 08:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74540000 USDT (16.12.2026 08:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,55000000 USDT (16.12.2026 08:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00234400 USDT (16.12.2026 08:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04107000 USDT (16.12.2026 08:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12120000 USDT (16.12.2026 08:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09890000 USDT (16.12.2026 08:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 24,65586686. Letzter Kurs 13,88950000 USDT (16.12.2026 08:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01119000 USDT (16.12.2026 08:16 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 205,11078040. Letzter Kurs 0,04860000 USDT (16.12.2026 08:16 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 07:26 UTC, Stop 0,68014286 USDT, Menge 5,45214335. Letzter Kurs 0,71100000 USDT (16.12.2026 08:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,32180000 USDT (16.12.2026 08:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:11 UTC, Stop 0,01198214 USDT, Menge 520,30686774. Letzter Kurs 0,01250000 USDT (16.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’390,30000000 USDT (16.12.2026 08:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74540000 USDT (16.12.2026 08:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04107000 USDT (16.12.2026 08:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12120000 USDT (16.12.2026 08:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09890000 USDT (16.12.2026 08:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,32180000 USDT (16.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’488,50000000 USDT (16.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’488,50000000 USDT (16.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’488,50000000 USDT (16.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’390,30000000 USDT (16.12.2026 08:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74540000 USDT (16.12.2026 08:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09690000 USDT (16.12.2026 08:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,55000000 USDT (16.12.2026 08:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,19000000 USDT (16.12.2026 08:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00234400 USDT (16.12.2026 08:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04107000 USDT (16.12.2026 08:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12120000 USDT (16.12.2026 08:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09890000 USDT (16.12.2026 08:16 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01651000 USDT (16.12.2026 08:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 54,66478723. Letzter Kurs 13,88950000 USDT (16.12.2026 08:16 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04089729 USDT, Menge 2’495,70256682. Letzter Kurs 0,04606000 USDT (16.12.2026 08:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 119,51266806. Letzter Kurs 0,00188900 USDT (16.12.2026 08:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01119000 USDT (16.12.2026 08:16 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 3’275,22062527. Letzter Kurs 0,04860000 USDT (16.12.2026 08:16 UTC).
- **GRAM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,65228571 USDT, Menge 874,21788430. Letzter Kurs 0,71100000 USDT (16.12.2026 08:16 UTC).
- **SYRUP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:26 UTC, Stop 0,05695714 USDT, Menge 0,00000000. Letzter Kurs 0,06420000 USDT (16.12.2026 08:16 UTC).
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:51 UTC, Stop 24,99857143 USDT, Menge 9,93593633. Letzter Kurs 26,99000000 USDT (16.12.2026 08:16 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:56 UTC, Stop 0,11311429 USDT, Menge 33,60082840. Letzter Kurs 0,12120000 USDT (16.12.2026 08:16 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:01 UTC, Stop 0,05735714 USDT, Menge 9’452,21639650. Letzter Kurs 0,06250000 USDT (16.12.2026 08:16 UTC).
- **ENS (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:01 UTC, Stop 3,08714286 USDT, Menge 9,45500685. Letzter Kurs 2,81000000 USDT (16.12.2026 08:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,32180000 USDT (16.12.2026 08:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:11 UTC, Stop 0,01147429 USDT, Menge 411,14761275. Letzter Kurs 0,01250000 USDT (16.12.2026 08:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:16 UTC, Stop 1,94728571 USDT, Menge 280,86534664. Letzter Kurs 1,81700000 USDT (16.12.2026 08:16 UTC).
- **CAKE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:16 UTC, Stop 1,44857143 USDT, Menge 0,00000000. Letzter Kurs 1,36200000 USDT (16.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’390,30000000 USDT (16.12.2026 08:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74540000 USDT (16.12.2026 08:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09690000 USDT (16.12.2026 08:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,55000000 USDT (16.12.2026 08:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,19000000 USDT (16.12.2026 08:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00234400 USDT (16.12.2026 08:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04107000 USDT (16.12.2026 08:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12120000 USDT (16.12.2026 08:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09890000 USDT (16.12.2026 08:16 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 23,74747730. Letzter Kurs 13,88950000 USDT (16.12.2026 08:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 236,84547978. Letzter Kurs 0,00188900 USDT (16.12.2026 08:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01119000 USDT (16.12.2026 08:16 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 325,31371279. Letzter Kurs 0,04860000 USDT (16.12.2026 08:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,32180000 USDT (16.12.2026 08:16 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:11 UTC, Stop 0,01147429 USDT, Menge 634,87307272. Letzter Kurs 0,01250000 USDT (16.12.2026 08:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06375714 USDT, Menge 0,00000000. Letzter Kurs 0,06750000 USDT (16.12.2026 08:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’390,30000000 USDT (16.12.2026 08:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74540000 USDT (16.12.2026 08:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09690000 USDT (16.12.2026 08:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,55000000 USDT (16.12.2026 08:16 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 30,13538223. Letzter Kurs 0,04860000 USDT (16.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’488,50000000 USDT (16.12.2026 08:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,19000000 USDT (16.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’488,50000000 USDT (16.12.2026 08:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,19000000 USDT (16.12.2026 08:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’488,50000000 USDT (16.12.2026 08:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,19000000 USDT (16.12.2026 08:16 UTC).

## Letzte 15 Trades

- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12250000, Hyperliquid-Kurs 0,12241000 USDT. Stop 0,13411429 USDT aus 3 × ATR (0,00193571), Menge 4’190,19286186, Einsatz 513,30 USDT, geplantes Verlustrisiko 49,74 USDT, Einstiegsgebühr 0,51 USDT.
  - Ausstieg 16.12.2026 08:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12220000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 1,26 USDT, nach Gebühren 0,23 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09787900 USDT. Stop 0,08654286 USDT aus 3 × ATR (0,00189286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09740000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,81700000, Hyperliquid-Kurs 1,81650000 USDT. Stop 1,94728571 USDT aus 3 × ATR (0,02171429), Menge 280,86534664, Einsatz 510,33 USDT, geplantes Verlustrisiko 37,65 USDT, Einstiegsgebühr 0,51 USDT.
- **CAKE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,36200000, Hyperliquid-Kurs 1,36105000 USDT. Stop 1,44857143 USDT aus 3 × ATR (0,01442857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 07:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03126000, Hyperliquid-Kurs 0,03108200 USDT. Stop 0,03620571 USDT aus 3 × ATR (0,00082429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 08:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03132000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01198214 USDT aus 3 × ATR (0,00016929), Menge 221,42586662, Einsatz 2,77 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06750000 USDT. Stop 0,06572857 USDT aus 3 × ATR (0,00065714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01198214 USDT aus 3 × ATR (0,00016929), Menge 520,30686774, Einsatz 6,50 USDT, geplantes Verlustrisiko 0,28 USDT, Einstiegsgebühr 0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01147429 USDT aus 3 × ATR (0,00016929), Menge 411,14761275, Einsatz 5,14 USDT, geplantes Verlustrisiko 0,43 USDT, Einstiegsgebühr 0,01 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01249000, Hyperliquid-Kurs 0,01251400 USDT. Stop 0,01147429 USDT aus 3 × ATR (0,00016929), Menge 634,87307272, Einsatz 7,93 USDT, geplantes Verlustrisiko 0,66 USDT, Einstiegsgebühr 0,01 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06770000, Hyperliquid-Kurs 0,06750000 USDT. Stop 0,06375714 USDT aus 3 × ATR (0,00065714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 05:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32530000, Hyperliquid-Kurs 0,32510000 USDT. Stop 0,33815714 USDT aus 3 × ATR (0,00428571), Menge 2’783,18725745, Einsatz 905,37 USDT, geplantes Verlustrisiko 37,63 USDT, Einstiegsgebühr 0,91 USDT.
  - Ausstieg 16.12.2026 08:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31960000 USDT, Gebühr 0,89 USDT, Ergebnis vor Gebühren 15,86 USDT, nach Gebühren 14,07 USDT.
- **APT (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 05:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32530000, Hyperliquid-Kurs 0,32510000 USDT. Stop 0,33815714 USDT aus 3 × ATR (0,00428571), Menge 4’888,70838938, Einsatz 1’590,30 USDT, geplantes Verlustrisiko 66,10 USDT, Einstiegsgebühr 1,59 USDT.
  - Ausstieg 16.12.2026 08:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31960000 USDT, Gebühr 1,56 USDT, Ergebnis vor Gebühren 27,87 USDT, nach Gebühren 24,71 USDT.
- **APT (Krypto, Binance-Kurs), fallend · a/aggressiv**
  - Einstieg 16.12.2026 05:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32530000, Hyperliquid-Kurs 0,32510000 USDT. Stop 0,33815714 USDT aus 3 × ATR (0,00428571), Menge 162,32825576, Einsatz 52,81 USDT, geplantes Verlustrisiko 2,19 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 08:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31960000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,93 USDT, nach Gebühren 0,82 USDT.
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 05:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32530000, Hyperliquid-Kurs 0,32510000 USDT. Stop 0,35101429 USDT aus 3 × ATR (0,00428571), Menge 1’881,15920674, Einsatz 611,94 USDT, geplantes Verlustrisiko 49,64 USDT, Einstiegsgebühr 0,61 USDT.
  - Ausstieg 16.12.2026 08:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,31960000 USDT, Gebühr 0,60 USDT, Ergebnis vor Gebühren 10,72 USDT, nach Gebühren 9,51 USDT.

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
