# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 09.12.2026 15:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’894,09 USDT wert (8,94 %, Kursstand 09.12.2026 15:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’935,71 USDT | -0,64 % | -9,58 Pp. | 74 | 130,87 USDT | 0,91× |
| a | normal | 9’558,57 USDT | -4,41 % | -13,36 Pp. | 39 | 134,65 USDT | -1,95× |
| a | aggressiv | 9’593,34 USDT | -4,07 % | -13,01 Pp. | 26 | 157,66 USDT | -1,46× |
| b | vorsichtig | 9’978,43 USDT | -0,22 % | -9,16 Pp. | 4 | 8,71 USDT | -1,48× |
| b | normal | 9’956,65 USDT | -0,43 % | -9,37 Pp. | 4 | 17,39 USDT | -1,49× |
| b | aggressiv | 9’925,10 USDT | -0,75 % | -9,69 Pp. | 4 | 34,09 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’876,08 USDT | -1,24 % | -6,03 Pp. | 12 | 24,00 USDT | -7,75× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’855,76 USDT | -1,44 % | -6,23 Pp. | 11 | 33,00 USDT | -6,20× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’767,83 USDT | -2,32 % | -7,11 Pp. | 4 | 32,38 USDT | -7,80× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’964,16 USDT | -0,36 % | -5,15 Pp. | 0 | 0,74 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 9’928,32 USDT | -0,72 % | -5,51 Pp. | 0 | 1,48 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 9’856,64 USDT | -1,43 % | -6,22 Pp. | 0 | 2,95 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

Kopiert werden alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3). Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 12,11164109. Letzter Kurs 132,55000000 USDT (09.12.2026 15:36 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 11,86967675. Letzter Kurs 132,45500000 USDT (09.12.2026 15:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,10500000 USDT (09.12.2026 15:36 UTC).
- **xyz:ANT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 08:26 UTC, Stop 109,62285714 USDT, Menge 0,00342866. Letzter Kurs 119,31500000 USDT (09.12.2026 15:36 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 5,68617977. Letzter Kurs 247,46500000 USDT (09.12.2026 15:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 62,81000000 USDT (09.12.2026 15:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,03353177. Letzter Kurs 97,30600000 USDT (09.12.2026 15:36 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 468,40428571 USDT, Menge 1,32396415. Letzter Kurs 455,09500000 USDT (09.12.2026 15:36 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 581,93928571 USDT, Menge 0,01176232. Letzter Kurs 575,72000000 USDT (09.12.2026 15:36 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 7’334,20612563. Letzter Kurs 0,16740000 USDT (09.12.2026 15:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 16,82802552. Letzter Kurs 54,52900000 USDT (09.12.2026 15:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 95,62814286 USDT, Menge 7,85964847. Letzter Kurs 92,58400000 USDT (09.12.2026 15:36 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 32,73321429 USDT, Menge 11,88132727. Letzter Kurs 35,15300000 USDT (09.12.2026 15:36 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/normal**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 24,13916512. Letzter Kurs 132,55000000 USDT (09.12.2026 15:36 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 08.12.2026 15:51 UTC, Stop 135,05214286 USDT, Menge 1,14076457. Letzter Kurs 132,45500000 USDT (09.12.2026 15:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,10500000 USDT (09.12.2026 15:36 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 13:26 UTC, Stop 246,38357143 USDT, Menge 11,26648070. Letzter Kurs 247,46500000 USDT (09.12.2026 15:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 62,81000000 USDT (09.12.2026 15:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 88,71900000 USDT, Menge 0,15785943. Letzter Kurs 97,30600000 USDT (09.12.2026 15:36 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 14’182,33697115. Letzter Kurs 0,16740000 USDT (09.12.2026 15:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 52,07914286 USDT, Menge 17,42863809. Letzter Kurs 54,52900000 USDT (09.12.2026 15:36 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · a/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 32,73321429 USDT, Menge 0,54774751. Letzter Kurs 35,15300000 USDT (09.12.2026 15:36 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**. Einstieg 09.12.2026 15:21 UTC, Stop 54,31742857 USDT, Menge 0,00000000. Letzter Kurs 49,45500000 USDT (09.12.2026 15:36 UTC).
- **io:NVDA (Aktie/Sonstiges, Hyperliquid-Markt io), fallend · a/aggressiv**. Einstieg 08.12.2026 15:46 UTC, Stop 134,66071429 USDT, Menge 46,54790186. Letzter Kurs 132,55000000 USDT (09.12.2026 15:36 UTC).
- **MET (Krypto, Binance-Kurs), fallend · a/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,17632857 USDT, Menge 20’526,86600803. Letzter Kurs 0,16740000 USDT (09.12.2026 15:36 UTC).
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**. Einstieg 09.12.2026 15:31 UTC, Stop 340,12857143 USDT, Menge 0,03106131. Letzter Kurs 353,01500000 USDT (09.12.2026 15:36 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 6,08824772. Letzter Kurs 132,45500000 USDT (09.12.2026 15:36 UTC).
- **xyz:NATGAS (Rohstoff, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:16 UTC, Stop 3,17920000 USDT, Menge 325,73492770. Letzter Kurs 3,35350000 USDT (09.12.2026 15:36 UTC).
- **xyz:CRWD (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 13:26 UTC, Stop 241,21714286 USDT, Menge 4,61709363. Letzter Kurs 247,46500000 USDT (09.12.2026 15:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 62,81000000 USDT (09.12.2026 15:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 97,30600000 USDT (09.12.2026 15:36 UTC).
- **xyz:PANW (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:31 UTC, Stop 478,38357143 USDT, Menge 1,78029110. Letzter Kurs 455,09500000 USDT (09.12.2026 15:36 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 2,07384926. Letzter Kurs 432,25500000 USDT (09.12.2026 15:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 51,15900000 USDT (09.12.2026 15:36 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,02541140. Letzter Kurs 575,72000000 USDT (09.12.2026 15:36 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 3’745,56936706. Letzter Kurs 0,16740000 USDT (09.12.2026 15:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 54,52900000 USDT (09.12.2026 15:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 5,71790881. Letzter Kurs 92,58400000 USDT (09.12.2026 15:36 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 30,32892857 USDT, Menge 10,15620567. Letzter Kurs 35,15300000 USDT (09.12.2026 15:36 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 3,16679911. Letzter Kurs 260,93000000 USDT (09.12.2026 15:36 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 58,92135714 USDT, Menge 5,30614897. Letzter Kurs 49,45500000 USDT (09.12.2026 15:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 15:21 UTC, Stop 27’529,64285714 USDT, Menge 0,00227549. Letzter Kurs 26’797,00000000 USDT (09.12.2026 15:36 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,24682347. Letzter Kurs 58,34800000 USDT (09.12.2026 15:36 UTC).
- **xyz:NVDA (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 13:01 UTC, Stop 124,10642857 USDT, Menge 1,77825892. Letzter Kurs 132,45500000 USDT (09.12.2026 15:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 97,30600000 USDT (09.12.2026 15:36 UTC).
- **xyz:AMD (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 446,71357143 USDT, Menge 4,12458887. Letzter Kurs 432,25500000 USDT (09.12.2026 15:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 51,15900000 USDT (09.12.2026 15:36 UTC).
- **xyz:LITE (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:46 UTC, Stop 597,78357143 USDT, Menge 0,08076284. Letzter Kurs 575,72000000 USDT (09.12.2026 15:36 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 7’473,28763382. Letzter Kurs 0,16740000 USDT (09.12.2026 15:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 54,52900000 USDT (09.12.2026 15:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 11,38266989. Letzter Kurs 92,58400000 USDT (09.12.2026 15:36 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 30,32892857 USDT, Menge 20,20299524. Letzter Kurs 35,15300000 USDT (09.12.2026 15:36 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 6,07192134. Letzter Kurs 260,93000000 USDT (09.12.2026 15:36 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,08720618. Letzter Kurs 58,34800000 USDT (09.12.2026 15:36 UTC).
- **MET (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 09.12.2026 14:51 UTC, Stop 0,18275714 USDT, Menge 13’264,07746752. Letzter Kurs 0,16740000 USDT (09.12.2026 15:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 54,52900000 USDT (09.12.2026 15:36 UTC).
- **xyz:SNDK (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 99,86628571 USDT, Menge 22,59293235. Letzter Kurs 92,58400000 USDT (09.12.2026 15:36 UTC).
- **io:SOXL (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 30,32892857 USDT, Menge 40,20324143. Letzter Kurs 35,15300000 USDT (09.12.2026 15:36 UTC).
- **xyz:MRNA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:16 UTC, Stop 279,76500000 USDT, Menge 0,87311451. Letzter Kurs 260,93000000 USDT (09.12.2026 15:36 UTC).
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**. Einstieg 09.12.2026 15:21 UTC, Stop 58,92135714 USDT, Menge 0,00000000. Letzter Kurs 49,45500000 USDT (09.12.2026 15:36 UTC).
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:26 UTC, Stop 54,97864286 USDT, Menge 0,00172488. Letzter Kurs 58,34800000 USDT (09.12.2026 15:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,79300000 USDT (09.12.2026 15:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,79300000 USDT (09.12.2026 15:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,79300000 USDT (09.12.2026 15:36 UTC).

## Letzte 15 Trades

- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/vorsichtig**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,27500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 380,05571429 USDT aus 3 × ATR (5,59357143), Menge 2,81122765, Einsatz 1’021,25 USDT, geplantes Verlustrisiko 49,06 USDT, Einstiegsgebühr 0,92 USDT.
  - Ausstieg 09.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 359,44500000 USDT, Gebühr 0,91 USDT, Ergebnis vor Gebühren 10,77 USDT, nach Gebühren 8,94 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,27500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 380,05571429 USDT aus 3 × ATR (5,59357143), Menge 0,03564143, Einsatz 12,95 USDT, geplantes Verlustrisiko 0,62 USDT, Einstiegsgebühr 0,01 USDT.
  - Ausstieg 09.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 359,44500000 USDT, Gebühr 0,01 USDT, Ergebnis vor Gebühren 0,14 USDT, nach Gebühren 0,11 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,27500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 396,83642857 USDT aus 3 × ATR (5,59357143), Menge 1,44192278, Einsatz 523,81 USDT, geplantes Verlustrisiko 49,38 USDT, Einstiegsgebühr 0,47 USDT.
  - Ausstieg 09.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 359,44500000 USDT, Gebühr 0,47 USDT, Ergebnis vor Gebühren 5,52 USDT, nach Gebühren 4,58 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,27500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 396,83642857 USDT aus 3 × ATR (5,59357143), Menge 2,69227035, Einsatz 978,03 USDT, geplantes Verlustrisiko 92,20 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 09.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 359,44500000 USDT, Gebühr 0,87 USDT, Ergebnis vor Gebühren 10,31 USDT, nach Gebühren 8,56 USDT.
- **xyz:NET (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 363,27500000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 396,83642857 USDT aus 3 × ATR (5,59357143), Menge 5,35340171, Einsatz 1’944,76 USDT, geplantes Verlustrisiko 183,33 USDT, Einstiegsgebühr 1,75 USDT.
  - Ausstieg 09.12.2026 15:36 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 359,44500000 USDT, Gebühr 1,73 USDT, Ergebnis vor Gebühren 20,50 USDT, nach Gebühren 17,02 USDT.
- **xyz:DELL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/aggressiv**
  - Einstieg 09.12.2026 15:31 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 351,85000000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 340,12857143 USDT aus 3 × ATR (3,90714286), Menge 0,03106131, Einsatz 10,93 USDT, geplantes Verlustrisiko 0,38 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 09.12.2026 15:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 58,15950000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 54,97864286 USDT aus 3 × ATR (0,53014286), Menge 0,24682347, Einsatz 14,36 USDT, geplantes Verlustrisiko 0,81 USDT, Einstiegsgebühr 0,01 USDT.
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**
  - Einstieg 09.12.2026 15:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 58,15950000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 54,97864286 USDT aus 3 × ATR (0,53014286), Menge 0,08720618, Einsatz 5,07 USDT, geplantes Verlustrisiko 0,29 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:RKLB (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**
  - Einstieg 09.12.2026 15:26 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 58,15950000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 54,97864286 USDT aus 3 × ATR (0,53014286), Menge 0,00172488, Einsatz 0,10 USDT, geplantes Verlustrisiko 0,01 USDT, Einstiegsgebühr 0,00 USDT.
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · a/vorsichtig**
  - Einstieg 07.12.2026 17:56 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0xcaad0b…c38d`). Beim Folgecheck: Hyperliquid-Kurs 45,80800000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 43,11142857 USDT aus 3 × ATR (0,89885714), Menge 17,87262698, Einsatz 818,71 USDT, geplantes Verlustrisiko 49,63 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 09.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 51,54700000 USDT, Gebühr 0,83 USDT, Ergebnis vor Gebühren 102,57 USDT, nach Gebühren 101,01 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,08920000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,79257143 USDT aus 3 × ATR (0,11722857), Menge 68,98844535, Einsatz 489,07 USDT, geplantes Verlustrisiko 49,45 USDT, Einstiegsgebühr 0,44 USDT.
  - Ausstieg 09.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,06110000 USDT, Gebühr 0,44 USDT, Ergebnis vor Gebühren 1,94 USDT, nach Gebühren 1,06 USDT.
- **xyz:SNXX (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**
  - Einstieg 09.12.2026 15:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 16,52650000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 19,50764286 USDT aus 3 × ATR (0,49685714), Menge 16,40240838, Einsatz 271,07 USDT, geplantes Verlustrisiko 49,43 USDT, Einstiegsgebühr 0,24 USDT.
  - Ausstieg 09.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 16,72650000 USDT, Gebühr 0,25 USDT, Ergebnis vor Gebühren -3,28 USDT, nach Gebühren -3,77 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**
  - Einstieg 09.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,08920000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,79257143 USDT aus 3 × ATR (0,11722857), Menge 137,32911497, Einsatz 973,55 USDT, geplantes Verlustrisiko 98,43 USDT, Einstiegsgebühr 0,88 USDT.
  - Ausstieg 09.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,06110000 USDT, Gebühr 0,87 USDT, Ergebnis vor Gebühren 3,86 USDT, nach Gebühren 2,11 USDT.
- **xyz:USAR (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/aggressiv**
  - Einstieg 09.12.2026 15:11 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 7,08920000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 7,79257143 USDT aus 3 × ATR (0,11722857), Menge 272,55225068, Einsatz 1’932,18 USDT, geplantes Verlustrisiko 195,36 USDT, Einstiegsgebühr 1,74 USDT.
  - Ausstieg 09.12.2026 15:21 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 7,06110000 USDT, Gebühr 1,73 USDT, Ergebnis vor Gebühren 7,66 USDT, nach Gebühren 4,19 USDT.
- **xyz:SOXS (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · a/normal**
  - Einstieg 09.12.2026 15:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x6b8792…9898`). Beim Folgecheck: Hyperliquid-Kurs 49,71350000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 54,31742857 USDT aus 3 × ATR (1,53464286), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.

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
