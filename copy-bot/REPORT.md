# Copy-Bot

H-042 · Simulation mit öffentlichen Marktdaten · 10’000 USDT Startguthaben je Konto

Letzter Check: 11.12.2026 08:36 UTC.

## Kontostand im Vergleich mit Bitcoin

10’000 USDT in Bitcoin wären heute 10’035,75 USDT wert (0,36 %, Kursstand 11.12.2026 08:36 UTC).

| Variante | Profil | Kontostand¹ | Rendite | Abstand zu BTC | Abgeschlossene Trades | Gebühren gesamt | Brutto / Gebühren² |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| a | vorsichtig | 9’506,76 USDT | -4,93 % | -5,29 Pp. | 180 | 242,26 USDT | -0,97× |
| a | normal | 8’855,16 USDT | -11,45 % | -11,81 Pp. | 116 | 244,94 USDT | -3,23× |
| a | aggressiv | 8’611,58 USDT | -13,88 % | -14,24 Pp. | 78 | 284,42 USDT | -3,54× |
| b | vorsichtig | 9’998,69 USDT | -0,01 % | -0,37 Pp. | 5 | 13,68 USDT | 0,87× |
| b | normal | 9’997,07 USDT | -0,03 % | -0,39 Pp. | 5 | 27,31 USDT | 0,86× |
| b | aggressiv | 9’926,78 USDT | -0,73 % | -1,09 Pp. | 4 | 44,00 USDT | -1,20× |
| c (ab 09.12.2026 12:01 UTC) | vorsichtig | 9’704,37 USDT | -2,96 % | 0,51 Pp. | 130 | 109,38 USDT | -1,36× |
| c (ab 09.12.2026 12:01 UTC) | normal | 9’382,20 USDT | -6,18 % | -2,71 Pp. | 108 | 144,51 USDT | -1,83× |
| c (ab 09.12.2026 12:01 UTC) | aggressiv | 9’333,68 USDT | -6,66 % | -3,20 Pp. | 89 | 183,40 USDT | -1,14× |
| d (ab 09.12.2026 12:01 UTC) | vorsichtig | 10’021,10 USDT | 0,21 % | 3,68 Pp. | 0 | 2,76 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | normal | 10’042,22 USDT | 0,42 % | 3,89 Pp. | 0 | 5,53 USDT | — |
| d (ab 09.12.2026 12:01 UTC) | aggressiv | 10’068,13 USDT | 0,68 % | 4,15 Pp. | 0 | 9,99 USDT | — |

¹ Enthält den Wert offener Positionen zum letzten verfügbaren Kurs und bereits gebuchte Gebühren.
² Bruttoergebnis geteilt durch die Gebühren der abgeschlossenen Trades. H-042 verlangt mindestens 2×.

b und d kopieren alle Märkte auf Hyperliquid: Krypto sowie Aktien, Indizes, Rohstoffe und Devisen (HIP-3); a und c seit 10.12.2026 nur Krypto. Krypto mit Binance-Spotpaar wird zum Binance-Kurs gerechnet, alles andere zum Hyperliquid-Kurs mit dessen Gebühren.

Variante a kopiert jede neue Position eines Kontos. Variante b kauft, sobald mindestens drei der ausgewählten Konten gerade dieselbe Position halten (Mehrheit), und verkauft, sobald weniger als drei davon sie noch halten. Beide setzen den Stop beim 3-Fachen der Stundenschwankung (ATR).

Variante c kauft wie a, Variante d wie b. Beide setzen den Stop doppelt so weit weg (6× ATR), damit kurze Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür kleiner. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält. c und d sind später gestartet; ihr Abstand zu BTC zählt ab ihrem eigenen Start.

## Offene Positionen

- **ENA (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 3’765,99466871. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,15135140. Letzter Kurs 57,39000000 USDT (11.12.2026 08:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,73304094. Letzter Kurs 441,58000000 USDT (11.12.2026 08:36 UTC).
- **AR (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,89657143 USDT, Menge 628,90821033. Letzter Kurs 1,92400000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 9’267,35154599. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,02709005. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **LIT (Krypto, Hyperliquid), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,86264286 USDT, Menge 374,32636389. Letzter Kurs 1,94920000 USDT (11.12.2026 08:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,10565714 USDT, Menge 6’022,54163219. Letzter Kurs 0,10010000 USDT (11.12.2026 08:36 UTC).
- **BOME (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00038866 USDT, Menge 3’490’883,28691049. Letzter Kurs 0,00039520 USDT (11.12.2026 08:36 UTC).
- **CC (Krypto, Hyperliquid), fallend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,07184293 USDT, Menge 15’622,56137844. Letzter Kurs 0,06851100 USDT (11.12.2026 08:36 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00834214 USDT, Menge 152’240,43475584. Letzter Kurs 0,00866000 USDT (11.12.2026 08:36 UTC).
- **FET (Krypto, Binance-Kurs), fallend · a/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,09292857 USDT, Menge 5’962,20976991. Letzter Kurs 0,08590000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 02:06 UTC, Stop 0,12065000 USDT, Menge 70,18838325. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 13:41 UTC, Stop 64,68214286 USDT, Menge 0,33012721. Letzter Kurs 57,39000000 USDT (11.12.2026 08:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 09.12.2026 21:06 UTC, Stop 475,07285714 USDT, Menge 0,58018429. Letzter Kurs 441,58000000 USDT (11.12.2026 08:36 UTC).
- **AR (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,89657143 USDT, Menge 1’180,77656564. Letzter Kurs 1,92400000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 17’397,22764988. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 31,96135606. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **LIT (Krypto, Hyperliquid), steigend · a/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,86264286 USDT, Menge 702,56887326. Letzter Kurs 1,94920000 USDT (11.12.2026 08:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · a/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,10565714 USDT, Menge 11’297,69418870. Letzter Kurs 0,10010000 USDT (11.12.2026 08:36 UTC).
- **BOME (Krypto, Binance-Kurs), steigend · a/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00038866 USDT, Menge 765’074,93739586. Letzter Kurs 0,00039520 USDT (11.12.2026 08:36 UTC).
- **AR (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 1,89657143 USDT, Menge 2’293,26830852. Letzter Kurs 1,92400000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08950714 USDT, Menge 33’779,64369597. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · a/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 57,33000000 USDT, Menge 17,18783876. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,03074528. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 0,97420233. Letzter Kurs 1’451,28000000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,06135636. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 1,94387097. Letzter Kurs 1’451,28000000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 48’481,72142857 USDT, Menge 0,12232389. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · b/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’499,58500000 USDT, Menge 2,87428824. Letzter Kurs 1’451,28000000 USDT (11.12.2026 08:36 UTC).
- **SOL (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 13:41 UTC, Stop 66,90428571 USDT, Menge 10,86821468. Letzter Kurs 57,39000000 USDT (11.12.2026 08:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/vorsichtig**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 6,61150135. Letzter Kurs 87,91600000 USDT (11.12.2026 08:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/vorsichtig**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 1,15551416. Letzter Kurs 45,14000000 USDT (11.12.2026 08:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 8,50224808. Letzter Kurs 50,14250000 USDT (11.12.2026 08:36 UTC).
- **BNB (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 09.12.2026 21:06 UTC, Stop 493,83571429 USDT, Menge 1,28600197. Letzter Kurs 441,58000000 USDT (11.12.2026 08:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/vorsichtig**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00070109. Letzter Kurs 25’756,00000000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 10.12.2026 13:06 UTC, Stop 45’290,08714286 USDT, Menge 0,00751965. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **AR (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,82414286 USDT, Menge 328,49207638. Letzter Kurs 1,92400000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 4’803,59181866. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 8,85366229. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **LIT (Krypto, Hyperliquid), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:11 UTC, Stop 1,73623571 USDT, Menge 191,84310756. Letzter Kurs 1,94920000 USDT (11.12.2026 08:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,11341429 USDT, Menge 3’103,58996819. Letzter Kurs 0,10010000 USDT (11.12.2026 08:36 UTC).
- **BOME (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00037571 USDT, Menge 1’830’410,79019851. Letzter Kurs 0,00039520 USDT (11.12.2026 08:36 UTC).
- **CC (Krypto, Hyperliquid), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,07484786 USDT, Menge 8’033,66416527. Letzter Kurs 0,06851100 USDT (11.12.2026 08:36 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 79’685,64544447. Letzter Kurs 0,00866000 USDT (11.12.2026 08:36 UTC).
- **FET (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,09905714 USDT, Menge 3’921,55694074. Letzter Kurs 0,08590000 USDT (11.12.2026 08:36 UTC).
- **PUMP (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00217500 USDT, Menge 215’358,61032237. Letzter Kurs 0,00235200 USDT (11.12.2026 08:36 UTC).
- **RUNE (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:16 UTC, Stop 0,47800000 USDT, Menge 1’022,42905946. Letzter Kurs 0,44400000 USDT (11.12.2026 08:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 62,11444367. Letzter Kurs 0,04110000 USDT (11.12.2026 08:36 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,72500000 USDT (11.12.2026 08:36 UTC).
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00947571 USDT, Menge 21’390,52109545. Letzter Kurs 0,00693000 USDT (11.12.2026 08:36 UTC).
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**. Einstieg 11.12.2026 08:16 UTC, Stop 0,00526343 USDT, Menge 60’958,22696064. Letzter Kurs 0,00607800 USDT (11.12.2026 08:36 UTC).
- **io:NBIS (Aktie/Sonstiges, Hyperliquid-Markt io), steigend · c/normal**. Einstieg 09.12.2026 14:06 UTC, Stop 85,03650000 USDT, Menge 12,05153228. Letzter Kurs 87,91600000 USDT (11.12.2026 08:36 UTC).
- **xyz:CRCL (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend · c/normal**. Einstieg 09.12.2026 14:41 UTC, Stop 53,97028571 USDT, Menge 0,76086804. Letzter Kurs 45,14000000 USDT (11.12.2026 08:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 16,92618760. Letzter Kurs 50,14250000 USDT (11.12.2026 08:36 UTC).
- **xyz:XYZ100 (Index, Hyperliquid-Markt xyz), steigend · c/normal**. Einstieg 10.12.2026 08:26 UTC, Stop 25’128,07142857 USDT, Menge 0,00015342. Letzter Kurs 25’756,00000000 USDT (11.12.2026 08:36 UTC).
- **AR (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,82414286 USDT, Menge 638,78060656. Letzter Kurs 1,92400000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 9’340,37160135. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 17,21475403. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **LIT (Krypto, Hyperliquid), steigend · c/normal**. Einstieg 11.12.2026 01:11 UTC, Stop 1,73623571 USDT, Menge 372,99278417. Letzter Kurs 1,94920000 USDT (11.12.2026 08:36 UTC).
- **ALGO (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,11341429 USDT, Menge 6’032,28119679. Letzter Kurs 0,10010000 USDT (11.12.2026 08:36 UTC).
- **BOME (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00037571 USDT, Menge 3’557’560,43732567. Letzter Kurs 0,00039520 USDT (11.12.2026 08:36 UTC).
- **CC (Krypto, Hyperliquid), fallend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,07484786 USDT, Menge 15’612,93967773. Letzter Kurs 0,06851100 USDT (11.12.2026 08:36 UTC).
- **DYM (Krypto, Binance-Kurs), steigend · c/normal**. Einstieg 11.12.2026 01:16 UTC, Stop 0,00804429 USDT, Menge 44’830,84310214. Letzter Kurs 0,00866000 USDT (11.12.2026 08:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 164,99464130. Letzter Kurs 0,04110000 USDT (11.12.2026 08:36 UTC).
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**. Einstieg 11.12.2026 01:21 UTC, Stop 0,81428571 USDT, Menge 0,00000000. Letzter Kurs 0,72500000 USDT (11.12.2026 08:36 UTC).
- **xyz:QNT (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/aggressiv**. Einstieg 09.12.2026 15:11 UTC, Stop 49,21778571 USDT, Menge 33,59885950. Letzter Kurs 50,14250000 USDT (11.12.2026 08:36 UTC).
- **AR (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 1,82414286 USDT, Menge 1’275,06622784. Letzter Kurs 1,92400000 USDT (11.12.2026 08:36 UTC).
- **ENA (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 0,08451429 USDT, Menge 18’641,79113430. Letzter Kurs 0,09430000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 54,63000000 USDT, Menge 34,35452303. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **LIT (Krypto, Hyperliquid), steigend · c/aggressiv**. Einstieg 11.12.2026 01:11 UTC, Stop 1,73623571 USDT, Menge 648,31868576. Letzter Kurs 1,94920000 USDT (11.12.2026 08:36 UTC).
- **STRK (Krypto, Binance-Kurs), fallend · c/aggressiv**. Einstieg 11.12.2026 01:21 UTC, Stop 0,05511000 USDT, Menge 132,90593862. Letzter Kurs 0,04110000 USDT (11.12.2026 08:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 975,07703109. Letzter Kurs 0,74300000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,01589315. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 0,50332256. Letzter Kurs 1’451,28000000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/vorsichtig**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 9,15649810. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 1’950,15406217. Letzter Kurs 0,74300000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,03184274. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 1,00835747. Letzter Kurs 1’451,28000000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/normal**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34280958. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).
- **GRAM (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 09.12.2026 12:01 UTC, Stop 0,80671429 USDT, Menge 3’900,30812434. Letzter Kurs 0,74300000 USDT (11.12.2026 08:36 UTC).
- **BTC (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 50’009,04285714 USDT, Menge 0,06391124. Letzter Kurs 46’860,80000000 USDT (11.12.2026 08:36 UTC).
- **ETH (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 1’547,84000000 USDT, Menge 2,02356273. Letzter Kurs 1’451,28000000 USDT (11.12.2026 08:36 UTC).
- **HYPE (Krypto, Binance-Kurs), fallend · d/aggressiv**. Einstieg 11.12.2026 00:16 UTC, Stop 65,28428571 USDT, Menge 18,34677197. Letzter Kurs 58,99000000 USDT (11.12.2026 08:36 UTC).

## Letzte 15 Trades

- **xyz:NOW (Aktie/Sonstiges, Hyperliquid-Markt xyz), steigend · c/vorsichtig**
  - Einstieg 10.12.2026 15:21 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x1468bc…36ed`). Beim Folgecheck: Hyperliquid-Kurs 81,53550000 USDT (Ausführung dort, Gebühr 0,090 % je Seite). Stop 78,74592857 USDT aus 3 × ATR (0,46492857), Menge 16,81370134, Einsatz 1’370,91 USDT, geplantes Verlustrisiko 49,33 USDT, Einstiegsgebühr 1,23 USDT.
  - Ausstieg 11.12.2026 08:16 UTC. Stop erreicht. Kurs 78,71450000 USDT, Gebühr 1,19 USDT, Ergebnis vor Gebühren -47,43 USDT, nach Gebühren -49,86 USDT.
- **BABY (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 08:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00723000, Hyperliquid-Kurs 0,00688500 USDT. Stop 0,00947571 USDT aus 3 × ATR (0,00037429), Menge 21’390,52109545, Einsatz 154,65 USDT, geplantes Verlustrisiko 48,39 USDT, Einstiegsgebühr 0,15 USDT.
- **MON (Krypto, Binance-Kurs), steigend · c/vorsichtig**
  - Einstieg 11.12.2026 08:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00604600, Hyperliquid-Kurs 0,00603900 USDT. Stop 0,00526343 USDT aus 3 × ATR (0,00013043), Menge 60’958,22696064, Einsatz 368,55 USDT, geplantes Verlustrisiko 48,39 USDT, Einstiegsgebühr 0,37 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/vorsichtig**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 62,61214286 USDT aus 3 × ATR (0,89071429), Menge 17,84733293, Einsatz 1’069,77 USDT, geplantes Verlustrisiko 49,88 USDT, Einstiegsgebühr 1,07 USDT.
  - Ausstieg 11.12.2026 07:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 58,69000000 USDT, Gebühr 1,05 USDT, Ergebnis vor Gebühren 22,31 USDT, nach Gebühren 20,19 USDT.
- **HYPE (Krypto, Binance-Kurs), fallend · b/normal**
  - Einstieg 11.12.2026 00:16 UTC. 4 Konten setzten neu auf fallende Kurse, mindestens 3 verlangt (`0x42eb71…272c`, `0x8d393b…0c5a`, `0x9df107…2411`, `0xe5c18c…f5ca`). Beim Folgecheck: Binance-Kurs 59,94000000, Hyperliquid-Kurs 59,84150000 USDT. Stop 62,61214286 USDT aus 3 × ATR (0,89071429), Menge 35,60656155, Einsatz 2’134,26 USDT, geplantes Verlustrisiko 99,51 USDT, Einstiegsgebühr 2,13 USDT.
  - Ausstieg 11.12.2026 07:56 UTC. Kopierte Konten ausgestiegen (a/c: das kopierte Konto, b: Mehrheit nicht mehr gegeben, d: alle drei draussen). Kurs 58,69000000 USDT, Gebühr 2,09 USDT, Ergebnis vor Gebühren 44,51 USDT, nach Gebühren 40,28 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04383000, Hyperliquid-Kurs 0,04377000 USDT. Stop 0,05511000 USDT aus 3 × ATR (0,00188000), Menge 62,11444367, Einsatz 2,72 USDT, geplantes Verlustrisiko 0,71 USDT, Einstiegsgebühr 0,00 USDT.
- **TRUMP (Krypto, Binance-Kurs), fallend · c/vorsichtig**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,74100000, Hyperliquid-Kurs 0,74008000 USDT. Stop 0,81428571 USDT aus 3 × ATR (0,01221429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04383000, Hyperliquid-Kurs 0,04377000 USDT. Stop 0,05511000 USDT aus 3 × ATR (0,00188000), Menge 164,99464130, Einsatz 7,23 USDT, geplantes Verlustrisiko 1,88 USDT, Einstiegsgebühr 0,01 USDT.
- **TRUMP (Krypto, Binance-Kurs), fallend · c/normal**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,74100000, Hyperliquid-Kurs 0,74008000 USDT. Stop 0,81428571 USDT aus 3 × ATR (0,01221429), Menge 0,00000000, Einsatz 0,00 USDT, geplantes Verlustrisiko 0,00 USDT, Einstiegsgebühr 0,00 USDT.
- **STRK (Krypto, Binance-Kurs), fallend · c/aggressiv**
  - Einstieg 11.12.2026 01:21 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,04383000, Hyperliquid-Kurs 0,04377000 USDT. Stop 0,05511000 USDT aus 3 × ATR (0,00188000), Menge 132,90593862, Einsatz 5,83 USDT, geplantes Verlustrisiko 1,51 USDT, Einstiegsgebühr 0,01 USDT.
- **ALGO (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,09790000, Hyperliquid-Kurs 0,09765700 USDT. Stop 0,10565714 USDT aus 3 × ATR (0,00258571), Menge 6’022,54163219, Einsatz 589,61 USDT, geplantes Verlustrisiko 47,94 USDT, Einstiegsgebühr 0,59 USDT.
- **BOME (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00040160, Hyperliquid-Kurs 0,00040100 USDT. Stop 0,00038866 USDT aus 3 × ATR (0,00000431), Menge 3’490’883,28691049, Einsatz 1’401,94 USDT, geplantes Verlustrisiko 47,94 USDT, Einstiegsgebühr 1,40 USDT.
- **CC (Krypto, Hyperliquid), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Hyperliquid-Kurs 0,06883800 USDT (Ausführung dort, Gebühr 0,045 % je Seite). Stop 0,07184293 USDT aus 3 × ATR (0,00100164), Menge 15’622,56137844, Einsatz 1’075,43 USDT, geplantes Verlustrisiko 47,93 USDT, Einstiegsgebühr 0,48 USDT.
- **DYM (Krypto, Binance-Kurs), steigend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf steigende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,00864000, Hyperliquid-Kurs 0,00861000 USDT. Stop 0,00834214 USDT aus 3 × ATR (0,00009929), Menge 152’240,43475584, Einsatz 1’315,36 USDT, geplantes Verlustrisiko 47,93 USDT, Einstiegsgebühr 1,32 USDT.
- **FET (Krypto, Binance-Kurs), fallend · a/vorsichtig**
  - Einstieg 11.12.2026 01:16 UTC. 1 Konten setzten neu auf fallende Kurse, mindestens 1 verlangt (`0x42eb71…272c`). Beim Folgecheck: Binance-Kurs 0,08680000, Hyperliquid-Kurs 0,08734400 USDT. Stop 0,09292857 USDT aus 3 × ATR (0,00204286), Menge 5’962,20976991, Einsatz 517,52 USDT, geplantes Verlustrisiko 37,61 USDT, Einstiegsgebühr 0,52 USDT.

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
