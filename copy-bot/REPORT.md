# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 22:46 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’442,16 USDT wert (-5,58 %, Kursstand 16.12.2026 22:46 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’270,10 USDT | 2,70 % | 8,28 Pp. | 385 | 390,86 USDT | 0,84× |
| a | normal | 8’941,97 USDT | -10,58 % | -5,00 Pp. | 299 | 375,38 USDT | -2,95× |
| a | aggressiv | 8’597,89 USDT | -14,02 % | -8,44 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’818,51 USDT | -1,81 % | 3,76 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’717,37 USDT | -2,83 % | 2,75 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’434,41 USDT | -5,66 % | -0,08 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’767,82 USDT | -2,32 % | 6,85 Pp. | 592 | 423,20 USDT | 0,12× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’594,95 USDT | -4,05 % | 5,13 Pp. | 320 | 238,95 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’362,81 USDT | -6,37 % | 2,80 Pp. | 143 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’123,60 USDT | 1,24 % | 10,41 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’265,44 USDT | 2,65 % | 11,83 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’679,63 USDT | 6,80 % | 15,97 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’358,88000000 USDT (16.12.2026 22:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73410000 USDT (16.12.2026 22:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,52600000 USDT (16.12.2026 22:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00238100 USDT (16.12.2026 22:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03912000 USDT (16.12.2026 22:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11990000 USDT (16.12.2026 22:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,10010000 USDT (16.12.2026 22:46 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,34100000 USDT (16.12.2026 22:46 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:01 UTC, Stop 1,87407143 USDT, Menge 0,00000000. Letzter Kurs 1,81200000 USDT (16.12.2026 22:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 3’288,03772156. Letzter Kurs 0,00278000 USDT (16.12.2026 22:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 22:01 UTC, Stop 5,83500000 USDT, Menge 0,53589331. Letzter Kurs 5,65800000 USDT (16.12.2026 22:46 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 22:01 UTC, Stop 0,05757857 USDT, Menge 0,00000000. Letzter Kurs 0,06050000 USDT (16.12.2026 22:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07207143 USDT, Menge 10’927,52649231. Letzter Kurs 0,06940000 USDT (16.12.2026 22:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00182750 USDT, Menge 3’039,42291418. Letzter Kurs 0,00188000 USDT (16.12.2026 22:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’358,88000000 USDT (16.12.2026 22:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73410000 USDT (16.12.2026 22:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,52600000 USDT (16.12.2026 22:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00238100 USDT (16.12.2026 22:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03912000 USDT (16.12.2026 22:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11990000 USDT (16.12.2026 22:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,10010000 USDT (16.12.2026 22:46 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,34100000 USDT (16.12.2026 22:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 4’195,40383249. Letzter Kurs 0,00278000 USDT (16.12.2026 22:46 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 21:46 UTC, Stop 0,01058643 USDT, Menge 0,00000000. Letzter Kurs 0,01124000 USDT (16.12.2026 22:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 22:01 UTC, Stop 5,83500000 USDT, Menge 0,53302978. Letzter Kurs 5,65800000 USDT (16.12.2026 22:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07207143 USDT, Menge 2’237,93815304. Letzter Kurs 0,06940000 USDT (16.12.2026 22:46 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 22:11 UTC, Stop 0,01169786 USDT, Menge 0,00000000. Letzter Kurs 0,01237000 USDT (16.12.2026 22:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00182750 USDT, Menge 3’098,81160586. Letzter Kurs 0,00188000 USDT (16.12.2026 22:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’358,88000000 USDT (16.12.2026 22:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73410000 USDT (16.12.2026 22:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03912000 USDT (16.12.2026 22:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11990000 USDT (16.12.2026 22:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,10010000 USDT (16.12.2026 22:46 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,34100000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’358,88000000 USDT (16.12.2026 22:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73410000 USDT (16.12.2026 22:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10060000 USDT (16.12.2026 22:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,52600000 USDT (16.12.2026 22:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,03000000 USDT (16.12.2026 22:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00238100 USDT (16.12.2026 22:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03912000 USDT (16.12.2026 22:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11990000 USDT (16.12.2026 22:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,10010000 USDT (16.12.2026 22:46 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04519700 USDT (16.12.2026 22:46 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,34100000 USDT (16.12.2026 22:46 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,06028571 USDT, Menge 8’151,06337028. Letzter Kurs 0,06590000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:06 UTC, Stop 47’273,31428571 USDT, Menge 0,00524045. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 175’579,91528531. Letzter Kurs 0,00278000 USDT (16.12.2026 22:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 22:01 UTC, Stop 6,02700000 USDT, Menge 124,12245624. Letzter Kurs 5,65800000 USDT (16.12.2026 22:46 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 22:01 UTC, Stop 0,05515714 USDT, Menge 6’711,49042072. Letzter Kurs 0,06050000 USDT (16.12.2026 22:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07494286 USDT, Menge 8’308,63515761. Letzter Kurs 0,06940000 USDT (16.12.2026 22:46 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 22:11 UTC, Stop 0,01112571 USDT, Menge 24’236,76629948. Letzter Kurs 0,01237000 USDT (16.12.2026 22:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00176900 USDT, Menge 354’008,86522609. Letzter Kurs 0,00188000 USDT (16.12.2026 22:46 UTC).
- **CFX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 22:26 UTC, Stop 0,02396000 USDT, Menge 137,87292654. Letzter Kurs 0,03193000 USDT (16.12.2026 22:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’358,88000000 USDT (16.12.2026 22:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73410000 USDT (16.12.2026 22:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10060000 USDT (16.12.2026 22:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,52600000 USDT (16.12.2026 22:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,03000000 USDT (16.12.2026 22:46 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00238100 USDT (16.12.2026 22:46 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03912000 USDT (16.12.2026 22:46 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11990000 USDT (16.12.2026 22:46 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,10010000 USDT (16.12.2026 22:46 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04519700 USDT (16.12.2026 22:46 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,34100000 USDT (16.12.2026 22:46 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:01 UTC, Stop 1,94114286 USDT, Menge 0,00000000. Letzter Kurs 1,81200000 USDT (16.12.2026 22:46 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 5’909,16081743. Letzter Kurs 0,00278000 USDT (16.12.2026 22:46 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 21:51 UTC, Stop 0,11084286 USDT, Menge 0,00000000. Letzter Kurs 0,11990000 USDT (16.12.2026 22:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 22:01 UTC, Stop 6,02700000 USDT, Menge 2,65274328. Letzter Kurs 5,65800000 USDT (16.12.2026 22:46 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07494286 USDT, Menge 2’320,58141107. Letzter Kurs 0,06940000 USDT (16.12.2026 22:46 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00176900 USDT, Menge 5’118,67948839. Letzter Kurs 0,00188000 USDT (16.12.2026 22:46 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 22:21 UTC, Stop 0,05298571 USDT, Menge 0,00000000. Letzter Kurs 0,04770000 USDT (16.12.2026 22:46 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’358,88000000 USDT (16.12.2026 22:46 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73410000 USDT (16.12.2026 22:46 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10060000 USDT (16.12.2026 22:46 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,52600000 USDT (16.12.2026 22:46 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 22:01 UTC, Stop 6,02700000 USDT, Menge 0,28562079. Letzter Kurs 5,65800000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,03000000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,03000000 USDT (16.12.2026 22:46 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’089,08000000 USDT (16.12.2026 22:46 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,03000000 USDT (16.12.2026 22:46 UTC).

## Letzte 15 Trades

- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 22:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09773900 USDT. Stop 0,10327857 USDT aus 3 × ATR (0,00179286), Menge 10,39687838, Einsatz 1,02 USDT, geplantes Verlustrisiko 0,06 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 22:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09750000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 22:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09773900 USDT. Stop 0,10865714 USDT aus 3 × ATR (0,00179286), Menge 70,37504664, Einsatz 6,89 USDT, geplantes Verlustrisiko 0,77 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 22:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09750000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,03 USDT, nach Gebühren 0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 22:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09773900 USDT. Stop 0,10865714 USDT aus 3 × ATR (0,00179286), Menge 26,45747889, Einsatz 2,59 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 22:26 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09750000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,01 USDT.
- **CFX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 22:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03185000, Hyperliquid-Kurs 0,03175400 USDT. Stop 0,02396000 USDT aus 3 × ATR (0,00131500), Menge 137,87292654, Einsatz 4,39 USDT, geplantes Verlustrisiko 1,10 USDT, Einstiegsgebühr 0,00 USDT.
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 21:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03219000, Hyperliquid-Kurs 0,03211200 USDT. Stop 0,04012714 USDT aus 3 × ATR (0,00132286), Menge 116,02287766, Einsatz 3,73 USDT, geplantes Verlustrisiko 0,93 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 22:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03178000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,05 USDT, nach Gebühren 0,04 USDT.
- **CFX (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 21:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03219000, Hyperliquid-Kurs 0,03211200 USDT. Stop 0,04012714 USDT aus 3 × ATR (0,00132286), Menge 138,13294756, Einsatz 4,45 USDT, geplantes Verlustrisiko 1,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 22:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03178000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,06 USDT, nach Gebühren 0,05 USDT.
- **APE (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 22:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04750000, Hyperliquid-Kurs 0,04751000 USDT. Stop 0,05298571 USDT aus 3 × ATR (0,00091429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 21:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09600000, Hyperliquid-Kurs 0,09587500 USDT. Stop 0,09055714 USDT aus 3 × ATR (0,00181429), Menge 92,70024745, Einsatz 8,90 USDT, geplantes Verlustrisiko 0,52 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09780000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,17 USDT, nach Gebühren 0,15 USDT.
- **DOGE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 22:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04373000, Hyperliquid-Kurs 0,04369000 USDT. Stop 0,04529214 USDT aus 3 × ATR (0,00052071), Menge 71,08472240, Einsatz 3,11 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04382000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 21:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09600000, Hyperliquid-Kurs 0,09587500 USDT. Stop 0,09055714 USDT aus 3 × ATR (0,00181429), Menge 79,62515243, Einsatz 7,64 USDT, geplantes Verlustrisiko 0,45 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09780000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,14 USDT, nach Gebühren 0,13 USDT.
- **DOGE (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 22:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04373000, Hyperliquid-Kurs 0,04369000 USDT. Stop 0,04529214 USDT aus 3 × ATR (0,00052071), Menge 70,41170902, Einsatz 3,08 USDT, geplantes Verlustrisiko 0,12 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04382000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 21:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09600000, Hyperliquid-Kurs 0,09587500 USDT. Stop 0,08511429 USDT aus 3 × ATR (0,00181429), Menge 130,31042379, Einsatz 12,51 USDT, geplantes Verlustrisiko 1,44 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09780000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,23 USDT, nach Gebühren 0,21 USDT.
- **DOGE (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 22:06 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04373000, Hyperliquid-Kurs 0,04369000 USDT. Stop 0,04685429 USDT aus 3 × ATR (0,00052071), Menge 15’253,11915287, Einsatz 667,02 USDT, geplantes Verlustrisiko 49,04 USDT, Einstiegsgebühr 0,67 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04382000 USDT, Gebühr 0,67 USDT, Ergebnis vor Gebühren -1,37 USDT, nach Gebühren -2,71 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 21:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09600000, Hyperliquid-Kurs 0,09587500 USDT. Stop 0,08511429 USDT aus 3 × ATR (0,00181429), Menge 173,44617953, Einsatz 16,65 USDT, geplantes Verlustrisiko 1,92 USDT, Einstiegsgebühr 0,02 USDT.
  - Ausstieg 16.12.2026 22:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09780000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren 0,31 USDT, nach Gebühren 0,28 USDT.
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 22:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00188600, Hyperliquid-Kurs 0,00188200 USDT. Stop 0,00182750 USDT aus 3 × ATR (0,00001950), Menge 3’039,42291418, Einsatz 5,73 USDT, geplantes Verlustrisiko 0,19 USDT, Einstiegsgebühr 0,01 USDT.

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
