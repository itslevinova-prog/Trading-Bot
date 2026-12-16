# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 11:26 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’428,77 USDT wert (-5,71 %, Kursstand 16.12.2026 11:26 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’233,55 USDT | 2,34 % | 8,05 Pp. | 314 | 341,54 USDT | 1,10× |
| a | normal | 8’816,35 USDT | -11,84 % | -6,12 Pp. | 222 | 338,39 USDT | -3,03× |
| a | aggressiv | 8’509,70 USDT | -14,90 % | -9,19 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’820,45 USDT | -1,80 % | 3,92 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’721,20 USDT | -2,79 % | 2,92 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’441,86 USDT | -5,58 % | 0,13 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’940,25 USDT | -0,60 % | 8,71 Pp. | 380 | 280,88 USDT | 0,53× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’526,16 USDT | -4,74 % | 4,57 Pp. | 225 | 212,64 USDT | -1,84× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’289,28 USDT | -7,11 % | 2,20 Pp. | 119 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’112,16 USDT | 1,12 % | 10,43 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’242,12 USDT | 2,42 % | 11,73 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’632,12 USDT | 6,32 % | 15,63 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’377,38000000 USDT (16.12.2026 11:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73840000 USDT (16.12.2026 11:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54600000 USDT (16.12.2026 11:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231800 USDT (16.12.2026 11:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04221000 USDT (16.12.2026 11:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12050000 USDT (16.12.2026 11:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09890000 USDT (16.12.2026 11:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01115000 USDT (16.12.2026 11:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,31750000 USDT (16.12.2026 11:26 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 86,34000000 USDT (16.12.2026 11:26 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 10:41 UTC, Stop 0,06885000 USDT, Menge 7’031,28357215. Letzter Kurs 0,06690000 USDT (16.12.2026 11:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 262,34485766. Letzter Kurs 1,79900000 USDT (16.12.2026 11:26 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00100107 USDT, Menge 2’496,41327590. Letzter Kurs 0,00104400 USDT (16.12.2026 11:26 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00193057 USDT, Menge 275,85381429. Letzter Kurs 0,00186500 USDT (16.12.2026 11:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’377,38000000 USDT (16.12.2026 11:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73840000 USDT (16.12.2026 11:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54600000 USDT (16.12.2026 11:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231800 USDT (16.12.2026 11:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04221000 USDT (16.12.2026 11:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12050000 USDT (16.12.2026 11:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09890000 USDT (16.12.2026 11:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01115000 USDT (16.12.2026 11:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,31750000 USDT (16.12.2026 11:26 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 86,34000000 USDT (16.12.2026 11:26 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 10:41 UTC, Stop 0,06885000 USDT, Menge 155,37518093. Letzter Kurs 0,06690000 USDT (16.12.2026 11:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 194,36723783. Letzter Kurs 1,79900000 USDT (16.12.2026 11:26 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00100107 USDT, Menge 3’174,69334050. Letzter Kurs 0,00104400 USDT (16.12.2026 11:26 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00193057 USDT, Menge 1’767,63411134. Letzter Kurs 0,00186500 USDT (16.12.2026 11:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’377,38000000 USDT (16.12.2026 11:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73840000 USDT (16.12.2026 11:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04221000 USDT (16.12.2026 11:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12050000 USDT (16.12.2026 11:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09890000 USDT (16.12.2026 11:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,31750000 USDT (16.12.2026 11:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’026,56000000 USDT (16.12.2026 11:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’026,56000000 USDT (16.12.2026 11:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’026,56000000 USDT (16.12.2026 11:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’377,38000000 USDT (16.12.2026 11:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73840000 USDT (16.12.2026 11:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09960000 USDT (16.12.2026 11:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54600000 USDT (16.12.2026 11:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,39000000 USDT (16.12.2026 11:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231800 USDT (16.12.2026 11:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04221000 USDT (16.12.2026 11:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12050000 USDT (16.12.2026 11:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09890000 USDT (16.12.2026 11:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01115000 USDT (16.12.2026 11:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,31750000 USDT (16.12.2026 11:26 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 86,34000000 USDT (16.12.2026 11:26 UTC).
- **USELESS (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:26 UTC, Stop 0,09189057 USDT, Menge 1’531,94754757. Letzter Kurs 0,08081600 USDT (16.12.2026 11:26 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:41 UTC, Stop 0,07080000 USDT, Menge 10’314,13472102. Letzter Kurs 0,06690000 USDT (16.12.2026 11:26 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:56 UTC, Stop 0,10750000 USDT, Menge 3’709,02137151. Letzter Kurs 0,09490000 USDT (16.12.2026 11:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 392,29564538. Letzter Kurs 1,79900000 USDT (16.12.2026 11:26 UTC).
- **ETHFI (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 0,31865714 USDT, Menge 488,86386247. Letzter Kurs 0,35140000 USDT (16.12.2026 11:26 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00095714 USDT, Menge 302’597,08888567. Letzter Kurs 0,00104400 USDT (16.12.2026 11:26 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00199614 USDT, Menge 180’339,65870170. Letzter Kurs 0,00186500 USDT (16.12.2026 11:26 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:26 UTC, Stop 0,06292857 USDT, Menge 1,24798304. Letzter Kurs 0,06880000 USDT (16.12.2026 11:26 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:26 UTC, Stop 0,04191429 USDT, Menge 0,00000000. Letzter Kurs 0,04830000 USDT (16.12.2026 11:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’377,38000000 USDT (16.12.2026 11:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73840000 USDT (16.12.2026 11:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09960000 USDT (16.12.2026 11:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54600000 USDT (16.12.2026 11:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,39000000 USDT (16.12.2026 11:26 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231800 USDT (16.12.2026 11:26 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04221000 USDT (16.12.2026 11:26 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12050000 USDT (16.12.2026 11:26 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09890000 USDT (16.12.2026 11:26 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01115000 USDT (16.12.2026 11:26 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,31750000 USDT (16.12.2026 11:26 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 86,34000000 USDT (16.12.2026 11:26 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 10:41 UTC, Stop 0,07080000 USDT, Menge 129,31050511. Letzter Kurs 0,06690000 USDT (16.12.2026 11:26 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 186,48629407. Letzter Kurs 1,79900000 USDT (16.12.2026 11:26 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00095714 USDT, Menge 3’058,90305419. Letzter Kurs 0,00104400 USDT (16.12.2026 11:26 UTC).
- **INIT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:16 UTC, Stop 0,19243571 USDT, Menge 0,00000000. Letzter Kurs 0,15975000 USDT (16.12.2026 11:26 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00199614 USDT, Menge 503,95910123. Letzter Kurs 0,00186500 USDT (16.12.2026 11:26 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’377,38000000 USDT (16.12.2026 11:26 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73840000 USDT (16.12.2026 11:26 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09960000 USDT (16.12.2026 11:26 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54600000 USDT (16.12.2026 11:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’026,56000000 USDT (16.12.2026 11:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,39000000 USDT (16.12.2026 11:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’026,56000000 USDT (16.12.2026 11:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,39000000 USDT (16.12.2026 11:26 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’026,56000000 USDT (16.12.2026 11:26 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,39000000 USDT (16.12.2026 11:26 UTC).

## Letzte 15 Trades

- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06880000, Hyperliquid-Kurs 0,06874800 USDT. Stop 0,06292857 USDT aus 3 × ATR (0,00097857), Menge 1,24798304, Einsatz 0,09 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04830000, Hyperliquid-Kurs 0,04816000 USDT. Stop 0,04191429 USDT aus 3 × ATR (0,00106429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 10:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06930000, Hyperliquid-Kurs 0,06923900 USDT. Stop 0,07227857 USDT aus 3 × ATR (0,00099286), Menge 27,50831085, Einsatz 1,91 USDT, geplantes Verlustrisiko 0,09 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06870000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,02 USDT, nach Gebühren 0,01 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 10:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06930000, Hyperliquid-Kurs 0,06923900 USDT. Stop 0,07227857 USDT aus 3 × ATR (0,00099286), Menge 47,64837727, Einsatz 3,30 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06870000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 10:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06930000, Hyperliquid-Kurs 0,06923900 USDT. Stop 0,07525714 USDT aus 3 × ATR (0,00099286), Menge 4’861,95671372, Einsatz 336,93 USDT, geplantes Verlustrisiko 29,67 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 11:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06870000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 2,92 USDT, nach Gebühren 2,25 USDT.
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09880000, Hyperliquid-Kurs 0,09876000 USDT. Stop 0,08842857 USDT aus 3 × ATR (0,00172857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09870000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 10:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06930000, Hyperliquid-Kurs 0,06923900 USDT. Stop 0,07525714 USDT aus 3 × ATR (0,00099286), Menge 45,93990706, Einsatz 3,18 USDT, geplantes Verlustrisiko 0,28 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 11:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06870000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,02 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00193057 USDT aus 3 × ATR (0,00002186), Menge 275,85381429, Einsatz 0,51 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00193057 USDT aus 3 × ATR (0,00002186), Menge 1’767,63411134, Einsatz 3,30 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00199614 USDT aus 3 × ATR (0,00002186), Menge 180’339,65870170, Einsatz 336,33 USDT, geplantes Verlustrisiko 24,35 USDT, Einstiegsgebühr 0,34 USDT.
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186500, Hyperliquid-Kurs 0,00186100 USDT. Stop 0,00199614 USDT aus 3 × ATR (0,00002186), Menge 503,95910123, Einsatz 0,94 USDT, geplantes Verlustrisiko 0,07 USDT, Einstiegsgebühr 0,00 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186300, Hyperliquid-Kurs 0,00186200 USDT. Stop 0,00173186 USDT aus 3 × ATR (0,00002186), Menge 168’306,49924732, Einsatz 313,56 USDT, geplantes Verlustrisiko 22,68 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 16.12.2026 11:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186600 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren 0,50 USDT, nach Gebühren -0,12 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00100107 USDT aus 3 × ATR (0,00001464), Menge 2’496,41327590, Einsatz 2,61 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00100107 USDT aus 3 × ATR (0,00001464), Menge 3’174,69334050, Einsatz 3,32 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00095714 USDT aus 3 × ATR (0,00001464), Menge 302’597,08888567, Einsatz 316,21 USDT, geplantes Verlustrisiko 27,19 USDT, Einstiegsgebühr 0,32 USDT.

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
