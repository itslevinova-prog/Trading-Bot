# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 07:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’476,11 USDT wert (-5,24 %, Kursstand 16.12.2026 07:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’255,32 USDT | 2,55 % | 7,79 Pp. | 276 | 324,28 USDT | 1,10× |
| a | normal | 8’844,72 USDT | -11,55 % | -6,31 Pp. | 189 | 328,72 USDT | -3,20× |
| a | aggressiv | 8’492,69 USDT | -15,07 % | -9,83 Pp. | 102 | 335,41 USDT | -4,47× |
| b | vorsichtig | 9’813,60 USDT | -1,86 % | 3,37 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’707,64 USDT | -2,92 % | 2,32 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’415,53 USDT | -5,84 % | -0,61 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’995,29 USDT | -0,05 % | 8,80 Pp. | 301 | 233,52 USDT | 0,56× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’585,92 USDT | -4,14 % | 4,71 Pp. | 191 | 204,69 USDT | -1,98× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’319,98 USDT | -6,80 % | 2,05 Pp. | 114 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’122,31 USDT | 1,22 % | 10,07 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’262,91 USDT | 2,63 % | 11,48 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’675,43 USDT | 6,75 % | 15,60 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’388,62000000 USDT (16.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73800000 USDT (16.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54400000 USDT (16.12.2026 07:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231700 USDT (16.12.2026 07:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04225000 USDT (16.12.2026 07:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12010000 USDT (16.12.2026 07:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09930000 USDT (16.12.2026 07:01 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 28,42642857 USDT, Menge 16,99322378. Letzter Kurs 26,98000000 USDT (16.12.2026 07:01 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 2’783,18725745. Letzter Kurs 0,32100000 USDT (16.12.2026 07:01 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 33,76191680. Letzter Kurs 13,93950000 USDT (16.12.2026 07:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04370314 USDT, Menge 0,00000000. Letzter Kurs 0,04655100 USDT (16.12.2026 07:01 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 06:16 UTC, Stop 0,06910000 USDT, Menge 109,80439348. Letzter Kurs 0,06680000 USDT (16.12.2026 07:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 29,74378666. Letzter Kurs 0,01116000 USDT (16.12.2026 07:01 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 120,35418866. Letzter Kurs 0,04850000 USDT (16.12.2026 07:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:46 UTC, Stop 0,01187500 USDT, Menge 152,66888144. Letzter Kurs 0,01240000 USDT (16.12.2026 07:01 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 06:56 UTC, Stop 0,05974286 USDT, Menge 115,53634280. Letzter Kurs 0,06210000 USDT (16.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’388,62000000 USDT (16.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73800000 USDT (16.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54400000 USDT (16.12.2026 07:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231700 USDT (16.12.2026 07:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04225000 USDT (16.12.2026 07:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12010000 USDT (16.12.2026 07:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09930000 USDT (16.12.2026 07:01 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 4’888,70838938. Letzter Kurs 0,32100000 USDT (16.12.2026 07:01 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,60657143 USDT, Menge 24,65586686. Letzter Kurs 13,93950000 USDT (16.12.2026 07:01 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 06:16 UTC, Stop 0,06910000 USDT, Menge 155,93975780. Letzter Kurs 0,06680000 USDT (16.12.2026 07:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01067429 USDT, Menge 366,11638796. Letzter Kurs 0,01116000 USDT (16.12.2026 07:01 UTC).
- **APE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04555714 USDT, Menge 205,11078040. Letzter Kurs 0,04850000 USDT (16.12.2026 07:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:46 UTC, Stop 0,01187500 USDT, Menge 266,49397733. Letzter Kurs 0,01240000 USDT (16.12.2026 07:01 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 06:56 UTC, Stop 0,05974286 USDT, Menge 114,46251492. Letzter Kurs 0,06210000 USDT (16.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’388,62000000 USDT (16.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73800000 USDT (16.12.2026 07:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04225000 USDT (16.12.2026 07:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12010000 USDT (16.12.2026 07:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09930000 USDT (16.12.2026 07:01 UTC).
- **APT (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 05:16 UTC, Stop 0,33815714 USDT, Menge 162,32825576. Letzter Kurs 0,32100000 USDT (16.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’247,62000000 USDT (16.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’247,62000000 USDT (16.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’247,62000000 USDT (16.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’388,62000000 USDT (16.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73800000 USDT (16.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09650000 USDT (16.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54400000 USDT (16.12.2026 07:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,89000000 USDT (16.12.2026 07:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231700 USDT (16.12.2026 07:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04225000 USDT (16.12.2026 07:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12010000 USDT (16.12.2026 07:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09930000 USDT (16.12.2026 07:01 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01664000 USDT (16.12.2026 07:01 UTC).
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,03977857 USDT, Menge 1’763,16282381. Letzter Kurs 0,04333000 USDT (16.12.2026 07:01 UTC).
- **DASH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:31 UTC, Stop 29,54285714 USDT, Menge 21,72336028. Letzter Kurs 26,98000000 USDT (16.12.2026 07:01 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 05:16 UTC, Stop 0,35101429 USDT, Menge 1’881,15920674. Letzter Kurs 0,32100000 USDT (16.12.2026 07:01 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 54,66478723. Letzter Kurs 13,93950000 USDT (16.12.2026 07:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:11 UTC, Stop 0,04089729 USDT, Menge 2’495,70256682. Letzter Kurs 0,04655100 USDT (16.12.2026 07:01 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:16 UTC, Stop 0,07090000 USDT, Menge 2’288,82545030. Letzter Kurs 0,06680000 USDT (16.12.2026 07:01 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 119,51266806. Letzter Kurs 0,00188900 USDT (16.12.2026 07:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 54’786,02620331. Letzter Kurs 0,01116000 USDT (16.12.2026 07:01 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 3’275,22062527. Letzter Kurs 0,04850000 USDT (16.12.2026 07:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:46 UTC, Stop 0,01138000 USDT, Menge 18’976,10558133. Letzter Kurs 0,01240000 USDT (16.12.2026 07:01 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:56 UTC, Stop 0,05738571 USDT, Menge 10’340,71262657. Letzter Kurs 0,06210000 USDT (16.12.2026 07:01 UTC).
- **ETHFI (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 06:56 UTC, Stop 0,31178571 USDT, Menge 1’027,73660841. Letzter Kurs 0,34450000 USDT (16.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’388,62000000 USDT (16.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73800000 USDT (16.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09650000 USDT (16.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54400000 USDT (16.12.2026 07:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,89000000 USDT (16.12.2026 07:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231700 USDT (16.12.2026 07:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04225000 USDT (16.12.2026 07:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12010000 USDT (16.12.2026 07:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09930000 USDT (16.12.2026 07:01 UTC).
- **APT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 05:16 UTC, Stop 0,35101429 USDT, Menge 2’634,24144858. Letzter Kurs 0,32100000 USDT (16.12.2026 07:01 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 05:26 UTC, Stop 13,15914286 USDT, Menge 23,74747730. Letzter Kurs 13,93950000 USDT (16.12.2026 07:01 UTC).
- **ACE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:16 UTC, Stop 0,07090000 USDT, Menge 111,64717632. Letzter Kurs 0,06680000 USDT (16.12.2026 07:01 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 06:26 UTC, Stop 0,00202586 USDT, Menge 236,84547978. Letzter Kurs 0,00188900 USDT (16.12.2026 07:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:31 UTC, Stop 0,01022857 USDT, Menge 360,49022227. Letzter Kurs 0,01116000 USDT (16.12.2026 07:01 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 325,31371279. Letzter Kurs 0,04850000 USDT (16.12.2026 07:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:46 UTC, Stop 0,01138000 USDT, Menge 130,00613723. Letzter Kurs 0,01240000 USDT (16.12.2026 07:01 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 06:56 UTC, Stop 0,05738571 USDT, Menge 73,77272738. Letzter Kurs 0,06210000 USDT (16.12.2026 07:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’388,62000000 USDT (16.12.2026 07:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73800000 USDT (16.12.2026 07:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09650000 USDT (16.12.2026 07:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54400000 USDT (16.12.2026 07:01 UTC).
- **APE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 06:41 UTC, Stop 0,04251429 USDT, Menge 30,13538223. Letzter Kurs 0,04850000 USDT (16.12.2026 07:01 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 06:46 UTC, Stop 0,01138000 USDT, Menge 18,27129669. Letzter Kurs 0,01240000 USDT (16.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’247,62000000 USDT (16.12.2026 07:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,89000000 USDT (16.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’247,62000000 USDT (16.12.2026 07:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,89000000 USDT (16.12.2026 07:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’247,62000000 USDT (16.12.2026 07:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,89000000 USDT (16.12.2026 07:01 UTC).

## Letzte 15 Trades

- **PENDLE (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 04:46 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,86200000, Hyperliquid-Kurs 0,86179500 USDT. Stop 0,91171429 USDT aus 3 × ATR (0,01657143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 07:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,85300000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **SPX (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 16.12.2026 06:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,24166000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,22003857 USDT aus 3 × ATR (0,00360357), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 07:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,24141000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 04:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07010000, Hyperliquid-Kurs 0,06997500 USDT. Stop 0,07355000 USDT aus 3 × ATR (0,00115000), Menge 65,71307631, Einsatz 4,61 USDT, geplantes Verlustrisiko 0,24 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06950000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,04 USDT, nach Gebühren 0,03 USDT.
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 06:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00291000, Hyperliquid-Kurs 0,00291300 USDT. Stop 0,00304071 USDT aus 3 × ATR (0,00004357), Menge 1’536,25944629, Einsatz 4,47 USDT, geplantes Verlustrisiko 0,21 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00293000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,03 USDT, nach Gebühren -0,04 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 04:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07010000, Hyperliquid-Kurs 0,06997500 USDT. Stop 0,07355000 USDT aus 3 × ATR (0,00115000), Menge 61,16765752, Einsatz 4,29 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06950000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,04 USDT, nach Gebühren 0,03 USDT.
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 06:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00291000, Hyperliquid-Kurs 0,00291300 USDT. Stop 0,00304071 USDT aus 3 × ATR (0,00004357), Menge 2’113,24877352, Einsatz 6,15 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00293000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,04 USDT, nach Gebühren -0,05 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 04:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07010000, Hyperliquid-Kurs 0,06997500 USDT. Stop 0,07700000 USDT aus 3 × ATR (0,00115000), Menge 9,57894062, Einsatz 0,67 USDT, geplantes Verlustrisiko 0,07 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06950000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,00 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 05:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09940000, Hyperliquid-Kurs 0,09922600 USDT. Stop 0,08701429 USDT aus 3 × ATR (0,00206429), Menge 1’882,95214703, Einsatz 187,17 USDT, geplantes Verlustrisiko 23,67 USDT, Einstiegsgebühr 0,19 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09880000 USDT, Gebühr 0,19 USDT, Ergebnis vor Gebühren -1,13 USDT, nach Gebühren -1,50 USDT.
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 06:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00291000, Hyperliquid-Kurs 0,00291300 USDT. Stop 0,00317143 USDT aus 3 × ATR (0,00004357), Menge 135’043,98968319, Einsatz 392,98 USDT, geplantes Verlustrisiko 36,13 USDT, Einstiegsgebühr 0,39 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00293000 USDT, Gebühr 0,40 USDT, Ergebnis vor Gebühren -2,70 USDT, nach Gebühren -3,49 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 06:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,91900000, Hyperliquid-Kurs 0,91860000 USDT. Stop 0,85942857 USDT aus 3 × ATR (0,00992857), Menge 459,72722990, Einsatz 422,49 USDT, geplantes Verlustrisiko 28,20 USDT, Einstiegsgebühr 0,42 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92100000 USDT, Gebühr 0,42 USDT, Ergebnis vor Gebühren 0,92 USDT, nach Gebühren 0,07 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 04:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07010000, Hyperliquid-Kurs 0,06997500 USDT. Stop 0,07700000 USDT aus 3 × ATR (0,00115000), Menge 12,93106847, Einsatz 0,91 USDT, geplantes Verlustrisiko 0,09 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06950000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 05:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,09940000, Hyperliquid-Kurs 0,09922600 USDT. Stop 0,08701429 USDT aus 3 × ATR (0,00206429), Menge 1,58156791, Einsatz 0,16 USDT, geplantes Verlustrisiko 0,02 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09880000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 06:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00291000, Hyperliquid-Kurs 0,00291300 USDT. Stop 0,00317143 USDT aus 3 × ATR (0,00004357), Menge 592,78154725, Einsatz 1,72 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00293000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 06:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,91900000, Hyperliquid-Kurs 0,91860000 USDT. Stop 0,85942857 USDT aus 3 × ATR (0,00992857), Menge 3,18736264, Einsatz 2,93 USDT, geplantes Verlustrisiko 0,20 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 06:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,92100000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,01 USDT, nach Gebühren 0,00 USDT.
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 06:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06210000, Hyperliquid-Kurs 0,06198000 USDT. Stop 0,05974286 USDT aus 3 × ATR (0,00078571), Menge 115,53634280, Einsatz 7,17 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,01 USDT.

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
