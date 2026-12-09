# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 15:16 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’817,57 USDT wert (8,18 %, Kursstand 09.12.2026 15:16 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’964,06 USDT | -0,36 % | -8,54 Pp. | 72 | 128,21 USDT | -0,02× |
| a | normal | 9’609,22 USDT | -3,91 % | -12,08 Pp. | 38 | 134,62 USDT | -1,95× |
| a | aggressiv | 9’595,16 USDT | -4,05 % | -12,22 Pp. | 26 | 157,65 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -8,39 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -8,61 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -8,92 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’885,73 USDT | -1,14 % | -5,20 Pp. | 9 | 22,07 USDT | -9,42× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’831,71 USDT | -1,68 % | -5,74 Pp. | 9 | 30,37 USDT | -7,87× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’782,97 USDT | -2,17 % | -6,22 Pp. | 2 | 27,17 USDT | -12,33× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’966,11 USDT | -0,34 % | -4,39 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’932,22 USDT | -0,68 % | -4,73 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’864,44 USDT | -1,36 % | -5,41 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 07.12.2026 17:56 UTC, Stop 43,11142857 USDT, Menge 17,87262698. Letzter Kurs 51,62800000 USDT (09.12.2026 15:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,29000000 USDT (09.12.2026 15:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,24500000 USDT (09.12.2026 15:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10540000 USDT (09.12.2026 15:16 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,67500000 USDT (09.12.2026 15:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 251,65000000 USDT (09.12.2026 15:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,52000000 USDT (09.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 96,46550000 USDT (09.12.2026 15:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 462,81000000 USDT (09.12.2026 15:16 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 574,72500000 USDT (09.12.2026 15:16 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16790000 USDT (09.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,77350000 USDT (09.12.2026 15:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 90,42100000 USDT (09.12.2026 15:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 32,73321429 USDT, Menge 11,88132727. Letzter Kurs 35,13750000 USDT (09.12.2026 15:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,29000000 USDT (09.12.2026 15:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,24500000 USDT (09.12.2026 15:16 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10540000 USDT (09.12.2026 15:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 251,65000000 USDT (09.12.2026 15:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,52000000 USDT (09.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 96,46550000 USDT (09.12.2026 15:16 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16790000 USDT (09.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,77350000 USDT (09.12.2026 15:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 32,73321429 USDT, Menge 0,54774751. Letzter Kurs 35,13750000 USDT (09.12.2026 15:16 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,29000000 USDT (09.12.2026 15:16 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16790000 USDT (09.12.2026 15:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 132,24500000 USDT (09.12.2026 15:16 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,39435000 USDT (09.12.2026 15:16 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 251,65000000 USDT (09.12.2026 15:16 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,52000000 USDT (09.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 96,46550000 USDT (09.12.2026 15:16 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 462,81000000 USDT (09.12.2026 15:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 432,15500000 USDT (09.12.2026 15:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 51,62800000 USDT (09.12.2026 15:16 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 574,72500000 USDT (09.12.2026 15:16 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16790000 USDT (09.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,77350000 USDT (09.12.2026 15:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 90,42100000 USDT (09.12.2026 15:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 7,79257143 USDT, Menge 68,98844535. Letzter Kurs 7,12040000 USDT (09.12.2026 15:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 30,32892857 USDT, Menge 10,15620567. Letzter Kurs 35,13750000 USDT (09.12.2026 15:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 264,64500000 USDT (09.12.2026 15:16 UTC).
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 19,50764286 USDT, Menge 16,40240838. Letzter Kurs 16,52650000 USDT (09.12.2026 15:16 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 132,24500000 USDT (09.12.2026 15:16 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 96,46550000 USDT (09.12.2026 15:16 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 432,15500000 USDT (09.12.2026 15:16 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 51,62800000 USDT (09.12.2026 15:16 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 574,72500000 USDT (09.12.2026 15:16 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16790000 USDT (09.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,77350000 USDT (09.12.2026 15:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 90,42100000 USDT (09.12.2026 15:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 7,79257143 USDT, Menge 137,32911497. Letzter Kurs 7,12040000 USDT (09.12.2026 15:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 30,32892857 USDT, Menge 20,20299524. Letzter Kurs 35,13750000 USDT (09.12.2026 15:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 264,64500000 USDT (09.12.2026 15:16 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16790000 USDT (09.12.2026 15:16 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,77350000 USDT (09.12.2026 15:16 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 90,42100000 USDT (09.12.2026 15:16 UTC).
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 7,79257143 USDT, Menge 272,55225068. Letzter Kurs 7,12040000 USDT (09.12.2026 15:16 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 30,32892857 USDT, Menge 40,20324143. Letzter Kurs 35,13750000 USDT (09.12.2026 15:16 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 264,64500000 USDT (09.12.2026 15:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,79100000 USDT (09.12.2026 15:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,79100000 USDT (09.12.2026 15:16 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,79100000 USDT (09.12.2026 15:16 UTC).

## Letzte 15 Trades

- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 14:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 345,43357143 USDT aus 3 × ATR (5,87714286), Menge 1,10010270, Einsatz 399,41 USDT, geplantes Verlustrisiko 20,10 USDT, Einstiegsgebühr 0,36 USDT.
  - Ausstieg 09.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 363,65000000 USDT, Gebühr 0,36 USDT, Ergebnis vor Gebühren 0,64 USDT, nach Gebühren -0,08 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 14:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 327,80214286 USDT aus 3 × ATR (5,87714286), Menge 1,38394536, Einsatz 502,46 USDT, geplantes Verlustrisiko 49,66 USDT, Einstiegsgebühr 0,45 USDT.
  - Ausstieg 09.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 363,65000000 USDT, Gebühr 0,45 USDT, Ergebnis vor Gebühren 0,81 USDT, nach Gebühren -0,10 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 14:36 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,06500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 327,80214286 USDT aus 3 × ATR (5,87714286), Menge 2,75172698, Einsatz 999,06 USDT, geplantes Verlustrisiko 98,74 USDT, Einstiegsgebühr 0,90 USDT.
  - Ausstieg 09.12.2026 15:16 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 363,65000000 USDT, Gebühr 0,90 USDT, Ergebnis vor Gebühren 1,61 USDT, nach Gebühren -0,19 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,73321429 USDT aus 3 × ATR (0,80142857), Menge 11,88132727, Einsatz 417,48 USDT, geplantes Verlustrisiko 29,29 USDT, Einstiegsgebühr 0,38 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 32,73321429 USDT aus 3 × ATR (0,80142857), Menge 0,54774751, Einsatz 19,25 USDT, geplantes Verlustrisiko 1,35 USDT, Einstiegsgebühr 0,02 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 30,32892857 USDT aus 3 × ATR (0,80142857), Menge 10,15620567, Einsatz 356,86 USDT, geplantes Verlustrisiko 49,44 USDT, Einstiegsgebühr 0,32 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 264,64500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 279,76500000 USDT aus 3 × ATR (2,52000000), Menge 3,16679911, Einsatz 838,08 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 0,75 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 16,52650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 19,50764286 USDT aus 3 × ATR (0,49685714), Menge 16,40240838, Einsatz 271,07 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 0,24 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 30,32892857 USDT aus 3 × ATR (0,80142857), Menge 20,20299524, Einsatz 709,88 USDT, geplantes Verlustrisiko 98,34 USDT, Einstiegsgebühr 0,64 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 264,64500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 279,76500000 USDT aus 3 × ATR (2,52000000), Menge 6,07192134, Einsatz 1’606,90 USDT, geplantes Verlustrisiko 94,78 USDT, Einstiegsgebühr 1,45 USDT.
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 35,13750000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 30,32892857 USDT aus 3 × ATR (0,80142857), Menge 40,20324143, Einsatz 1’412,64 USDT, geplantes Verlustrisiko 195,69 USDT, Einstiegsgebühr 1,27 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 264,64500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 279,76500000 USDT aus 3 × ATR (2,52000000), Menge 0,87311451, Einsatz 231,07 USDT, geplantes Verlustrisiko 13,63 USDT, Einstiegsgebühr 0,21 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 10:51 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 14,93100000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 13,76871429 USDT aus 3 × ATR (0,38742857), Menge 26,30961444, Einsatz 392,83 USDT, geplantes Verlustrisiko 31,26 USDT, Einstiegsgebühr 0,35 USDT.
  - Ausstieg 09.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 16,87150000 USDT, Gebühr 0,40 USDT, Ergebnis vor Gebühren 51,05 USDT, nach Gebühren 50,30 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 09.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 265,26500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 257,70500000 USDT aus 3 × ATR (2,52000000), Menge 4,38369991, Einsatz 1’162,84 USDT, geplantes Verlustrisiko 35,20 USDT, Einstiegsgebühr 1,05 USDT.
  - Ausstieg 09.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 265,81000000 USDT, Gebühr 1,05 USDT, Ergebnis vor Gebühren 2,39 USDT, nach Gebühren 0,29 USDT.
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**
  - Einstieg 09.12.2026 15:06 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 265,26500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 257,70500000 USDT aus 3 × ATR (2,52000000), Menge 3,61954665, Einsatz 960,14 USDT, geplantes Verlustrisiko 29,07 USDT, Einstiegsgebühr 0,86 USDT.
  - Ausstieg 09.12.2026 15:11 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 265,81000000 USDT, Gebühr 0,87 USDT, Ergebnis vor Gebühren 1,97 USDT, nach Gebühren 0,24 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-09 (UTC).

- `0x31aba2…0a80` · Kontowert 2’031’675,61 USD · Monatsrendite 1,66 % · Schwankung 0,00 % · 33 Trades in 30 Tagen
- `0x6b8792…9898` · Kontowert 225’693,46 USD · Monatsrendite 0,61 % · Schwankung 0,00 % · 1711 Trades in 30 Tagen
- `0x8717fc…6a97` · Kontowert 623’542,14 USD · Monatsrendite 0,60 % · Schwankung 0,00 % · 438 Trades in 30 Tagen
- `0xbdc24f…20e9` · Kontowert 190’215,46 USD · Monatsrendite 0,41 % · Schwankung 0,00 % · 50 Trades in 30 Tagen
- `0xcbcfb5…53fc` · Kontowert 101’682,46 USD · Monatsrendite 17,72 % · Schwankung 1,32 % · 330 Trades in 30 Tagen
- `0x2d7db2…6730` · Kontowert 127’069,75 USD · Monatsrendite 25,66 % · Schwankung 6,40 % · 1821 Trades in 30 Tagen
- `0x18f857…b1df` · Kontowert 473’632,17 USD · Monatsrendite 1,11 % · Schwankung 0,28 % · 73 Trades in 30 Tagen
- `0xc6d0ee…4dd7` · Kontowert 275’791,26 USD · Monatsrendite 5,26 % · Schwankung 1,37 % · 69 Trades in 30 Tagen
- `0x6f264c…fa15` · Kontowert 113’040,79 USD · Monatsrendite 13,07 % · Schwankung 3,41 % · 77 Trades in 30 Tagen
- `0xce7b21…9499` · Kontowert 471’469,78 USD · Monatsrendite 10,84 % · Schwankung 2,92 % · 30 Trades in 30 Tagen
