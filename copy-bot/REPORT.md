# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 11:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’377,26 USDT wert (-6,23 %, Kursstand 16.12.2026 11:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’256,28 USDT | 2,56 % | 8,79 Pp. | 313 | 341,54 USDT | 1,10× |
| a | normal | 8’836,59 USDT | -11,63 % | -5,41 Pp. | 221 | 338,39 USDT | -3,03× |
| a | aggressiv | 8’538,34 USDT | -14,62 % | -8,39 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’827,91 USDT | -1,72 % | 4,51 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’735,96 USDT | -2,64 % | 3,59 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’470,50 USDT | -5,30 % | 0,93 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’952,08 USDT | -0,48 % | 9,32 Pp. | 378 | 280,20 USDT | 0,52× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’552,13 USDT | -4,48 % | 5,32 Pp. | 224 | 212,64 USDT | -1,84× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’324,97 USDT | -6,75 % | 3,05 Pp. | 119 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’117,98 USDT | 1,18 % | 10,98 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’253,82 USDT | 2,54 % | 12,34 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’654,40 USDT | 6,54 % | 16,34 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’371,96000000 USDT (16.12.2026 11:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73560000 USDT (16.12.2026 11:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54500000 USDT (16.12.2026 11:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231600 USDT (16.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04223000 USDT (16.12.2026 11:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12010000 USDT (16.12.2026 11:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09880000 USDT (16.12.2026 11:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01116000 USDT (16.12.2026 11:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,31800000 USDT (16.12.2026 11:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 86,01000000 USDT (16.12.2026 11:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 10:41 UTC, Stop 0,06885000 USDT, Menge 7’031,28357215. Letzter Kurs 0,06690000 USDT (16.12.2026 11:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 10:46 UTC, Stop 0,07227857 USDT, Menge 27,50831085. Letzter Kurs 0,06890000 USDT (16.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 262,34485766. Letzter Kurs 1,79800000 USDT (16.12.2026 11:16 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00100107 USDT, Menge 2’496,41327590. Letzter Kurs 0,00104500 USDT (16.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’371,96000000 USDT (16.12.2026 11:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73560000 USDT (16.12.2026 11:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54500000 USDT (16.12.2026 11:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231600 USDT (16.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04223000 USDT (16.12.2026 11:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12010000 USDT (16.12.2026 11:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09880000 USDT (16.12.2026 11:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01116000 USDT (16.12.2026 11:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,31800000 USDT (16.12.2026 11:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 86,01000000 USDT (16.12.2026 11:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 10:41 UTC, Stop 0,06885000 USDT, Menge 155,37518093. Letzter Kurs 0,06690000 USDT (16.12.2026 11:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 10:46 UTC, Stop 0,07227857 USDT, Menge 47,64837727. Letzter Kurs 0,06890000 USDT (16.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 194,36723783. Letzter Kurs 1,79800000 USDT (16.12.2026 11:16 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00100107 USDT, Menge 3’174,69334050. Letzter Kurs 0,00104500 USDT (16.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’371,96000000 USDT (16.12.2026 11:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73560000 USDT (16.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04223000 USDT (16.12.2026 11:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12010000 USDT (16.12.2026 11:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09880000 USDT (16.12.2026 11:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,31800000 USDT (16.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 43’786,06000000 USDT (16.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 43’786,06000000 USDT (16.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 43’786,06000000 USDT (16.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’371,96000000 USDT (16.12.2026 11:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73560000 USDT (16.12.2026 11:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09900000 USDT (16.12.2026 11:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54500000 USDT (16.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,18000000 USDT (16.12.2026 11:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231600 USDT (16.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04223000 USDT (16.12.2026 11:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12010000 USDT (16.12.2026 11:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09880000 USDT (16.12.2026 11:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01116000 USDT (16.12.2026 11:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,31800000 USDT (16.12.2026 11:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 86,01000000 USDT (16.12.2026 11:16 UTC).
- **USELESS (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:26 UTC, Stop 0,09189057 USDT, Menge 1’531,94754757. Letzter Kurs 0,08083600 USDT (16.12.2026 11:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:41 UTC, Stop 0,07080000 USDT, Menge 10’314,13472102. Letzter Kurs 0,06690000 USDT (16.12.2026 11:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:46 UTC, Stop 0,07525714 USDT, Menge 4’861,95671372. Letzter Kurs 0,06890000 USDT (16.12.2026 11:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 10:56 UTC, Stop 0,10750000 USDT, Menge 3’709,02137151. Letzter Kurs 0,09570000 USDT (16.12.2026 11:16 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:01 UTC, Stop 0,08842857 USDT, Menge 0,00000000. Letzter Kurs 0,09880000 USDT (16.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 392,29564538. Letzter Kurs 1,79800000 USDT (16.12.2026 11:16 UTC).
- **ETHFI (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 0,31865714 USDT, Menge 488,86386247. Letzter Kurs 0,35130000 USDT (16.12.2026 11:16 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00095714 USDT, Menge 302’597,08888567. Letzter Kurs 0,00104500 USDT (16.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’371,96000000 USDT (16.12.2026 11:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73560000 USDT (16.12.2026 11:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09900000 USDT (16.12.2026 11:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54500000 USDT (16.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,18000000 USDT (16.12.2026 11:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231600 USDT (16.12.2026 11:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04223000 USDT (16.12.2026 11:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12010000 USDT (16.12.2026 11:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09880000 USDT (16.12.2026 11:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01116000 USDT (16.12.2026 11:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,31800000 USDT (16.12.2026 11:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 86,01000000 USDT (16.12.2026 11:16 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 10:41 UTC, Stop 0,07080000 USDT, Menge 129,31050511. Letzter Kurs 0,06690000 USDT (16.12.2026 11:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 10:46 UTC, Stop 0,07525714 USDT, Menge 45,93990706. Letzter Kurs 0,06890000 USDT (16.12.2026 11:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 186,48629407. Letzter Kurs 1,79800000 USDT (16.12.2026 11:16 UTC).
- **GALA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 11:16 UTC, Stop 0,00095714 USDT, Menge 3’058,90305419. Letzter Kurs 0,00104500 USDT (16.12.2026 11:16 UTC).
- **INIT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:16 UTC, Stop 0,19243571 USDT, Menge 0,00000000. Letzter Kurs 0,15770000 USDT (16.12.2026 11:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’371,96000000 USDT (16.12.2026 11:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73560000 USDT (16.12.2026 11:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09900000 USDT (16.12.2026 11:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54500000 USDT (16.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 43’786,06000000 USDT (16.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,18000000 USDT (16.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 43’786,06000000 USDT (16.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,18000000 USDT (16.12.2026 11:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 43’786,06000000 USDT (16.12.2026 11:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,18000000 USDT (16.12.2026 11:16 UTC).

## Letzte 15 Trades

- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00186300, Hyperliquid-Kurs 0,00186200 USDT. Stop 0,00173186 USDT aus 3 × ATR (0,00002186), Menge 168’306,49924732, Einsatz 313,56 USDT, geplantes Verlustrisiko 22,68 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 16.12.2026 11:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00186600 USDT, Gebühr 0,31 USDT, Ergebnis vor Gebühren 0,50 USDT, nach Gebühren -0,12 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00100107 USDT aus 3 × ATR (0,00001464), Menge 2’496,41327590, Einsatz 2,61 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00100107 USDT aus 3 × ATR (0,00001464), Menge 3’174,69334050, Einsatz 3,32 USDT, geplantes Verlustrisiko 0,15 USDT, Einstiegsgebühr 0,00 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00095714 USDT aus 3 × ATR (0,00001464), Menge 302’597,08888567, Einsatz 316,21 USDT, geplantes Verlustrisiko 27,19 USDT, Einstiegsgebühr 0,32 USDT.
- **GALA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00104500, Hyperliquid-Kurs 0,00104500 USDT. Stop 0,00095714 USDT aus 3 × ATR (0,00001464), Menge 3’058,90305419, Einsatz 3,20 USDT, geplantes Verlustrisiko 0,27 USDT, Einstiegsgebühr 0,00 USDT.
- **INIT (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 11:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,15770000, Hyperliquid-Kurs 0,15763500 USDT. Stop 0,19243571 USDT aus 3 × ATR (0,00578929), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 10:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,91900000, Hyperliquid-Kurs 0,91670000 USDT. Stop 0,89071429 USDT aus 3 × ATR (0,00942857), Menge 520,01346947, Einsatz 477,89 USDT, geplantes Verlustrisiko 15,65 USDT, Einstiegsgebühr 0,48 USDT.
  - Ausstieg 16.12.2026 11:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,91400000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren -2,60 USDT, nach Gebühren -3,55 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 10:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,91900000, Hyperliquid-Kurs 0,91670000 USDT. Stop 0,89071429 USDT aus 3 × ATR (0,00942857), Menge 386,82930762, Einsatz 355,50 USDT, geplantes Verlustrisiko 11,64 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 16.12.2026 11:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,91400000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren -1,93 USDT, nach Gebühren -2,64 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 10:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,91900000, Hyperliquid-Kurs 0,91670000 USDT. Stop 0,86242857 USDT aus 3 × ATR (0,00942857), Menge 602,86184036, Einsatz 554,03 USDT, geplantes Verlustrisiko 35,18 USDT, Einstiegsgebühr 0,55 USDT.
  - Ausstieg 16.12.2026 11:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,91400000 USDT, Gebühr 0,55 USDT, Ergebnis vor Gebühren -3,01 USDT, nach Gebühren -4,12 USDT.
- **CRV (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 10:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12150000, Hyperliquid-Kurs 0,12123000 USDT. Stop 0,11121429 USDT aus 3 × ATR (0,00171429), Menge 2’727,57617017, Einsatz 331,40 USDT, geplantes Verlustrisiko 28,69 USDT, Einstiegsgebühr 0,33 USDT.
  - Ausstieg 16.12.2026 11:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12170000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 0,55 USDT, nach Gebühren -0,12 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 10:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,91900000, Hyperliquid-Kurs 0,91670000 USDT. Stop 0,86242857 USDT aus 3 × ATR (0,00942857), Menge 373,78131546, Einsatz 343,51 USDT, geplantes Verlustrisiko 21,81 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 16.12.2026 11:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,91400000 USDT, Gebühr 0,34 USDT, Ergebnis vor Gebühren -1,87 USDT, nach Gebühren -2,55 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,85950000 USDT aus 3 × ATR (0,02050000), Menge 262,34485766, Einsatz 471,70 USDT, geplantes Verlustrisiko 17,09 USDT, Einstiegsgebühr 0,47 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,85950000 USDT aus 3 × ATR (0,02050000), Menge 194,36723783, Einsatz 349,47 USDT, geplantes Verlustrisiko 12,66 USDT, Einstiegsgebühr 0,35 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,79800000, Hyperliquid-Kurs 1,79850000 USDT. Stop 1,92100000 USDT aus 3 × ATR (0,02050000), Menge 392,29564538, Einsatz 705,35 USDT, geplantes Verlustrisiko 49,71 USDT, Einstiegsgebühr 0,71 USDT.
- **ETHFI (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 11:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,35110000, Hyperliquid-Kurs 0,35118000 USDT. Stop 0,31865714 USDT aus 3 × ATR (0,00540714), Menge 488,86386247, Einsatz 171,64 USDT, geplantes Verlustrisiko 16,19 USDT, Einstiegsgebühr 0,17 USDT.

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
