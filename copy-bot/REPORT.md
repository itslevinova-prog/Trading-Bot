# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 11.12.2026 09:06 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 9’942,47 USDT wert (-0,58 %, Kursstand 11.12.2026 09:06 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’495,91 USDT | -5,04 % | -4,47 Pp. | 186 | 246,74 USDT | -1,22× |
| a | normal | 8’820,73 USDT | -11,79 % | -11,22 Pp. | 120 | 249,21 USDT | -3,59× |
| a | aggressiv | 8’535,58 USDT | -14,64 % | -14,07 Pp. | 79 | 288,79 USDT | -3,94× |
| b | vorsichtig | 10’025,63 USDT | 0,26 % | 0,83 Pp. | 5 | 13,68 USDT | 0,87× |
| b | normal | 10’050,84 USDT | 0,51 % | 1,08 Pp. | 5 | 27,31 USDT | 0,86× |
| b | aggressiv | 10’020,04 USDT | 0,20 % | 0,78 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’708,17 USDT | -2,92 % | 1,44 Pp. | 136 | 111,78 USDT | -1,63× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’353,46 USDT | -6,47 % | -2,10 Pp. | 113 | 148,53 USDT | -2,28× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’269,90 USDT | -7,30 % | -2,94 Pp. | 91 | 186,40 USDT | -1,74× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’038,59 USDT | 0,39 % | 4,75 Pp. | 0 | 2,76 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’077,27 USDT | 0,77 % | 5,14 Pp. | 0 | 5,53 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’131,27 USDT | 1,31 % | 5,68 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 56,78000000 USDT (11.12.2026 09:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 438,62000000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 9’267,35154599. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,02709005. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00868000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 56,78000000 USDT (11.12.2026 09:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 438,62000000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 17’397,22764988. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 31,96135606. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 33’779,64369597. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,18783876. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’437,37000000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’437,37000000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’437,37000000 USDT (11.12.2026 09:06 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 56,78000000 USDT (11.12.2026 09:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 87,44150000 USDT (11.12.2026 09:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 44,68000000 USDT (11.12.2026 09:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 50,08650000 USDT (11.12.2026 09:06 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 438,62000000 USDT (11.12.2026 09:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 25’674,50000000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 4’803,59181866. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 8,85366229. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00868000 USDT (11.12.2026 09:06 UTC).
- **PUMP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00217500 USDT, Menge 215’358,61032237. Letzter Kurs 0,00234100 USDT (11.12.2026 09:06 UTC).
- **RUNE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,47800000 USDT, Menge 1’022,42905946. Letzter Kurs 0,44400000 USDT (11.12.2026 09:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 62,11444367. Letzter Kurs 0,04039000 USDT (11.12.2026 09:06 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,72200000 USDT (11.12.2026 09:06 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00644000 USDT (11.12.2026 09:06 UTC).
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00526343 USDT, Menge 60’958,22696064. Letzter Kurs 0,00606600 USDT (11.12.2026 09:06 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 87,44150000 USDT (11.12.2026 09:06 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 44,68000000 USDT (11.12.2026 09:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 50,08650000 USDT (11.12.2026 09:06 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 25’674,50000000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 9’340,37160135. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 17,21475403. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00868000 USDT (11.12.2026 09:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 164,99464130. Letzter Kurs 0,04039000 USDT (11.12.2026 09:06 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,72200000 USDT (11.12.2026 09:06 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 50,08650000 USDT (11.12.2026 09:06 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 18’641,79113430. Letzter Kurs 0,09360000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 34,35452303. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 132,90593862. Letzter Kurs 0,04039000 USDT (11.12.2026 09:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74300000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’437,37000000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74300000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’437,37000000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74300000 USDT (11.12.2026 09:06 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 46’425,21000000 USDT (11.12.2026 09:06 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’437,37000000 USDT (11.12.2026 09:06 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 58,60000000 USDT (11.12.2026 09:06 UTC).

## Letzte 15 Trades

- **AR (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,89657143 USDT aus 3 × ATR (0,02414286), Menge 628,90821033, Einsatz 1’238,32 USDT, geplantes Verlustrisiko 47,98 USDT, Einstiegsgebühr 1,24 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,90600000 USDT, Gebühr 1,20 USDT, Ergebnis vor Gebühren -39,62 USDT, nach Gebühren -42,06 USDT.
- **LIT (Krypto, Hyperliquid), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 1,98905000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 1,86264286 USDT aus 3 × ATR (0,04213571), Menge 374,32636389, Einsatz 744,55 USDT, geplantes Verlustrisiko 47,97 USDT, Einstiegsgebühr 0,34 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,93440000 USDT, Gebühr 0,33 USDT, Ergebnis vor Gebühren -20,46 USDT, nach Gebühren -21,12 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09765700 USDT. Stop 0,10565714 USDT aus 3 × ATR (0,00258571), Menge 6’022,54163219, Einsatz 589,61 USDT, geplantes Verlustrisiko 47,94 USDT, Einstiegsgebühr 0,59 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09790000 USDT, Gebühr 0,59 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -1,18 USDT.
- **BOME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00040160, Hyperliquid-Kurs 0,00040100 USDT. Stop 0,00038866 USDT aus 3 × ATR (0,00000431), Menge 3’490’883,28691049, Einsatz 1’401,94 USDT, geplantes Verlustrisiko 47,94 USDT, Einstiegsgebühr 1,40 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00039430 USDT, Gebühr 1,38 USDT, Ergebnis vor Gebühren -25,48 USDT, nach Gebühren -28,26 USDT.
- **CC (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,06883800 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07184293 USDT aus 3 × ATR (0,00100164), Menge 15’622,56137844, Einsatz 1’075,43 USDT, geplantes Verlustrisiko 47,93 USDT, Einstiegsgebühr 0,48 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,06846000 USDT, Gebühr 0,48 USDT, Ergebnis vor Gebühren 5,91 USDT, nach Gebühren 4,94 USDT.
- **FET (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,08680000, Hyperliquid-Kurs 0,08734400 USDT. Stop 0,09292857 USDT aus 3 × ATR (0,00204286), Menge 5’962,20976991, Einsatz 517,52 USDT, geplantes Verlustrisiko 37,61 USDT, Einstiegsgebühr 0,52 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,08510000 USDT, Gebühr 0,51 USDT, Ergebnis vor Gebühren 10,14 USDT, nach Gebühren 9,11 USDT.
- **AR (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,89657143 USDT aus 3 × ATR (0,02414286), Menge 1’180,77656564, Einsatz 2’324,95 USDT, geplantes Verlustrisiko 90,09 USDT, Einstiegsgebühr 2,32 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,90600000 USDT, Gebühr 2,25 USDT, Ergebnis vor Gebühren -74,39 USDT, nach Gebühren -78,96 USDT.
- **LIT (Krypto, Hyperliquid), steigend · a/normal**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 1,98905000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 1,86264286 USDT aus 3 × ATR (0,04213571), Menge 702,56887326, Einsatz 1’397,44 USDT, geplantes Verlustrisiko 90,03 USDT, Einstiegsgebühr 0,63 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,93440000 USDT, Gebühr 0,61 USDT, Ergebnis vor Gebühren -38,40 USDT, nach Gebühren -39,64 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09765700 USDT. Stop 0,10565714 USDT aus 3 × ATR (0,00258571), Menge 11’297,69418870, Einsatz 1’106,04 USDT, geplantes Verlustrisiko 89,94 USDT, Einstiegsgebühr 1,11 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09790000 USDT, Gebühr 1,11 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -2,21 USDT.
- **BOME (Krypto, Binance-Kurs), steigend · a/normal**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00040160, Hyperliquid-Kurs 0,00040100 USDT. Stop 0,00038866 USDT aus 3 × ATR (0,00000431), Menge 765’074,93739586, Einsatz 307,25 USDT, geplantes Verlustrisiko 10,51 USDT, Einstiegsgebühr 0,31 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00039430 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -5,59 USDT, nach Gebühren -6,19 USDT.
- **AR (Krypto, Binance-Kurs), steigend · a/aggressiv**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,89657143 USDT aus 3 × ATR (0,02414286), Menge 2’293,26830852, Einsatz 4’515,45 USDT, geplantes Verlustrisiko 174,96 USDT, Einstiegsgebühr 4,52 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,90600000 USDT, Gebühr 4,37 USDT, Ergebnis vor Gebühren -144,48 USDT, nach Gebühren -153,36 USDT.
- **AR (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 1,96900000, Hyperliquid-Kurs 1,96410000 USDT. Stop 1,82414286 USDT aus 3 × ATR (0,02414286), Menge 328,49207638, Einsatz 646,80 USDT, geplantes Verlustrisiko 48,83 USDT, Einstiegsgebühr 0,65 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,90600000 USDT, Gebühr 0,63 USDT, Ergebnis vor Gebühren -20,70 USDT, nach Gebühren -21,97 USDT.
- **LIT (Krypto, Hyperliquid), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:11 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 1,98905000 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 1,73623571 USDT aus 3 × ATR (0,04213571), Menge 191,84310756, Einsatz 381,59 USDT, geplantes Verlustrisiko 48,82 USDT, Einstiegsgebühr 0,17 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 1,93440000 USDT, Gebühr 0,17 USDT, Ergebnis vor Gebühren -10,48 USDT, nach Gebühren -10,82 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09765700 USDT. Stop 0,11341429 USDT aus 3 × ATR (0,00258571), Menge 3’103,58996819, Einsatz 303,84 USDT, geplantes Verlustrisiko 48,81 USDT, Einstiegsgebühr 0,30 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,09790000 USDT, Gebühr 0,30 USDT, Ergebnis vor Gebühren -0,00 USDT, nach Gebühren -0,61 USDT.
- **BOME (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00040160, Hyperliquid-Kurs 0,00040100 USDT. Stop 0,00037571 USDT aus 3 × ATR (0,00000431), Menge 1’830’410,79019851, Einsatz 735,09 USDT, geplantes Verlustrisiko 48,80 USDT, Einstiegsgebühr 0,74 USDT.
  - Ausstieg 11.12.2026 09:06 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 0,00039430 USDT, Gebühr 0,72 USDT, Ergebnis vor Gebühren -13,36 USDT, nach Gebühren -14,82 USDT.

## Aktuell kopierte Konten

Letzte abgeschlossene Auswahl: 2026-12-11 (UTC).

- `0x0cba95…ad5c` · Kontowert 106’279,48 USD · Monatsrendite 0,86 % · Schwankung 0,00 % · 1191 Trades in 30 Tagen
- `0x5afbef…0d42` · Kontowert 253’404,21 USD · Monatsrendite 0,53 % · Schwankung 0,00 % · 59 Trades in 30 Tagen
- `0x9cf5ba…cbaf` · Kontowert 200’912,67 USD · Monatsrendite 12,79 % · Schwankung 0,29 % · 125 Trades in 30 Tagen
- `0x42eb71…272c` · Kontowert 143’270,45 USD · Monatsrendite 0,17 % · Schwankung 0,00 % · 551 Trades in 30 Tagen
- `0x071089…9a5f` · Kontowert 129’117,93 USD · Monatsrendite 44,60 % · Schwankung 2,91 % · 44 Trades in 30 Tagen
- `0xb9a54a…81cf` · Kontowert 194’865,63 USD · Monatsrendite 36,03 % · Schwankung 2,75 % · 102 Trades in 30 Tagen
- `0x9df107…2411` · Kontowert 775’168,70 USD · Monatsrendite 45,11 % · Schwankung 3,97 % · 63 Trades in 30 Tagen
- `0xc57eeb…d63e` · Kontowert 210’260,44 USD · Monatsrendite 12,07 % · Schwankung 1,45 % · 33 Trades in 30 Tagen
- `0x8d393b…0c5a` · Kontowert 179’692,63 USD · Monatsrendite 88,61 % · Schwankung 11,97 % · 232 Trades in 30 Tagen
- `0xe5c18c…f5ca` · Kontowert 877’692,16 USD · Monatsrendite 36,81 % · Schwankung 4,97 % · 513 Trades in 30 Tagen
