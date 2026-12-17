# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 17.12.2026 00:01 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’447,15 USDT wert (-5,53 %, Kursstand 17.12.2026 00:01 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’207,85 USDT | 2,08 % | 7,61 Pp. | 387 | 390,87 USDT | 0,84× |
| a | normal | 8’912,99 USDT | -10,87 % | -5,34 Pp. | 301 | 375,39 USDT | -2,95× |
| a | aggressiv | 8’592,64 USDT | -14,07 % | -8,55 Pp. | 111 | 336,33 USDT | -4,47× |
| b | vorsichtig | 9’817,79 USDT | -1,82 % | 3,71 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’715,94 USDT | -2,84 % | 2,69 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’431,64 USDT | -5,68 % | -0,16 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’726,49 USDT | -2,74 % | 6,39 Pp. | 599 | 427,05 USDT | 0,12× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’526,57 USDT | -4,73 % | 4,39 Pp. | 323 | 238,96 USDT | -1,81× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’313,62 USDT | -6,86 % | 2,26 Pp. | 144 | 227,32 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’117,63 USDT | 1,18 % | 10,30 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’253,31 USDT | 2,53 % | 11,66 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’655,25 USDT | 6,55 % | 15,68 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’362,38000000 USDT (17.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73400000 USDT (17.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53400000 USDT (17.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00243100 USDT (17.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,03909000 USDT (17.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12090000 USDT (17.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,10160000 USDT (17.12.2026 00:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 735,21691356. Letzter Kurs 1,34700000 USDT (17.12.2026 00:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 3’288,03772156. Letzter Kurs 0,00280000 USDT (17.12.2026 00:01 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 22:01 UTC, Stop 0,05757857 USDT, Menge 0,00000000. Letzter Kurs 0,06120000 USDT (17.12.2026 00:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07207143 USDT, Menge 10’927,52649231. Letzter Kurs 0,06960000 USDT (17.12.2026 00:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00182750 USDT, Menge 3’039,42291418. Letzter Kurs 0,00189000 USDT (17.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’362,38000000 USDT (17.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73400000 USDT (17.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53400000 USDT (17.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00243100 USDT (17.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,03909000 USDT (17.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12090000 USDT (17.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,10160000 USDT (17.12.2026 00:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 1’265,64875355. Letzter Kurs 1,34700000 USDT (17.12.2026 00:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00290071 USDT, Menge 4’195,40383249. Letzter Kurs 0,00280000 USDT (17.12.2026 00:01 UTC).
- **BIO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 21:46 UTC, Stop 0,01058643 USDT, Menge 0,00000000. Letzter Kurs 0,01132000 USDT (17.12.2026 00:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07207143 USDT, Menge 2’237,93815304. Letzter Kurs 0,06960000 USDT (17.12.2026 00:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00182750 USDT, Menge 3’098,81160586. Letzter Kurs 0,00189000 USDT (17.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’362,38000000 USDT (17.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73400000 USDT (17.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,03909000 USDT (17.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12090000 USDT (17.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,10160000 USDT (17.12.2026 00:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 16:56 UTC, Stop 1,20485714 USDT, Menge 39,35707858. Letzter Kurs 1,34700000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’362,38000000 USDT (17.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73400000 USDT (17.12.2026 00:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,10230000 USDT (17.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53400000 USDT (17.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,64000000 USDT (17.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00243100 USDT (17.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,03909000 USDT (17.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12090000 USDT (17.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,10160000 USDT (17.12.2026 00:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 140,91249783. Letzter Kurs 0,04495600 USDT (17.12.2026 00:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 358,06251764. Letzter Kurs 1,34700000 USDT (17.12.2026 00:01 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 19:16 UTC, Stop 0,06028571 USDT, Menge 8’151,06337028. Letzter Kurs 0,06630000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:06 UTC, Stop 47’273,31428571 USDT, Menge 0,00524045. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 175’579,91528531. Letzter Kurs 0,00280000 USDT (17.12.2026 00:01 UTC).
- **BERA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 22:01 UTC, Stop 0,05515714 USDT, Menge 6’711,49042072. Letzter Kurs 0,06120000 USDT (17.12.2026 00:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07494286 USDT, Menge 8’308,63515761. Letzter Kurs 0,06960000 USDT (17.12.2026 00:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00176900 USDT, Menge 354’008,86522609. Letzter Kurs 0,00189000 USDT (17.12.2026 00:01 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 23:16 UTC, Stop 0,08535714 USDT, Menge 0,00000000. Letzter Kurs 0,09680000 USDT (17.12.2026 00:01 UTC).
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 23:41 UTC, Stop 0,00630529 USDT, Menge 53’330,44959251. Letzter Kurs 0,00719500 USDT (17.12.2026 00:01 UTC).
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 23:51 UTC, Stop 0,35315714 USDT, Menge 272,27712066. Letzter Kurs 0,32630000 USDT (17.12.2026 00:01 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 23:56 UTC, Stop 0,01354143 USDT, Menge 39’474,89653026. Letzter Kurs 0,01241000 USDT (17.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’362,38000000 USDT (17.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73400000 USDT (17.12.2026 00:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,10230000 USDT (17.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53400000 USDT (17.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,64000000 USDT (17.12.2026 00:01 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00243100 USDT (17.12.2026 00:01 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,03909000 USDT (17.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12090000 USDT (17.12.2026 00:01 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,10160000 USDT (17.12.2026 00:01 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 13:11 UTC, Stop 0,04109386 USDT, Menge 69,85211788. Letzter Kurs 0,04495600 USDT (17.12.2026 00:01 UTC).
- **MORPHO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 16:56 UTC, Stop 1,13671429 USDT, Menge 700,87950785. Letzter Kurs 1,34700000 USDT (17.12.2026 00:01 UTC).
- **BLUR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 21:36 UTC, Stop 0,00303143 USDT, Menge 5’909,16081743. Letzter Kurs 0,00280000 USDT (17.12.2026 00:01 UTC).
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 21:51 UTC, Stop 0,11084286 USDT, Menge 0,00000000. Letzter Kurs 0,12090000 USDT (17.12.2026 00:01 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 22:11 UTC, Stop 0,07494286 USDT, Menge 2’320,58141107. Letzter Kurs 0,06960000 USDT (17.12.2026 00:01 UTC).
- **ANIME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 22:16 UTC, Stop 0,00176900 USDT, Menge 5’118,67948839. Letzter Kurs 0,00189000 USDT (17.12.2026 00:01 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’362,38000000 USDT (17.12.2026 00:01 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73400000 USDT (17.12.2026 00:01 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,10230000 USDT (17.12.2026 00:01 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53400000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,64000000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,64000000 USDT (17.12.2026 00:01 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’112,41000000 USDT (17.12.2026 00:01 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,64000000 USDT (17.12.2026 00:01 UTC).

## Letzte 15 Trades

- **CFX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 22:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,03185000, Hyperliquid-Kurs 0,03175400 USDT. Stop 0,02396000 USDT aus 3 × ATR (0,00131500), Menge 137,87292654, Einsatz 4,39 USDT, geplantes Verlustrisiko 1,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 23:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,03252000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,09 USDT, nach Gebühren 0,08 USDT.
- **LINEA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 23:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00166200, Hyperliquid-Kurs 0,00165800 USDT. Stop 0,00182443 USDT aus 3 × ATR (0,00002707), Menge 294’198,16966572, Einsatz 488,96 USDT, geplantes Verlustrisiko 48,81 USDT, Einstiegsgebühr 0,49 USDT.
  - Ausstieg 16.12.2026 23:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00166400 USDT, Gebühr 0,49 USDT, Ergebnis vor Gebühren -0,59 USDT, nach Gebühren -1,57 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 23:56 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01241000, Hyperliquid-Kurs 0,01240300 USDT. Stop 0,01354143 USDT aus 3 × ATR (0,00018857), Menge 39’474,89653026, Einsatz 489,88 USDT, geplantes Verlustrisiko 45,69 USDT, Einstiegsgebühr 0,49 USDT.
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 23:46 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01237000, Hyperliquid-Kurs 0,01234900 USDT. Stop 0,01123857 USDT aus 3 × ATR (0,00018857), Menge 8’504,67499292, Einsatz 105,20 USDT, geplantes Verlustrisiko 9,82 USDT, Einstiegsgebühr 0,11 USDT.
  - Ausstieg 16.12.2026 23:51 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01239000 USDT, Gebühr 0,11 USDT, Ergebnis vor Gebühren 0,17 USDT, nach Gebühren -0,04 USDT.
- **AERO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 23:51 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,32530000, Hyperliquid-Kurs 0,32493000 USDT. Stop 0,35315714 USDT aus 3 × ATR (0,00464286), Menge 272,27712066, Einsatz 88,57 USDT, geplantes Verlustrisiko 7,77 USDT, Einstiegsgebühr 0,09 USDT.
- **PONS (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 23:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,14162000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,16367857 USDT aus 3 × ATR (0,00367643), Menge 768,47263862, Einsatz 108,83 USDT, geplantes Verlustrisiko 17,06 USDT, Einstiegsgebühr 0,05 USDT.
  - Ausstieg 16.12.2026 23:46 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,14037000 USDT, Gebühr 0,05 USDT, Ergebnis vor Gebühren 0,96 USDT, nach Gebühren 0,86 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,64300000, Hyperliquid-Kurs 5,63950000 USDT. Stop 5,83500000 USDT aus 3 × ATR (0,06400000), Menge 0,53589331, Einsatz 3,02 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,66700000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,64300000, Hyperliquid-Kurs 5,63950000 USDT. Stop 5,83500000 USDT aus 3 × ATR (0,06400000), Menge 0,53302978, Einsatz 3,01 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,66700000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,02 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,64300000, Hyperliquid-Kurs 5,63950000 USDT. Stop 6,02700000 USDT aus 3 × ATR (0,06400000), Menge 124,12245624, Einsatz 700,42 USDT, geplantes Verlustrisiko 49,11 USDT, Einstiegsgebühr 0,70 USDT.
  - Ausstieg 16.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,66700000 USDT, Gebühr 0,70 USDT, Ergebnis vor Gebühren -2,98 USDT, nach Gebühren -4,38 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 23:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01239000, Hyperliquid-Kurs 0,01238600 USDT. Stop 0,01352143 USDT aus 3 × ATR (0,00018857), Menge 23’860,12878174, Einsatz 295,63 USDT, geplantes Verlustrisiko 27,61 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 16.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,01234000 USDT, Gebühr 0,29 USDT, Ergebnis vor Gebühren 1,19 USDT, nach Gebühren 0,60 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,64300000, Hyperliquid-Kurs 5,63950000 USDT. Stop 6,02700000 USDT aus 3 × ATR (0,06400000), Menge 2,65274328, Einsatz 14,97 USDT, geplantes Verlustrisiko 1,05 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,66700000 USDT, Gebühr 0,02 USDT, Ergebnis vor Gebühren -0,06 USDT, nach Gebühren -0,09 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 16.12.2026 22:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,64300000, Hyperliquid-Kurs 5,63950000 USDT. Stop 6,02700000 USDT aus 3 × ATR (0,06400000), Menge 0,28562079, Einsatz 1,61 USDT, geplantes Verlustrisiko 0,11 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 23:41 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,66700000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,01 USDT, nach Gebühren -0,01 USDT.
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 23:41 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00720700, Hyperliquid-Kurs 0,00720500 USDT. Stop 0,00630529 USDT aus 3 × ATR (0,00015029), Menge 53’330,44959251, Einsatz 384,35 USDT, geplantes Verlustrisiko 48,81 USDT, Einstiegsgebühr 0,38 USDT.
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 21:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80700000, Hyperliquid-Kurs 1,80230000 USDT. Stop 1,87407143 USDT aus 3 × ATR (0,02235714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 23:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **AR (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 21:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 1,80700000, Hyperliquid-Kurs 1,80230000 USDT. Stop 1,94114286 USDT aus 3 × ATR (0,02235714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 23:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,80500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-16 (UTC).

Die Auswahl für 2026-12-17 (UTC) läuft. 2 von 10 Konten bereits bestätigt.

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
