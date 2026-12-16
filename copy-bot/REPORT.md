# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 02:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’577,01 USDT wert (-4,23 %, Kursstand 16.12.2026 02:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’234,60 USDT | 2,35 % | 6,58 Pp. | 229 | 307,41 USDT | 1,27× |
| a | normal | 8’822,73 USDT | -11,77 % | -7,54 Pp. | 151 | 313,47 USDT | -3,25× |
| a | aggressiv | 8’437,66 USDT | -15,62 % | -11,39 Pp. | 98 | 334,98 USDT | -4,48× |
| b | vorsichtig | 9’799,00 USDT | -2,01 % | 2,22 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’678,74 USDT | -3,21 % | 1,02 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’359,43 USDT | -6,41 % | -2,18 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’049,78 USDT | 0,50 % | 8,38 Pp. | 219 | 182,41 USDT | 0,95× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’587,62 USDT | -4,12 % | 3,75 Pp. | 156 | 195,18 USDT | -1,95× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’297,57 USDT | -7,02 % | 0,85 Pp. | 111 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’121,91 USDT | 1,22 % | 9,10 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’262,37 USDT | 2,62 % | 10,50 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’677,04 USDT | 6,77 % | 14,65 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’391,40000000 USDT (16.12.2026 02:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74440000 USDT (16.12.2026 02:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54500000 USDT (16.12.2026 02:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00234700 USDT (16.12.2026 02:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04308000 USDT (16.12.2026 02:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12060000 USDT (16.12.2026 02:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09890000 USDT (16.12.2026 02:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 505,14787330. Letzter Kurs 1,82600000 USDT (16.12.2026 02:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 6’948,45359479. Letzter Kurs 0,09940000 USDT (16.12.2026 02:36 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01158571 USDT, Menge 13’709,48879777. Letzter Kurs 0,01119000 USDT (16.12.2026 02:36 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 286,44358255. Letzter Kurs 0,01233000 USDT (16.12.2026 02:36 UTC).
- **ETHFI (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,36626429 USDT, Menge 0,00000000. Letzter Kurs 0,35100000 USDT (16.12.2026 02:36 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:21 UTC, Stop 0,01571214 USDT, Menge 0,00000000. Letzter Kurs 0,01701000 USDT (16.12.2026 02:36 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06680000 USDT (16.12.2026 02:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00196629 USDT, Menge 5’564,88808998. Letzter Kurs 0,00191000 USDT (16.12.2026 02:36 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 1’720,31027756. Letzter Kurs 0,07040000 USDT (16.12.2026 02:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’391,40000000 USDT (16.12.2026 02:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74440000 USDT (16.12.2026 02:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54500000 USDT (16.12.2026 02:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00234700 USDT (16.12.2026 02:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04308000 USDT (16.12.2026 02:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12060000 USDT (16.12.2026 02:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09890000 USDT (16.12.2026 02:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,87478571 USDT, Menge 162,50599107. Letzter Kurs 1,82600000 USDT (16.12.2026 02:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 11’975,91296924. Letzter Kurs 0,09940000 USDT (16.12.2026 02:36 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01158571 USDT, Menge 24’684,62388051. Letzter Kurs 0,01119000 USDT (16.12.2026 02:36 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01181857 USDT, Menge 427,37602266. Letzter Kurs 0,01233000 USDT (16.12.2026 02:36 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06680000 USDT (16.12.2026 02:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00196629 USDT, Menge 5’137,18615563. Letzter Kurs 0,00191000 USDT (16.12.2026 02:36 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07408571 USDT, Menge 3’238,52644980. Letzter Kurs 0,07040000 USDT (16.12.2026 02:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’391,40000000 USDT (16.12.2026 02:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74440000 USDT (16.12.2026 02:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04308000 USDT (16.12.2026 02:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12060000 USDT (16.12.2026 02:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09890000 USDT (16.12.2026 02:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 01:51 UTC, Stop 0,10610000 USDT, Menge 546,44681617. Letzter Kurs 0,09940000 USDT (16.12.2026 02:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’718,75000000 USDT (16.12.2026 02:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’718,75000000 USDT (16.12.2026 02:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’718,75000000 USDT (16.12.2026 02:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’391,40000000 USDT (16.12.2026 02:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74440000 USDT (16.12.2026 02:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09590000 USDT (16.12.2026 02:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54500000 USDT (16.12.2026 02:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 62,10000000 USDT (16.12.2026 02:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00234700 USDT (16.12.2026 02:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04308000 USDT (16.12.2026 02:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12060000 USDT (16.12.2026 02:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09890000 USDT (16.12.2026 02:36 UTC).
- **FARTCOIN (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:31 UTC, Stop 0,06758143 USDT, Menge 5’604,81003770. Letzter Kurs 0,05973000 USDT (16.12.2026 02:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 344,31222440. Letzter Kurs 1,82600000 USDT (16.12.2026 02:36 UTC).
- **ETC (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 00:51 UTC, Stop 4,86142857 USDT, Menge 25,42873815. Letzter Kurs 4,61000000 USDT (16.12.2026 02:36 UTC).
- **BLUR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 01:11 UTC, Stop 0,00259429 USDT, Menge 168’203,82630856. Letzter Kurs 0,00288000 USDT (16.12.2026 02:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 3’459,78972848. Letzter Kurs 0,09940000 USDT (16.12.2026 02:36 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01203143 USDT, Menge 55’050,68734302. Letzter Kurs 0,01119000 USDT (16.12.2026 02:36 UTC).
- **CRV (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:06 UTC, Stop 0,13572857 USDT, Menge 4’064,01775672. Letzter Kurs 0,12360000 USDT (16.12.2026 02:36 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 27’067,37669891. Letzter Kurs 0,01233000 USDT (16.12.2026 02:36 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:21 UTC, Stop 0,01442429 USDT, Menge 8’659,92626423. Letzter Kurs 0,01701000 USDT (16.12.2026 02:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00203657 USDT, Menge 183’221,72927687. Letzter Kurs 0,00191000 USDT (16.12.2026 02:36 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 6’682,99037937. Letzter Kurs 0,07040000 USDT (16.12.2026 02:36 UTC).
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 02:36 UTC, Stop 24,75571429 USDT, Menge 16,05132456. Letzter Kurs 27,04000000 USDT (16.12.2026 02:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’391,40000000 USDT (16.12.2026 02:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74440000 USDT (16.12.2026 02:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09590000 USDT (16.12.2026 02:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54500000 USDT (16.12.2026 02:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 62,10000000 USDT (16.12.2026 02:36 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00234700 USDT (16.12.2026 02:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04308000 USDT (16.12.2026 02:36 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12060000 USDT (16.12.2026 02:36 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09890000 USDT (16.12.2026 02:36 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 00:51 UTC, Stop 1,94657143 USDT, Menge 177,99335155. Letzter Kurs 1,82600000 USDT (16.12.2026 02:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 01:51 UTC, Stop 0,11330000 USDT, Menge 6’595,24580893. Letzter Kurs 0,09940000 USDT (16.12.2026 02:36 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:06 UTC, Stop 0,01203143 USDT, Menge 13’478,04101813. Letzter Kurs 0,01119000 USDT (16.12.2026 02:36 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:16 UTC, Stop 0,01131714 USDT, Menge 363,43648045. Letzter Kurs 0,01233000 USDT (16.12.2026 02:36 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06680000 USDT (16.12.2026 02:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00203657 USDT, Menge 3’821,87329439. Letzter Kurs 0,00191000 USDT (16.12.2026 02:36 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 02:36 UTC, Stop 0,07777143 USDT, Menge 1’634,69054224. Letzter Kurs 0,07040000 USDT (16.12.2026 02:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’391,40000000 USDT (16.12.2026 02:36 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74440000 USDT (16.12.2026 02:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09590000 USDT (16.12.2026 02:36 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54500000 USDT (16.12.2026 02:36 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 02:31 UTC, Stop 0,00203657 USDT, Menge 119,19362124. Letzter Kurs 0,00191000 USDT (16.12.2026 02:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’718,75000000 USDT (16.12.2026 02:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 62,10000000 USDT (16.12.2026 02:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’718,75000000 USDT (16.12.2026 02:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 62,10000000 USDT (16.12.2026 02:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’718,75000000 USDT (16.12.2026 02:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 62,10000000 USDT (16.12.2026 02:36 UTC).

## Letzte 15 Trades

- **ADA (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11577857 USDT aus 3 × ATR (0,00160714), Menge 19,37731542, Einsatz 2,34 USDT, geplantes Verlustrisiko 0,10 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12060000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **CC (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07351300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07681043 USDT aus 3 × ATR (0,00109914), Menge 1’857,80235230, Einsatz 136,57 USDT, geplantes Verlustrisiko 6,25 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07408900 USDT, Gebühr 0,06 USDT, Ergebnis vor Gebühren -1,07 USDT, nach Gebühren -1,19 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11577857 USDT aus 3 × ATR (0,00160714), Menge 28,64034847, Einsatz 3,45 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12060000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,01 USDT.
- **CC (Krypto, Hyperliquid), fallend · a/normal**
  - Einstieg 16.12.2026 02:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07351300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07681043 USDT aus 3 × ATR (0,00109914), Menge 3’319,74032761, Einsatz 244,04 USDT, geplantes Verlustrisiko 11,17 USDT, Einstiegsgebühr 0,11 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07408900 USDT, Gebühr 0,11 USDT, Ergebnis vor Gebühren -1,91 USDT, nach Gebühren -2,13 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11095714 USDT aus 3 × ATR (0,00160714), Menge 3’066,47612434, Einsatz 369,82 USDT, geplantes Verlustrisiko 30,28 USDT, Einstiegsgebühr 0,37 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12060000 USDT, Gebühr 0,37 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,74 USDT.
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07351300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,08010786 USDT aus 3 × ATR (0,00109914), Menge 7’561,48242766, Einsatz 555,87 USDT, geplantes Verlustrisiko 50,39 USDT, Einstiegsgebühr 0,25 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07408900 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -4,36 USDT, nach Gebühren -4,86 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04830000, Hyperliquid-Kurs 0,04800000 USDT. Stop 0,04230000 USDT aus 3 × ATR (0,00100000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04850000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **ADA (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 02:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,12060000, Hyperliquid-Kurs 0,12053500 USDT. Stop 0,11095714 USDT aus 3 × ATR (0,00160714), Menge 18,28988453, Einsatz 2,21 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,12060000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,00 USDT.
- **CC (Krypto, Hyperliquid), fallend · c/normal**
  - Einstieg 16.12.2026 02:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,07351300 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,08010786 USDT aus 3 × ATR (0,00109914), Menge 1’736,62860830, Einsatz 127,66 USDT, geplantes Verlustrisiko 11,57 USDT, Einstiegsgebühr 0,06 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,07408900 USDT, Gebühr 0,06 USDT, Ergebnis vor Gebühren -1,00 USDT, nach Gebühren -1,12 USDT.
- **APE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 02:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,04830000, Hyperliquid-Kurs 0,04800000 USDT. Stop 0,04230000 USDT aus 3 × ATR (0,00100000), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 02:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,04850000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren 0,00 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 02:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07040000, Hyperliquid-Kurs 0,07049300 USDT. Stop 0,07408571 USDT aus 3 × ATR (0,00122857), Menge 1’720,31027756, Einsatz 121,11 USDT, geplantes Verlustrisiko 6,59 USDT, Einstiegsgebühr 0,12 USDT.
- **0G (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 02:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07040000, Hyperliquid-Kurs 0,07049300 USDT. Stop 0,07408571 USDT aus 3 × ATR (0,00122857), Menge 3’238,52644980, Einsatz 227,99 USDT, geplantes Verlustrisiko 12,40 USDT, Einstiegsgebühr 0,23 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 02:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07040000, Hyperliquid-Kurs 0,07049300 USDT. Stop 0,07777143 USDT aus 3 × ATR (0,00122857), Menge 6’682,99037937, Einsatz 470,48 USDT, geplantes Verlustrisiko 50,25 USDT, Einstiegsgebühr 0,47 USDT.
- **DASH (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 02:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 27,04000000, Hyperliquid-Kurs 27,01650000 USDT. Stop 24,75571429 USDT aus 3 × ATR (0,38071429), Menge 16,05132456, Einsatz 434,03 USDT, geplantes Verlustrisiko 37,50 USDT, Einstiegsgebühr 0,43 USDT.
- **0G (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 02:36 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,07040000, Hyperliquid-Kurs 0,07049300 USDT. Stop 0,07777143 USDT aus 3 × ATR (0,00122857), Menge 1’634,69054224, Einsatz 115,08 USDT, geplantes Verlustrisiko 12,29 USDT, Einstiegsgebühr 0,12 USDT.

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
