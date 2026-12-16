# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 09:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’447,48 USDT wert (-5,53 %, Kursstand 16.12.2026 09:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’247,55 USDT | 2,48 % | 8,00 Pp. | 295 | 332,86 USDT | 1,12× |
| a | normal | 8’837,46 USDT | -11,63 % | -6,10 Pp. | 205 | 333,90 USDT | -3,08× |
| a | aggressiv | 8’495,21 USDT | -15,05 % | -9,52 Pp. | 103 | 335,51 USDT | -4,47× |
| b | vorsichtig | 9’817,74 USDT | -1,82 % | 3,70 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’715,84 USDT | -2,84 % | 2,68 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’431,45 USDT | -5,69 % | -0,16 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’932,05 USDT | -0,68 % | 8,44 Pp. | 342 | 259,28 USDT | 0,52× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’562,42 USDT | -4,38 % | 4,75 Pp. | 208 | 208,28 USDT | -1,88× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’316,92 USDT | -6,83 % | 2,29 Pp. | 116 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’113,49 USDT | 1,13 % | 10,26 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’244,88 USDT | 2,45 % | 11,57 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’638,20 USDT | 6,38 % | 15,51 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’377,52000000 USDT (16.12.2026 09:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74170000 USDT (16.12.2026 09:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54300000 USDT (16.12.2026 09:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00232300 USDT (16.12.2026 09:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04126000 USDT (16.12.2026 09:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12070000 USDT (16.12.2026 09:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09880000 USDT (16.12.2026 09:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01110000 USDT (16.12.2026 09:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 2’815,72553970. Letzter Kurs 0,31850000 USDT (16.12.2026 09:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06572857 USDT, Menge 0,00000000. Letzter Kurs 0,06680000 USDT (16.12.2026 09:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,05749917. Letzter Kurs 85,76000000 USDT (16.12.2026 09:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 08:36 UTC, Stop 0,10317857 USDT, Menge 27,43414763. Letzter Kurs 0,09720000 USDT (16.12.2026 09:16 UTC).
- **CFX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 09:01 UTC, Stop 0,02893643 USDT, Menge 15’005,40930587. Letzter Kurs 0,03136000 USDT (16.12.2026 09:16 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 09:06 UTC, Stop 0,00181014 USDT, Menge 0,00000000. Letzter Kurs 0,00187100 USDT (16.12.2026 09:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 09:11 UTC, Stop 0,01285000 USDT, Menge 39’118,45798747. Letzter Kurs 0,01227000 USDT (16.12.2026 09:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’377,52000000 USDT (16.12.2026 09:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74170000 USDT (16.12.2026 09:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54300000 USDT (16.12.2026 09:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00232300 USDT (16.12.2026 09:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04126000 USDT (16.12.2026 09:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12070000 USDT (16.12.2026 09:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09880000 USDT (16.12.2026 09:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01110000 USDT (16.12.2026 09:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 4’956,24205195. Letzter Kurs 0,31850000 USDT (16.12.2026 09:16 UTC).
- **BSV (Krypto, Hyperliquid), fallend · a/normal**. Einstieg 16.12.2026 08:26 UTC, Stop 14,26642857 USDT, Menge 0,00000000. Letzter Kurs 13,84050000 USDT (16.12.2026 09:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 83,50285714 USDT, Menge 0,07488961. Letzter Kurs 85,76000000 USDT (16.12.2026 09:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 08:36 UTC, Stop 0,10317857 USDT, Menge 11,72802128. Letzter Kurs 0,09720000 USDT (16.12.2026 09:16 UTC).
- **CFX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 09:01 UTC, Stop 0,02893643 USDT, Menge 333,18506000. Letzter Kurs 0,03136000 USDT (16.12.2026 09:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 09:11 UTC, Stop 0,01285000 USDT, Menge 29’564,98371242. Letzter Kurs 0,01227000 USDT (16.12.2026 09:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 09:11 UTC, Stop 0,32987857 USDT, Menge 0,00000000. Letzter Kurs 0,31770000 USDT (16.12.2026 09:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’377,52000000 USDT (16.12.2026 09:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74170000 USDT (16.12.2026 09:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04126000 USDT (16.12.2026 09:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12070000 USDT (16.12.2026 09:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09880000 USDT (16.12.2026 09:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 08:06 UTC, Stop 0,31102143 USDT, Menge 166,02212817. Letzter Kurs 0,31850000 USDT (16.12.2026 09:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’113,94000000 USDT (16.12.2026 09:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’113,94000000 USDT (16.12.2026 09:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’113,94000000 USDT (16.12.2026 09:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’377,52000000 USDT (16.12.2026 09:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74170000 USDT (16.12.2026 09:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09750000 USDT (16.12.2026 09:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54300000 USDT (16.12.2026 09:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 64,09000000 USDT (16.12.2026 09:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00232300 USDT (16.12.2026 09:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04126000 USDT (16.12.2026 09:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12070000 USDT (16.12.2026 09:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09880000 USDT (16.12.2026 09:16 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01623000 USDT (16.12.2026 09:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01110000 USDT (16.12.2026 09:16 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 07:56 UTC, Stop 0,11311429 USDT, Menge 33,60082840. Letzter Kurs 0,12070000 USDT (16.12.2026 09:16 UTC).
- **ENS (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:01 UTC, Stop 3,08714286 USDT, Menge 9,45500685. Letzter Kurs 2,78000000 USDT (16.12.2026 09:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 1’922,34593113. Letzter Kurs 0,31850000 USDT (16.12.2026 09:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 8,01151461. Letzter Kurs 85,76000000 USDT (16.12.2026 09:16 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 08:31 UTC, Stop 5,25928571 USDT, Menge 6,97785302. Letzter Kurs 5,60400000 USDT (16.12.2026 09:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 08:36 UTC, Stop 0,10885714 USDT, Menge 40,51719760. Letzter Kurs 0,09720000 USDT (16.12.2026 09:16 UTC).
- **CFX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 09:01 UTC, Stop 0,02654286 USDT, Menge 10’256,03605722. Letzter Kurs 0,03136000 USDT (16.12.2026 09:16 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:01 UTC, Stop 4,91714286 USDT, Menge 139,32941496. Letzter Kurs 4,57000000 USDT (16.12.2026 09:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:01 UTC, Stop 0,76057143 USDT, Menge 713,87551048. Letzter Kurs 0,70600000 USDT (16.12.2026 09:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:11 UTC, Stop 0,01336000 USDT, Menge 47’507,81158562. Letzter Kurs 0,01227000 USDT (16.12.2026 09:16 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 09:11 UTC, Stop 0,34215714 USDT, Menge 770,50926479. Letzter Kurs 0,31770000 USDT (16.12.2026 09:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’377,52000000 USDT (16.12.2026 09:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74170000 USDT (16.12.2026 09:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09750000 USDT (16.12.2026 09:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54300000 USDT (16.12.2026 09:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 64,09000000 USDT (16.12.2026 09:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00232300 USDT (16.12.2026 09:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04126000 USDT (16.12.2026 09:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12070000 USDT (16.12.2026 09:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09880000 USDT (16.12.2026 09:16 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01110000 USDT (16.12.2026 09:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:06 UTC, Stop 0,29904286 USDT, Menge 2’603,48146204. Letzter Kurs 0,31850000 USDT (16.12.2026 09:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:11 UTC, Stop 0,06375714 USDT, Menge 0,00000000. Letzter Kurs 0,06680000 USDT (16.12.2026 09:16 UTC).
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 08:31 UTC, Stop 80,48571429 USDT, Menge 0,08099819. Letzter Kurs 85,76000000 USDT (16.12.2026 09:16 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 08:36 UTC, Stop 0,10885714 USDT, Menge 56,01484331. Letzter Kurs 0,09720000 USDT (16.12.2026 09:16 UTC).
- **CFX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 09:01 UTC, Stop 0,02654286 USDT, Menge 289,02312814. Letzter Kurs 0,03136000 USDT (16.12.2026 09:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 09:11 UTC, Stop 0,01336000 USDT, Menge 27’986,88742069. Letzter Kurs 0,01227000 USDT (16.12.2026 09:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’377,52000000 USDT (16.12.2026 09:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74170000 USDT (16.12.2026 09:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09750000 USDT (16.12.2026 09:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54300000 USDT (16.12.2026 09:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’113,94000000 USDT (16.12.2026 09:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 64,09000000 USDT (16.12.2026 09:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’113,94000000 USDT (16.12.2026 09:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 64,09000000 USDT (16.12.2026 09:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’113,94000000 USDT (16.12.2026 09:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 64,09000000 USDT (16.12.2026 09:16 UTC).

## Letzte 15 Trades

- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 06:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04860000, Hyperliquid-Kurs 0,04851000 USDT. Stop 0,04555714 USDT aus 3 × ATR (0,00101429), Menge 120,35418866, Einsatz 5,85 USDT, geplantes Verlustrisiko 0,38 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04810000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,06 USDT, nach Gebühren -0,07 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 08:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,81100000, Hyperliquid-Kurs 1,81160000 USDT. Stop 1,87614286 USDT aus 3 × ATR (0,02171429), Menge 260,63377784, Einsatz 472,01 USDT, geplantes Verlustrisiko 17,94 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80300000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren 2,09 USDT, nach Gebühren 1,14 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06850700 USDT. Stop 0,06555714 USDT aus 3 × ATR (0,00101429), Menge 55,58667880, Einsatz 3,81 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06840000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **APE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 06:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04860000, Hyperliquid-Kurs 0,04851000 USDT. Stop 0,04555714 USDT aus 3 × ATR (0,00101429), Menge 205,11078040, Einsatz 9,97 USDT, geplantes Verlustrisiko 0,64 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04810000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,10 USDT, nach Gebühren -0,12 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 08:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,81100000, Hyperliquid-Kurs 1,81160000 USDT. Stop 1,87614286 USDT aus 3 × ATR (0,02171429), Menge 191,91934356, Einsatz 347,57 USDT, geplantes Verlustrisiko 13,21 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80300000 USDT, Gebühr 0,35 USDT, Ergebnis vor Gebühren 1,54 USDT, nach Gebühren 0,84 USDT.
- **0G (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06850700 USDT. Stop 0,06555714 USDT aus 3 × ATR (0,00101429), Menge 96,37580324, Einsatz 6,61 USDT, geplantes Verlustrisiko 0,31 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06840000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,03 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 06:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04860000, Hyperliquid-Kurs 0,04851000 USDT. Stop 0,04251429 USDT aus 3 × ATR (0,00101429), Menge 3’275,22062527, Einsatz 159,18 USDT, geplantes Verlustrisiko 20,23 USDT, Einstiegsgebühr 0,16 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04810000 USDT, Gebühr 0,16 USDT, Ergebnis vor Gebühren -1,64 USDT, nach Gebühren -1,95 USDT.
- **CAKE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,36200000, Hyperliquid-Kurs 1,36105000 USDT. Stop 1,44857143 USDT aus 3 × ATR (0,01442857), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,35500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 08:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,81100000, Hyperliquid-Kurs 1,81160000 USDT. Stop 1,94128571 USDT aus 3 × ATR (0,02171429), Menge 370,53858114, Einsatz 671,05 USDT, geplantes Verlustrisiko 49,67 USDT, Einstiegsgebühr 0,67 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80300000 USDT, Gebühr 0,67 USDT, Ergebnis vor Gebühren 2,96 USDT, nach Gebühren 1,63 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06850700 USDT. Stop 0,06251429 USDT aus 3 × ATR (0,00101429), Menge 53,00556417, Einsatz 3,64 USDT, geplantes Verlustrisiko 0,33 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06840000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 06:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04860000, Hyperliquid-Kurs 0,04851000 USDT. Stop 0,04251429 USDT aus 3 × ATR (0,00101429), Menge 325,31371279, Einsatz 15,81 USDT, geplantes Verlustrisiko 2,01 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04810000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,16 USDT, nach Gebühren -0,19 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 08:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,81100000, Hyperliquid-Kurs 1,81160000 USDT. Stop 1,94128571 USDT aus 3 × ATR (0,02171429), Menge 181,65556908, Einsatz 328,98 USDT, geplantes Verlustrisiko 24,35 USDT, Einstiegsgebühr 0,33 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80300000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren 1,45 USDT, nach Gebühren 0,80 USDT.
- **0G (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 09:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06860000, Hyperliquid-Kurs 0,06850700 USDT. Stop 0,06251429 USDT aus 3 × ATR (0,00101429), Menge 70,28894283, Einsatz 4,82 USDT, geplantes Verlustrisiko 0,44 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06840000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**
  - Einstieg 16.12.2026 06:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04860000, Hyperliquid-Kurs 0,04851000 USDT. Stop 0,04251429 USDT aus 3 × ATR (0,00101429), Menge 30,13538223, Einsatz 1,46 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 09:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04810000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,02 USDT, nach Gebühren -0,02 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 09:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01234000, Hyperliquid-Kurs 0,01233600 USDT. Stop 0,01285000 USDT aus 3 × ATR (0,00017000), Menge 39’118,45798747, Einsatz 482,72 USDT, geplantes Verlustrisiko 20,94 USDT, Einstiegsgebühr 0,48 USDT.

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
