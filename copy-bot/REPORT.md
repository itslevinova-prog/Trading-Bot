# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 16.12.2026 04:11 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’634,49 USDT wert (-3,66 %, Kursstand 16.12.2026 04:11 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 10’167,38 USDT | 1,67 % | 5,33 Pp. | 245 | 317,22 USDT | 1,19× |
| a | normal | 8’762,04 USDT | -12,38 % | -8,72 Pp. | 163 | 321,42 USDT | -3,20× |
| a | aggressiv | 8’384,87 USDT | -16,15 % | -12,50 Pp. | 100 | 335,19 USDT | -4,47× |
| b | vorsichtig | 9’790,68 USDT | -2,09 % | 1,56 Pp. | 13 | 41,15 USDT | -4,86× |
| b | normal | 9’662,27 USDT | -3,38 % | 0,28 Pp. | 13 | 64,61 USDT | -5,22× |
| b | aggressiv | 9’327,47 USDT | -6,73 % | -3,07 Pp. | 11 | 106,50 USDT | -6,55× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’963,63 USDT | -0,36 % | 6,96 Pp. | 249 | 209,01 USDT | 0,68× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’511,25 USDT | -4,89 % | 2,44 Pp. | 167 | 200,13 USDT | -1,94× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’235,38 USDT | -7,65 % | -0,32 Pp. | 112 | 227,26 USDT | -3,58× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’106,84 USDT | 1,07 % | 8,39 Pp. | 8 | 15,97 USDT | 9,69× |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’231,87 USDT | 2,32 % | 9,64 Pp. | 8 | 30,81 USDT | 10,73× |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’616,91 USDT | 6,17 % | 13,49 Pp. | 8 | 41,82 USDT | 20,22× |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ETH (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,23192734. Letzter Kurs 1’405,36000000 USDT (16.12.2026 04:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 2’077,28503571. Letzter Kurs 0,74640000 USDT (16.12.2026 04:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 1’908,23226797. Letzter Kurs 0,54500000 USDT (16.12.2026 04:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 398’510,63128578. Letzter Kurs 0,00233300 USDT (16.12.2026 04:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’172,20018371. Letzter Kurs 0,04472000 USDT (16.12.2026 04:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 13’044,62511696. Letzter Kurs 0,12180000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 8’227,21364771. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 21,11731438. Letzter Kurs 0,06730000 USDT (16.12.2026 04:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 3’851,09699160. Letzter Kurs 0,32730000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,09342857 USDT, Menge 4’741,72971555. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 0,37580144. Letzter Kurs 0,92800000 USDT (16.12.2026 04:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01189429 USDT, Menge 9’514,45373910. Letzter Kurs 0,01231000 USDT (16.12.2026 04:11 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:46 UTC, Stop 0,06732857 USDT, Menge 87,50206296. Letzter Kurs 0,07050000 USDT (16.12.2026 04:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 16.12.2026 03:51 UTC, Stop 13,40107143 USDT, Menge 0,28001880. Letzter Kurs 13,92600000 USDT (16.12.2026 04:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 16.12.2026 04:11 UTC, Stop 5,40128571 USDT, Menge 2,39266277. Letzter Kurs 5,59200000 USDT (16.12.2026 04:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 0,76274517. Letzter Kurs 1’405,36000000 USDT (16.12.2026 04:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 3’596,29532555. Letzter Kurs 0,74640000 USDT (16.12.2026 04:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,56692857 USDT, Menge 3’305,33457727. Letzter Kurs 0,54500000 USDT (16.12.2026 04:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00245307 USDT, Menge 127’919,00613848. Letzter Kurs 0,00233300 USDT (16.12.2026 04:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 13’978,53362590. Letzter Kurs 0,04472000 USDT (16.12.2026 04:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 40,30207650. Letzter Kurs 0,12180000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 860,71912676. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06476429 USDT, Menge 59,73789274. Letzter Kurs 0,06730000 USDT (16.12.2026 04:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 5’267,82240400. Letzter Kurs 0,32730000 USDT (16.12.2026 04:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 03:26 UTC, Stop 0,04377879 USDT, Menge 34,62390870. Letzter Kurs 0,04701700 USDT (16.12.2026 04:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:31 UTC, Stop 0,90164286 USDT, Menge 4,46062169. Letzter Kurs 0,92800000 USDT (16.12.2026 04:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01189429 USDT, Menge 18’609,43162824. Letzter Kurs 0,01231000 USDT (16.12.2026 04:11 UTC).
- **0G (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 03:46 UTC, Stop 0,06732857 USDT, Menge 48,13835226. Letzter Kurs 0,07050000 USDT (16.12.2026 04:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 16.12.2026 03:51 UTC, Stop 13,40107143 USDT, Menge 0,28541564. Letzter Kurs 13,92600000 USDT (16.12.2026 04:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 16.12.2026 04:11 UTC, Stop 5,40128571 USDT, Menge 1,69991351. Letzter Kurs 5,59200000 USDT (16.12.2026 04:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’520,81928571 USDT, Menge 1,79299828. Letzter Kurs 1’405,36000000 USDT (16.12.2026 04:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,77187143 USDT, Menge 6’780,30239830. Letzter Kurs 0,74640000 USDT (16.12.2026 04:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05386500 USDT, Menge 8’375,74624500. Letzter Kurs 0,04472000 USDT (16.12.2026 04:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12594286 USDT, Menge 11,05225528. Letzter Kurs 0,12180000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 15.12.2026 18:16 UTC, Stop 0,10597857 USDT, Menge 81,31249597. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 16.12.2026 03:11 UTC, Stop 0,31724286 USDT, Menge 163,05617035. Letzter Kurs 0,32730000 USDT (16.12.2026 04:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,03099539. Letzter Kurs 44’987,17000000 USDT (16.12.2026 04:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,06134678. Letzter Kurs 44’987,17000000 USDT (16.12.2026 04:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 15.12.2026 00:11 UTC, Stop 47’282,99714286 USDT, Menge 0,11907946. Letzter Kurs 44’987,17000000 USDT (16.12.2026 04:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 0,66483013. Letzter Kurs 1’405,36000000 USDT (16.12.2026 04:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’049,10466159. Letzter Kurs 0,74640000 USDT (16.12.2026 04:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 4’695,42283868. Letzter Kurs 0,09710000 USDT (16.12.2026 04:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 952,92000469. Letzter Kurs 0,54500000 USDT (16.12.2026 04:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 9,11796215. Letzter Kurs 63,27000000 USDT (16.12.2026 04:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 199’083,48217175. Letzter Kurs 0,00233300 USDT (16.12.2026 04:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 4’075,72659695. Letzter Kurs 0,04472000 USDT (16.12.2026 04:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 6’657,19098557. Letzter Kurs 0,12180000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 4’127,52308853. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **BIO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:01 UTC, Stop 0,01209143 USDT, Menge 0,00000000. Letzter Kurs 0,01133000 USDT (16.12.2026 04:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,30468571 USDT, Menge 1’939,54485935. Letzter Kurs 0,32730000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,08755714 USDT, Menge 4’185,99287070. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **CHIP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:11 UTC, Stop 0,01484857 USDT, Menge 20’350,99726364. Letzter Kurs 0,01708000 USDT (16.12.2026 04:11 UTC).
- **CASHCAT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:26 UTC, Stop 0,04106057 USDT, Menge 180,22028409. Letzter Kurs 0,04701700 USDT (16.12.2026 04:11 UTC).
- **ATOM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:31 UTC, Stop 0,87228571 USDT, Menge 824,86591191. Letzter Kurs 0,92800000 USDT (16.12.2026 04:11 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:36 UTC, Stop 0,11304286 USDT, Menge 3’791,76664477. Letzter Kurs 0,09900000 USDT (16.12.2026 04:11 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 03:36 UTC, Stop 0,00489286 USDT, Menge 23’272,68498273. Letzter Kurs 0,00441000 USDT (16.12.2026 04:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01141857 USDT, Menge 51’170,32215926. Letzter Kurs 0,01231000 USDT (16.12.2026 04:11 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:46 UTC, Stop 0,06385714 USDT, Menge 67,60556031. Letzter Kurs 0,07050000 USDT (16.12.2026 04:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 03:51 UTC, Stop 12,84264286 USDT, Menge 0,12320484. Letzter Kurs 13,92600000 USDT (16.12.2026 04:11 UTC).
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,06898571 USDT, Menge 9’375,05249075. Letzter Kurs 0,06390000 USDT (16.12.2026 04:11 UTC).
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:01 UTC, Stop 0,03977857 USDT, Menge 1’763,16282381. Letzter Kurs 0,04390000 USDT (16.12.2026 04:11 UTC).
- **FOGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:06 UTC, Stop 0,00097857 USDT, Menge 347’430,10451142. Letzter Kurs 0,00111000 USDT (16.12.2026 04:11 UTC).
- **LINEA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:06 UTC, Stop 0,00150243 USDT, Menge 190’598,77567998. Letzter Kurs 0,00167100 USDT (16.12.2026 04:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 16.12.2026 04:11 UTC, Stop 5,21057143 USDT, Menge 2,00459749. Letzter Kurs 5,59200000 USDT (16.12.2026 04:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 1,26258382. Letzter Kurs 1’405,36000000 USDT (16.12.2026 04:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 1’984,30466871. Letzter Kurs 0,74640000 USDT (16.12.2026 04:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 8’894,39495889. Letzter Kurs 0,09710000 USDT (16.12.2026 04:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’805,30373293. Letzter Kurs 0,54500000 USDT (16.12.2026 04:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 07:11 UTC, Stop 65,37142857 USDT, Menge 17,26894327. Letzter Kurs 63,27000000 USDT (16.12.2026 04:11 UTC).
- **PUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 11:16 UTC, Stop 0,00257714 USDT, Menge 376’179,61895756. Letzter Kurs 0,00233300 USDT (16.12.2026 04:11 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 12:46 UTC, Stop 0,05994000 USDT, Menge 7’636,47438714. Letzter Kurs 0,04472000 USDT (16.12.2026 04:11 UTC).
- **ADA (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 13:36 UTC, Stop 0,12958571 USDT, Menge 403,77384891. Letzter Kurs 0,12180000 USDT (16.12.2026 04:11 UTC).
- **ARB (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 15.12.2026 18:16 UTC, Stop 0,11195714 USDT, Menge 5’798,66880523. Letzter Kurs 0,09940000 USDT (16.12.2026 04:11 UTC).
- **ACE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 02:26 UTC, Stop 0,06272857 USDT, Menge 17,99340370. Letzter Kurs 0,06730000 USDT (16.12.2026 04:11 UTC).
- **APT (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:11 UTC, Stop 0,30468571 USDT, Menge 3’346,86111059. Letzter Kurs 0,32730000 USDT (16.12.2026 04:11 UTC).
- **2Z (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:41 UTC, Stop 0,01141857 USDT, Menge 8’814,81469469. Letzter Kurs 0,01231000 USDT (16.12.2026 04:11 UTC).
- **0G (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 03:46 UTC, Stop 0,06385714 USDT, Menge 60,19101811. Letzter Kurs 0,07050000 USDT (16.12.2026 04:11 UTC).
- **BSV (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 16.12.2026 03:51 UTC, Stop 12,84264286 USDT, Menge 0,26349367. Letzter Kurs 13,92600000 USDT (16.12.2026 04:11 UTC).
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 16.12.2026 04:11 UTC, Stop 5,21057143 USDT, Menge 1,80368131. Letzter Kurs 5,59200000 USDT (16.12.2026 04:11 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 14.12.2026 08:16 UTC, Stop 1’556,65857143 USDT, Menge 2,42382170. Letzter Kurs 1’405,36000000 USDT (16.12.2026 04:11 UTC).
- **XRP (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 01:16 UTC, Stop 0,79514286 USDT, Menge 3’835,91873672. Letzter Kurs 0,74640000 USDT (16.12.2026 04:11 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 03:31 UTC, Stop 0,11044286 USDT, Menge 17’234,09362474. Letzter Kurs 0,09710000 USDT (16.12.2026 04:11 UTC).
- **DOT (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 15.12.2026 04:01 UTC, Stop 0,59285714 USDT, Menge 1’473,78156017. Letzter Kurs 0,54500000 USDT (16.12.2026 04:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,01620805. Letzter Kurs 44’987,17000000 USDT (16.12.2026 04:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 9,15794896. Letzter Kurs 63,27000000 USDT (16.12.2026 04:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,03240045. Letzter Kurs 44’987,17000000 USDT (16.12.2026 04:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 15.12.2026 07:06 UTC, Stop 65,46142857 USDT, Menge 18,63827703. Letzter Kurs 63,27000000 USDT (16.12.2026 04:11 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 00:16 UTC, Stop 48’591,70428571 USDT, Menge 0,05976398. Letzter Kurs 44’987,17000000 USDT (16.12.2026 04:11 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 15.12.2026 08:51 UTC, Stop 65,58857143 USDT, Menge 37,67904191. Letzter Kurs 63,27000000 USDT (16.12.2026 04:11 UTC).

## Letzte 15 Trades

- **AVAX (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 04:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,59200000, Hyperliquid-Kurs 5,58850000 USDT. Stop 5,40128571 USDT aus 3 × ATR (0,06357143), Menge 2,39266277, Einsatz 13,38 USDT, geplantes Verlustrisiko 0,48 USDT, Einstiegsgebühr 0,01 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 16.12.2026 04:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,59200000, Hyperliquid-Kurs 5,58850000 USDT. Stop 5,40128571 USDT aus 3 × ATR (0,06357143), Menge 1,69991351, Einsatz 9,51 USDT, geplantes Verlustrisiko 0,34 USDT, Einstiegsgebühr 0,01 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 04:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,59200000, Hyperliquid-Kurs 5,58850000 USDT. Stop 5,21057143 USDT aus 3 × ATR (0,06357143), Menge 2,00459749, Einsatz 11,21 USDT, geplantes Verlustrisiko 0,79 USDT, Einstiegsgebühr 0,01 USDT.
- **AVAX (Krypto, Binance-Kurs), steigend · c/normal**
  - Einstieg 16.12.2026 04:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,59200000, Hyperliquid-Kurs 5,58850000 USDT. Stop 5,21057143 USDT aus 3 × ATR (0,06357143), Menge 1,80368131, Einsatz 10,09 USDT, geplantes Verlustrisiko 0,71 USDT, Einstiegsgebühr 0,01 USDT.
- **AVAX (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 03:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 5,58200000, Hyperliquid-Kurs 5,57560000 USDT. Stop 5,96985714 USDT aus 3 × ATR (0,06464286), Menge 125,02377414, Einsatz 697,88 USDT, geplantes Verlustrisiko 49,94 USDT, Einstiegsgebühr 0,70 USDT.
  - Ausstieg 16.12.2026 04:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 5,60400000 USDT, Gebühr 0,70 USDT, Ergebnis vor Gebühren -2,75 USDT, nach Gebühren -4,15 USDT.
- **FOGO (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 04:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00112000, Hyperliquid-Kurs 0,00111400 USDT. Stop 0,00097857 USDT aus 3 × ATR (0,00002357), Menge 347’430,10451142, Einsatz 389,12 USDT, geplantes Verlustrisiko 49,87 USDT, Einstiegsgebühr 0,39 USDT.
- **LINEA (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 04:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00167000, Hyperliquid-Kurs 0,00167100 USDT. Stop 0,00150243 USDT aus 3 × ATR (0,00002793), Menge 190’598,77567998, Einsatz 318,30 USDT, geplantes Verlustrisiko 32,54 USDT, Einstiegsgebühr 0,32 USDT.
- **FOGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 03:31 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00111000, Hyperliquid-Kurs 0,00111400 USDT. Stop 0,00125571 USDT aus 3 × ATR (0,00002429), Menge 207’901,68243369, Einsatz 230,77 USDT, geplantes Verlustrisiko 30,79 USDT, Einstiegsgebühr 0,23 USDT.
  - Ausstieg 16.12.2026 04:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00111000 USDT, Gebühr 0,23 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,46 USDT.
- **BLUR (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 03:41 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,00293000, Hyperliquid-Kurs 0,00292400 USDT. Stop 0,00322143 USDT aus 3 × ATR (0,00004857), Menge 158’199,26232879, Einsatz 463,52 USDT, geplantes Verlustrisiko 47,08 USDT, Einstiegsgebühr 0,46 USDT.
  - Ausstieg 16.12.2026 04:01 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00294000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren -1,58 USDT, nach Gebühren -2,51 USDT.
- **BERA (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 16.12.2026 04:01 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Binance-Kurs 0,06380000, Hyperliquid-Kurs 0,06366000 USDT. Stop 0,06898571 USDT aus 3 × ATR (0,00086429), Menge 9’375,05249075, Einsatz 598,13 USDT, geplantes Verlustrisiko 49,86 USDT, Einstiegsgebühr 0,60 USDT.
- **MELANIA (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 04:01 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 0,04406000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,03977857 USDT aus 3 × ATR (0,00071357), Menge 1’763,16282381, Einsatz 77,68 USDT, geplantes Verlustrisiko 7,62 USDT, Einstiegsgebühr 0,03 USDT.
- **BSV (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 16.12.2026 03:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,95950000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 13,40107143 USDT aus 3 × ATR (0,18614286), Menge 0,28001880, Einsatz 3,91 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
- **BSV (Krypto, Hyperliquid), steigend · a/normal**
  - Einstieg 16.12.2026 03:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,95950000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 13,40107143 USDT aus 3 × ATR (0,18614286), Menge 0,28541564, Einsatz 3,98 USDT, geplantes Verlustrisiko 0,16 USDT, Einstiegsgebühr 0,00 USDT.
- **BSV (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 16.12.2026 03:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,95950000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 12,84264286 USDT aus 3 × ATR (0,18614286), Menge 0,12320484, Einsatz 1,72 USDT, geplantes Verlustrisiko 0,14 USDT, Einstiegsgebühr 0,00 USDT.
- **BSV (Krypto, Hyperliquid), steigend · c/normal**
  - Einstieg 16.12.2026 03:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x701919…bd36`). Beim Folgecheck: Hyperliquid-Kurs 13,95950000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 12,84264286 USDT aus 3 × ATR (0,18614286), Menge 0,26349367, Einsatz 3,68 USDT, geplantes Verlustrisiko 0,30 USDT, Einstiegsgebühr 0,00 USDT.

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
