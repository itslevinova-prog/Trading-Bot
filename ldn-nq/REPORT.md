# London-Session NQ (H-044)

Paper Trading mit gratis 1-Minuten-Kursen von Yahoo Finance (NQ und ES, Positionen in MNQ) · 25’000.00 USD Startkapital je Variante · London-Session 08:00–12:00 Uhr Londoner Zeit (09:00–13:00 Uhr Schweizer Zeit) · nie über Mittag hinaus.

Letzter Check: 22.12.2026 07:35 (Schweizer Zeit).

## Kontostand

| Variante | Regel | Kontostand | Rendite | Trades | Ziel erreicht | Break-Even | Stop |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| vorwoche | Muster aus Di–Fr der Vorwoche (wie in der Vorlage) | 25’000.00 USD | +0,00% | 0 | 0 | 0 | 0 |
| 3wochen | Muster aus Di–Fr der letzten 3 Wochen | 25’000.00 USD | +0,00% | 0 | 0 | 0 | 0 |
| ohne-filter | jedes Setup, ohne Musterfilter (Vergleich) | 25’264.75 USD | +1,06% | 4 | 1 | 2 | 0 |
| **Claude Regel Bot** (seit 2026-12-22) | US-Momentum, eigener Einstieg (H-047) | 25’000.00 USD | +0,00% | 0 | – | – | 0 |
| **Claude Regel Bot Trend** (seit 2026-12-22) | wie Claude Regel Bot, aber nur in Richtung des 50-Tage-Trends | 25’000.00 USD | +0,00% | 0 | – | – | 0 |
| **Claude Regel Bot Nacht** (seit 2026-12-23) | wie Claude Regel Bot, zusätzlich über Nacht Long, solange NQ über dem 200-Tage-Schnitt schliesst | 25’000.00 USD | +0,00% | 0 | – | – | 0 |

## Claude Regel Bot (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 0, letzte: noch keine.


## Claude Regel Bot Trend (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 0, letzte: noch keine.


## Claude Regel Bot Nacht (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 0, letzte: noch keine.


## Heutige Session (2026-12-21)

Status: abgeschlossen. Vollständige Setups (Sweep + SMT + BOS): 1.

- 09:52 · vorwoche · Short (Wette auf fallend) · short|BOS nach 6+ Kerzen|Anlauf <3 · ⏭️ Muster nicht zuverlässig genug (Vergleichs-Sessions: nie; nötig ≥ 5× und ≥ 55%)
- 09:52 · 3wochen · Short (Wette auf fallend) · short|BOS nach 6+ Kerzen|Anlauf <3 · ⏭️ Muster nicht zuverlässig genug (Vergleichs-Sessions: nie; nötig ≥ 5× und ≥ 55%)
- 09:52 · ohne-filter · Short (Wette auf fallend) · short|BOS nach 6+ Kerzen|Anlauf <3 · ✅ gehandelt

<details><summary>Beobachtungen des Bots (Sweeps, verworfene Setups)</summary>

- 09:04: Sweep von Hoch 28320.00 (08:15): Extrem 28326.25 (6.25 Punkte dahinter), zurück innerhalb um 09:04. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 09:22: Sweep von Tief 28271.00 (08:43): Extrem 28270.25 (0.75 Punkte dahinter), zurück innerhalb um 09:22. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 09:23: Sweep von Tief 28273.50 (09:19): Extrem 28270.00 (3.50 Punkte dahinter), zurück innerhalb um 09:23. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 09:45: Sweep von Hoch 28301.25 (09:41): Extrem 28302.50 (1.25 Punkte dahinter), zurück innerhalb um 09:45. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs unter 28290.50.
- 10:21: Sweep von Hoch 28308.25 (10:14): Extrem 28310.25 (2.00 Punkte dahinter), zurück innerhalb um 10:21. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs unter 28280.25.
- 10:31: Setup verworfen: Kurs ging über das Sweep-Extrem 28310.25 hinaus.
- 10:39: Ausbruch statt Sweep: Hoch 28326.25 (09:04) – 2 Schlusskurse dahinter.
- 10:39: Ausbruch statt Sweep: Hoch 28320.25 (10:34) – 2 Schlusskurse dahinter.
- 11:06: Sweep von Tief 28297.50 (11:02): Extrem 28296.75 (0.75 Punkte dahinter), zurück innerhalb um 11:06. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 12:13: Sweep von Tief 28260.75 (09:27): Extrem 28257.25 (3.50 Punkte dahinter), zurück innerhalb um 12:13. SMT-Divergenz mit ES bestätigt. Warte auf BOS: Schlusskurs über 28293.00.
- 12:28: Setup verfallen: kein BOS innerhalb von 15 Kerzen nach dem Sweep.
- 12:52: Sweep von Hoch 28304.00 (12:45): Extrem 28312.50 (8.50 Punkte dahinter), zurück innerhalb um 12:52. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.
- 12:58: Sweep von Hoch 28313.00 (12:54): Extrem 28314.00 (1.00 Punkte dahinter), zurück innerhalb um 12:58. ES hat sein Level ebenfalls genommen – keine SMT-Divergenz, kein Setup.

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
