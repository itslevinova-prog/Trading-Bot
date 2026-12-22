# London-Session NQ (H-044)

Paper Trading mit gratis 1-Minuten-Kursen von Yahoo Finance (NQ und ES, Positionen in MNQ) · 25’000.00 USD Startkapital je Variante · London-Session 08:00–12:00 Uhr Londoner Zeit (09:00–13:00 Uhr Schweizer Zeit) · nie über Mittag hinaus.

Letzter Check: 22.12.2026 13:10 (Schweizer Zeit).

## Kontostand

| Variante | Regel | Kontostand | Rendite | Trades | Ziel erreicht | Break-Even | Stop |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie in der Vorlage) | 25’000.00 USD | +0,00% | 0 | 0 | 0 | 0 |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 25’000.00 USD | +0,00% | 0 | 0 | 0 | 0 |
| ohne-filter | jedes Setup, ohne Musterfilter (Vergleich) | 25’432.70 USD | +1,73% | 6 | 2 | 3 | 0 |
| **Claude Regel Bot** (seit 2026-12-22) | US-Momentum, eigener Einstieg (H-047) | 25’000.00 USD | +0,00% | 0 | – | – | 0 |
| **Claude Regel Bot Trend** (seit 2026-12-22) | wie Claude Regel Bot, aber nur in Richtung des 50-Tage-Trends | 25’000.00 USD | +0,00% | 0 | – | – | 0 |
| **Claude Regel Bot Nacht** (seit 2026-12-23) | wie Claude Regel Bot, zusätzlich über Nacht Long, solange NQ über dem 200-Tage-Schnitt schliesst | 25’000.00 USD | +0,00% | 0 | – | – | 0 |

## Claude Regel Bot (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 0, letzte: noch keine.


## Claude Regel Bot Trend (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 0, letzte: noch keine.


## Claude Regel Bot Nacht (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 0, letzte: noch keine.


## Heutige Session (2026-12-22)

Status: abgeschlossen. Vollständige Setups (Sweep + SMT + BOS): 2.

- 09:53 · vorwoche · Long (Kauf) · long|BOS nach 0-2 Kerzen|Anlauf <3 · ⏭️ Muster nicht zuverlässig genug (Vergleichs-Sessions: 2×, Ziel in 50%; nötig ≥ 5× und ≥ 55%)
- 10:34 · vorwoche · Short (Wette auf fallend) · short|BOS nach 6+ Kerzen|Anlauf 3+ · ⏭️ Muster nicht zuverlässig genug (Vergleichs-Sessions: nie; nötig ≥ 5× und ≥ 55%)
- 09:53 · 3wochen · Long (Kauf) · long|BOS nach 0-2 Kerzen|Anlauf <3 · ⏭️ Muster nicht zuverlässig genug (Vergleichs-Sessions: 2×, Ziel in 50%; nötig ≥ 5× und ≥ 55%)
- 10:34 · 3wochen · Short (Wette auf fallend) · short|BOS nach 6+ Kerzen|Anlauf 3+ · ⏭️ Muster nicht zuverlässig genug (Vergleichs-Sessions: nie; nötig ≥ 5× und ≥ 55%)
- 09:53 · ohne-filter · Long (Kauf) · long|BOS nach 0-2 Kerzen|Anlauf <3 · ✅ gehandelt
- 10:34 · ohne-filter · Short (Wette auf fallend) · short|BOS nach 6+ Kerzen|Anlauf 3+ · ✅ gehandelt

<details><summary>Beobachtungen des Bots (Sweeps, verworfene Setups)</summary>

- 09:36: Sweep von Tief 27893.00 (09:02): Extrem 27891.00 (2.00 Punkte dahinter), zurück innerhalb um 09:36. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs über 27927.00.
- 09:44: Setup verworfen: Kurs ging über das Sweep-Extrem 27891.00 hinaus.
- 09:51: Sweep von Tief 27877.75 (09:46): Extrem 27877.50 (0.25 Punkte dahinter), zurück innerhalb um 09:51. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs über 27896.00.
- 10:25: Ausbruch statt Sweep: Hoch 27934.00 (10:10) – 2 Schlusskurse dahinter.
- 10:25: Sweep von Hoch 27948.25 (09:17): Extrem 27949.75 (1.50 Punkte dahinter), zurück innerhalb um 10:25. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs unter 27907.00.
- 10:48: Ausbruch statt Sweep: Tief 27875.50 (10:00) – 2 Schlusskurse dahinter.
- 11:03: Sweep von Tief 27855.00 (10:50): Extrem 27853.25 (1.75 Punkte dahinter), zurück innerhalb um 11:03. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs über 27892.50.
- 11:06: Sweep von Tief 27853.25 (11:03): Extrem 27849.50 (3.75 Punkte dahinter), zurück innerhalb um 11:06. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 11:06: Setup verworfen: Kurs ging über das Sweep-Extrem 27853.25 hinaus.
- 11:10: Ausbruch statt Sweep: Tief 27849.50 (11:06) – 2 Schlusskurse dahinter.
- 11:19: Sweep von Tief 27841.75 (11:11): Extrem 27829.00 (12.75 Punkte dahinter), zurück innerhalb um 11:19. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 12:38: Ausbruch statt Sweep: Tief 27838.50 (12:26) – 2 Schlusskurse dahinter.
- 12:38: Sweep von Tief 27829.00 (11:19): Extrem 27822.00 (7.00 Punkte dahinter), zurück innerhalb um 12:38. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs über 27851.00.
- 12:53: Setup verfallen: kein BOS innerhalb von 15 Kerzen nach dem Sweep.
- 12:59: Sweep von Tief 27822.00 (12:38): Extrem 27820.50 (1.50 Punkte dahinter), zurück innerhalb um 12:59. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs über 27841.50.

</details>

### Gelernte Muster

Vergleichs-Sessions: 2026-12-01, 2026-12-02, 2026-12-03, 2026-12-04, 2026-12-08, 2026-12-09, 2026-12-10, 2026-12-11, 2026-12-15, 2026-12-16, 2026-12-17, 2026-12-18. Ein Muster wird nur gehandelt, wenn es mindestens 5× vorkam und in mindestens 55% der Fälle das Ziel 1:1 erreichte.

**vorwoche:** 3 Setups in 2 Mustern

| Muster | Anzahl | Ziel | Break-Even | Stop | Trefferquote | Handelbar |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 2 | 1 | 1 | 0 | 50% | nein |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 1 | 0 | 0 | 0 | 0% | nein |

**3wochen:** 6 Setups in 4 Mustern

| Muster | Anzahl | Ziel | Break-Even | Stop | Trefferquote | Handelbar |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| short|BOS nach 3-5 Kerzen|Anlauf 3+ | 2 | 0 | 1 | 1 | 0% | nein |
| long|BOS nach 0-2 Kerzen|Anlauf <3 | 2 | 1 | 1 | 0 | 50% | nein |
| short|BOS nach 3-5 Kerzen|Anlauf <3 | 1 | 0 | 1 | 0 | 0% | nein |
| long|BOS nach 3-5 Kerzen|Anlauf <3 | 1 | 0 | 0 | 0 | 0% | nein |


## Letzte 15 Trades mit Begründung

### 2026-12-22 · ohne-filter · Short (Wette auf fallend) · 169.00 USD (+0.67 R)

- **Einstieg:** 22.12.2026 10:34, 2 MNQ zu 27907.25
- **Warum:** Liquidity Sweep am wichtigen Hoch bei 27948.25 (09:17), Extrem 27949.75, Kurs um 10:25 wieder innerhalb. SMT: ES hat sein entsprechendes Hoch nicht genommen. BOS um 10:33: Schlusskurs 27906.75 unter dem letzten Swing 27907.00, 8 Kerzen nach dem Sweep. Muster «short|BOS nach 6+ Kerzen|Anlauf 3+»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 27907.25, Stop 27950.25 (hinter dem Sweep), Ziel 27864.25 (1:1), Break-Even ab 27885.75 → Stop auf 27905.10.
- **Break-Even:** aktiviert 10:40, Stop auf 27905.10
- **Ausstieg:** 22.12.2026 10:49 zu 27864.25 – Ziel 1:1 erreicht

### 2026-12-22 · ohne-filter · Long (Kauf) · -1.05 USD (-0.00 R)

- **Einstieg:** 22.12.2026 09:53, 6 MNQ zu 27895.25
- **Warum:** Liquidity Sweep am wichtigen Tief bei 27877.75 (09:46), Extrem 27877.50, Kurs um 09:51 wieder innerhalb. SMT: ES hat sein entsprechendes Tief nicht genommen. BOS um 09:52: Schlusskurs 27896.50 über dem letzten Swing 27896.00, 1 Kerzen nach dem Sweep. Muster «long|BOS nach 0-2 Kerzen|Anlauf <3»: in den Vergleichs-Sessions 2× aufgetreten, Ziel 1:1 in 50% erreicht. Einstieg sofort in der nächsten Kerze zu 27895.25, Stop 27877.00 (hinter dem Sweep), Ziel 27913.50 (1:1), Break-Even ab 27904.38 → Stop auf 27896.16.
- **Break-Even:** aktiviert 09:57, Stop auf 27896.16
- **Ausstieg:** 22.12.2026 10:00 zu 27895.91 – Break-Even-Stop im Plus erreicht (+5 % des Risikos)

### 2026-12-21 · ohne-filter · Short (Wette auf fallend) · -2.45 USD (-0.01 R)

- **Einstieg:** 21.12.2026 09:52, 7 MNQ zu 28286.50
- **Warum:** Liquidity Sweep am wichtigen Hoch bei 28301.25 (09:41), Extrem 28302.50, Kurs um 09:45 wieder innerhalb. SMT: ES hat sein entsprechendes Hoch nicht genommen. BOS um 09:51: Schlusskurs 28287.75 unter dem letzten Swing 28290.50, 6 Kerzen nach dem Sweep. Muster «short|BOS nach 6+ Kerzen|Anlauf <3»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 28286.50, Stop 28303.00 (hinter dem Sweep), Ziel 28270.00 (1:1), Break-Even ab 28278.25 → Stop auf 28285.67.
- **Break-Even:** aktiviert 09:53, Stop auf 28285.67
- **Ausstieg:** 21.12.2026 09:58 zu 28285.92 – Break-Even-Stop im Plus erreicht (+5 % des Risikos)

### 2026-12-17 · ohne-filter · Long (Kauf) · 33.00 USD (+0.13 R)

- **Einstieg:** 17.12.2026 12:50, 2 MNQ zu 27020.75
- **Warum:** Liquidity Sweep am wichtigen Tief bei 26965.50 (12:41), Extrem 26963.50, Kurs um 12:44 wieder innerhalb. SMT: ES hat sein entsprechendes Tief nicht genommen. BOS um 12:49: Schlusskurs 27021.75 über dem letzten Swing 27004.25, 5 Kerzen nach dem Sweep. Muster «long|BOS nach 3-5 Kerzen|Anlauf <3»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 27020.75, Stop 26963.00 (hinter dem Sweep), Ziel 27078.50 (1:1), Break-Even ab 27049.62 → Stop auf 27023.64.
- **Break-Even:** nicht erreicht
- **Ausstieg:** 17.12.2026 13:00 zu 27029.75 – Ende der London-Session: Position geschlossen

### 2026-12-16 · ohne-filter · Long (Kauf) · 4.20 USD (+0.02 R)

- **Einstieg:** 16.12.2026 09:02, 4 MNQ zu 26261.50
- **Warum:** Liquidity Sweep am wichtigen Tief bei 26235.25 (08:03), Extrem 26231.50, Kurs um 09:01 wieder innerhalb. SMT: ES hat sein entsprechendes Tief nicht genommen. BOS um 09:01: Schlusskurs 26260.75 über dem letzten Swing 26254.75, 0 Kerzen nach dem Sweep. Muster «long|BOS nach 0-2 Kerzen|Anlauf <3»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 26261.50, Stop 26231.00 (hinter dem Sweep), Ziel 26292.00 (1:1), Break-Even ab 26276.75 → Stop auf 26263.03.
- **Break-Even:** aktiviert 09:07, Stop auf 26263.03
- **Ausstieg:** 16.12.2026 09:21 zu 26262.78 – Break-Even-Stop im Plus erreicht (+5 % des Risikos)

### 2026-12-15 · ohne-filter · Long (Kauf) · 230.00 USD (+0.92 R)

- **Einstieg:** 15.12.2026 11:55, 4 MNQ zu 26369.75
- **Warum:** Liquidity Sweep am wichtigen Tief bei 26342.75 (11:45), Extrem 26340.75, Kurs um 11:52 wieder innerhalb. SMT: ES hat sein entsprechendes Tief nicht genommen. BOS um 11:54: Schlusskurs 26369.50 über dem letzten Swing 26365.00, 2 Kerzen nach dem Sweep. Muster «long|BOS nach 0-2 Kerzen|Anlauf <3»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 26369.75, Stop 26340.25 (hinter dem Sweep), Ziel 26399.25 (1:1), Break-Even ab 26384.50 → Stop auf 26371.22.
- **Break-Even:** aktiviert 11:58, Stop auf 26371.22
- **Ausstieg:** 15.12.2026 12:01 zu 26399.25 – Ziel 1:1 erreicht

## Regeln

1. Nur London-Session, nur 1-Minuten-Kerzen. Ein Swing-Hoch/-Tief braucht 2 Kerzen links und rechts.
2. Wichtiges Level: Swing, der zugleich Extrem der letzten 20 Kerzen ist und mindestens durchschnittliches Volumen hat (Annahme).
3. Sweep: Docht mindestens 1 Tick hinter das Level, Schlusskurs innerhalb von 3 Kerzen wieder davor. 2 Schlusskurse dahinter = Ausbruch.
4. SMT: Nur wenn ES sein entsprechendes Hoch/Tief im selben Moment nicht genommen hat.
5. BOS: Eine 1-Minuten-Kerze schliesst hinter dem letzten Swing (innerhalb von 15 Kerzen). Einstieg sofort mit der nächsten Kerze.
6. Stop 2 Ticks hinter dem Sweep-Extrem, Ziel 1:1. Stop-Abstand 5–100 Punkte, sonst kein Trade.
7. Läuft der Kurs mehr als 50 % Richtung Ziel, wandert der Stop auf Einstieg + 5 % des Stop-Abstands.
8. Risiko 1% pro Trade, max. 3 Trades und 1 Position gleichzeitig, Tagesverlust max. 2%. Datei `ldn-nq/STOP` = Not-Aus für neue Einstiege.
9. Kosten: 1 Tick Slippage je Markt-Ausführung, 0.75 USD Kommission je Kontrakt und Ausführung.
