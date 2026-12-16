# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 12:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’426,46 USDT wert (-5,74 %, Kursstand 16.12.2026 12:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’287,51 USDT | 2,88 % | 8,61 Pp. | 320 | 346,07 USDT | 1,03× |
| a | normal | 8’864,08 USDT | -11,36 % | -5,62 Pp. | 228 | 344,74 USDT | -3,07× |
| a | aggressiv | 8’545,09 USDT | -14,55 % | -8,81 Pp. | 105 | 335,72 USDT | -4,47× |
| b | vorsichtig | 9’820,79 USDT | -1,79 % | 3,94 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’721,86 USDT | -2,78 % | 2,95 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’443,14 USDT | -5,57 % | 0,17 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’973,67 USDT | -0,26 % | 9,06 Pp. | 399 | 293,11 USDT | 0,50× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’579,83 USDT | -4,20 % | 5,12 Pp. | 236 | 216,03 USDT | -1,89× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’334,73 USDT | -6,65 % | 2,67 Pp. | 120 | 227,27 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’118,47 USDT | 1,18 % | 10,51 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’254,95 USDT | 2,55 % | 11,88 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’658,01 USDT | 6,58 % | 15,91 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’371,06000000 USDT (16.12.2026 12:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,73580000 USDT (16.12.2026 12:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,53700000 USDT (16.12.2026 12:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00231300 USDT (16.12.2026 12:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04141000 USDT (16.12.2026 12:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,11950000 USDT (16.12.2026 12:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09810000 USDT (16.12.2026 12:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 262,34485766. Letzter Kurs 1,79000000 USDT (16.12.2026 12:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00193057 USDT, Menge 275,85381429. Letzter Kurs 0,00186100 USDT (16.12.2026 12:16 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:36 UTC, Stop 5,82192857 USDT, Menge 0,58729881. Letzter Kurs 5,57800000 USDT (16.12.2026 12:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 13’048,20799761. Letzter Kurs 0,06870000 USDT (16.12.2026 12:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,30489286 USDT, Menge 1’488,40856267. Letzter Kurs 0,31560000 USDT (16.12.2026 12:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:16 UTC, Stop 0,01277357 USDT, Menge 400,79920401. Letzter Kurs 0,01224000 USDT (16.12.2026 12:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 16.12.2026 12:16 UTC, Stop 0,93121429 USDT, Menge 0,00000000. Letzter Kurs 0,90100000 USDT (16.12.2026 12:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’371,06000000 USDT (16.12.2026 12:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,73580000 USDT (16.12.2026 12:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,53700000 USDT (16.12.2026 12:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00231300 USDT (16.12.2026 12:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04141000 USDT (16.12.2026 12:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,11950000 USDT (16.12.2026 12:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09810000 USDT (16.12.2026 12:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,85950000 USDT, Menge 194,36723783. Letzter Kurs 1,79000000 USDT (16.12.2026 12:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00193057 USDT, Menge 1’767,63411134. Letzter Kurs 0,00186100 USDT (16.12.2026 12:16 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:36 UTC, Stop 5,82192857 USDT, Menge 0,59115281. Letzter Kurs 5,57800000 USDT (16.12.2026 12:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 22’946,84580450. Letzter Kurs 0,06870000 USDT (16.12.2026 12:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 12:06 UTC, Stop 0,30489286 USDT, Menge 45,70956907. Letzter Kurs 0,31560000 USDT (16.12.2026 12:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 16.12.2026 12:16 UTC, Stop 0,01277357 USDT, Menge 522,01970418. Letzter Kurs 0,01224000 USDT (16.12.2026 12:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’371,06000000 USDT (16.12.2026 12:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,73580000 USDT (16.12.2026 12:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04141000 USDT (16.12.2026 12:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,11950000 USDT (16.12.2026 12:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09810000 USDT (16.12.2026 12:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07163571 USDT, Menge 762,22205843. Letzter Kurs 0,06870000 USDT (16.12.2026 12:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’015,79000000 USDT (16.12.2026 12:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’015,79000000 USDT (16.12.2026 12:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’015,79000000 USDT (16.12.2026 12:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’371,06000000 USDT (16.12.2026 12:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,73580000 USDT (16.12.2026 12:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09920000 USDT (16.12.2026 12:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,53700000 USDT (16.12.2026 12:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,72000000 USDT (16.12.2026 12:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00231300 USDT (16.12.2026 12:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04141000 USDT (16.12.2026 12:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,11950000 USDT (16.12.2026 12:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09810000 USDT (16.12.2026 12:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 392,29564538. Letzter Kurs 1,79000000 USDT (16.12.2026 12:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00199614 USDT, Menge 180’339,65870170. Letzter Kurs 0,00186100 USDT (16.12.2026 12:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 8’285,76408360. Letzter Kurs 0,06870000 USDT (16.12.2026 12:16 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:51 UTC, Stop 0,06655714 USDT, Menge 0,00000000. Letzter Kurs 0,06110000 USDT (16.12.2026 12:16 UTC).
- **CFX (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 11:56 UTC, Stop 0,03764286 USDT, Menge 5’509,88187991. Letzter Kurs 0,03165000 USDT (16.12.2026 12:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,29368571 USDT, Menge 2’166,65088567. Letzter Kurs 0,31560000 USDT (16.12.2026 12:16 UTC).
- **ALGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,08270000 USDT, Menge 4’423,50909952. Letzter Kurs 0,09360000 USDT (16.12.2026 12:16 UTC).
- **APE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,05497143 USDT, Menge 7’586,37024669. Letzter Kurs 0,04830000 USDT (16.12.2026 12:16 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:06 UTC, Stop 0,01413714 USDT, Menge 9’574,96929303. Letzter Kurs 0,01633000 USDT (16.12.2026 12:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 7’949,74899175. Letzter Kurs 0,06670000 USDT (16.12.2026 12:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:16 UTC, Stop 0,01330714 USDT, Menge 45’641,28694305. Letzter Kurs 0,01224000 USDT (16.12.2026 12:16 UTC).
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 12:16 UTC, Stop 0,96142857 USDT, Menge 138,29544357. Letzter Kurs 0,90100000 USDT (16.12.2026 12:16 UTC).
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 12:16 UTC, Stop 0,05295714 USDT, Menge 0,00000000. Letzter Kurs 0,06002000 USDT (16.12.2026 12:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’371,06000000 USDT (16.12.2026 12:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,73580000 USDT (16.12.2026 12:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09920000 USDT (16.12.2026 12:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,53700000 USDT (16.12.2026 12:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,72000000 USDT (16.12.2026 12:16 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00231300 USDT (16.12.2026 12:16 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04141000 USDT (16.12.2026 12:16 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,11950000 USDT (16.12.2026 12:16 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09810000 USDT (16.12.2026 12:16 UTC).
- **AR (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:06 UTC, Stop 1,92100000 USDT, Menge 186,48629407. Letzter Kurs 1,79000000 USDT (16.12.2026 12:16 UTC).
- **ANIME (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:21 UTC, Stop 0,00199614 USDT, Menge 503,95910123. Letzter Kurs 0,00186100 USDT (16.12.2026 12:16 UTC).
- **AVAX (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:36 UTC, Stop 6,00685714 USDT, Menge 0,33159053. Letzter Kurs 5,57800000 USDT (16.12.2026 12:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 12’126,03595605. Letzter Kurs 0,06870000 USDT (16.12.2026 12:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:06 UTC, Stop 0,29368571 USDT, Menge 50,92589614. Letzter Kurs 0,31560000 USDT (16.12.2026 12:16 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 12:11 UTC, Stop 0,06288571 USDT, Menge 53,85898118. Letzter Kurs 0,06670000 USDT (16.12.2026 12:16 UTC).
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 16.12.2026 12:16 UTC, Stop 0,01330714 USDT, Menge 550,50515430. Letzter Kurs 0,01224000 USDT (16.12.2026 12:16 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’371,06000000 USDT (16.12.2026 12:16 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,73580000 USDT (16.12.2026 12:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09920000 USDT (16.12.2026 12:16 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,53700000 USDT (16.12.2026 12:16 UTC).
- **0G (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 16.12.2026 11:46 UTC, Stop 0,07457143 USDT, Menge 24,03345229. Letzter Kurs 0,06870000 USDT (16.12.2026 12:16 UTC).
- **AERO (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 16.12.2026 12:06 UTC, Stop 0,29368571 USDT, Menge 0,00000000. Letzter Kurs 0,31560000 USDT (16.12.2026 12:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’015,79000000 USDT (16.12.2026 12:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,72000000 USDT (16.12.2026 12:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’015,79000000 USDT (16.12.2026 12:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,72000000 USDT (16.12.2026 12:16 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’015,79000000 USDT (16.12.2026 12:16 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,72000000 USDT (16.12.2026 12:16 UTC).

## Letzte 15 Trades

- **AAVE (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 83,50285714 USDT aus 3 × ATR (1,00571429), Menge 0,05749917, Einsatz 4,97 USDT, geplantes Verlustrisiko 0,18 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 85,49000000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,06 USDT, nach Gebühren -0,07 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 83,50285714 USDT aus 3 × ATR (1,00571429), Menge 0,07488961, Einsatz 6,48 USDT, geplantes Verlustrisiko 0,24 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 12:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 85,49000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,08 USDT, nach Gebühren -0,09 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 80,48571429 USDT aus 3 × ATR (1,00571429), Menge 8,01151461, Einsatz 693,16 USDT, geplantes Verlustrisiko 49,68 USDT, Einstiegsgebühr 0,69 USDT.
  - Ausstieg 16.12.2026 12:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 85,49000000 USDT, Gebühr 0,68 USDT, Ergebnis vor Gebühren -8,25 USDT, nach Gebühren -9,63 USDT.
- **AAVE (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 08:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 86,52000000, Hyperliquid-Kurs 86,47150000 USDT. Stop 80,48571429 USDT aus 3 × ATR (1,00571429), Menge 0,08099819, Einsatz 7,01 USDT, geplantes Verlustrisiko 0,50 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 16.12.2026 12:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 85,49000000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren -0,08 USDT, nach Gebühren -0,10 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01224000, Hyperliquid-Kurs 0,01222900 USDT. Stop 0,01277357 USDT aus 3 × ATR (0,00017786), Menge 400,79920401, Einsatz 4,91 USDT, geplantes Verlustrisiko 0,22 USDT, Einstiegsgebühr 0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90100000, Hyperliquid-Kurs 0,90050000 USDT. Stop 0,93121429 USDT aus 3 × ATR (0,01007143), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01224000, Hyperliquid-Kurs 0,01222900 USDT. Stop 0,01277357 USDT aus 3 × ATR (0,00017786), Menge 522,01970418, Einsatz 6,39 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,01 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01224000, Hyperliquid-Kurs 0,01222900 USDT. Stop 0,01330714 USDT aus 3 × ATR (0,00017786), Menge 45’641,28694305, Einsatz 558,65 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,56 USDT.
- **ATOM (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90100000, Hyperliquid-Kurs 0,90050000 USDT. Stop 0,96142857 USDT aus 3 × ATR (0,01007143), Menge 138,29544357, Einsatz 124,60 USDT, geplantes Verlustrisiko 8,61 USDT, Einstiegsgebühr 0,12 USDT.
- **FARTCOIN (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,06002000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,05295714 USDT aus 3 × ATR (0,00117714), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **2Z (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 16.12.2026 12:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,01224000, Hyperliquid-Kurs 0,01222900 USDT. Stop 0,01330714 USDT aus 3 × ATR (0,00017786), Menge 550,50515430, Einsatz 6,74 USDT, geplantes Verlustrisiko 0,60 USDT, Einstiegsgebühr 0,01 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90500000, Hyperliquid-Kurs 0,90420000 USDT. Stop 0,84457143 USDT aus 3 × ATR (0,01007143), Menge 587,80379669, Einsatz 531,96 USDT, geplantes Verlustrisiko 36,55 USDT, Einstiegsgebühr 0,53 USDT.
  - Ausstieg 16.12.2026 12:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,90500000 USDT, Gebühr 0,53 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -1,06 USDT.
- **JUP (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,18110000, Hyperliquid-Kurs 0,18096000 USDT. Stop 0,16661429 USDT aus 3 × ATR (0,00241429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,18100000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,00 USDT.
- **ATOM (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 12:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,90500000, Hyperliquid-Kurs 0,90420000 USDT. Stop 0,84457143 USDT aus 3 × ATR (0,01007143), Menge 4,74147536, Einsatz 4,29 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,00 USDT.
  - Ausstieg 16.12.2026 12:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,90500000 USDT, Gebühr 0,00 USDT, Ergebnis vor Gebühren 0,00 USDT, nach Gebühren -0,01 USDT.
- **ACE (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 12:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06670000, Hyperliquid-Kurs 0,06650000 USDT. Stop 0,06288571 USDT aus 3 × ATR (0,00063571), Menge 7’949,74899175, Einsatz 530,25 USDT, geplantes Verlustrisiko 31,35 USDT, Einstiegsgebühr 0,53 USDT.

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
