# London-Session NQ (H-044)

Paper Trading mit gratis 1-Minuten-Kursen von Yahoo Finance (NQ und ES, Positionen in MNQ) · 25’000.00 USD Startkapital je Variante · London-Session 08:00–12:00 Uhr Londoner Zeit (09:00–13:00 Uhr Schweizer Zeit) · nie über Mittag hinaus.

Letzter Check: 31.12.2026 16:25 (Schweizer Zeit).

## Kontostand

| Variante | Regel | Kontostand | Rendite | Trades | Ziel erreicht | Break-Even | Stop |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ohne-filter | jedes Setup, ohne Musterfilter (Vergleich) | 25’880.70 USD | +3,52% | 9 | 4 | 4 | 0 |
| **Claude Regel Bot** (seit 2026-12-22) | US-Momentum, eigener Einstieg (H-047) | 24’868.00 USD | -0,53% | 1 | – | – | 0 |

Stillgelegt seit 22.12.2026 (keine neuen Trades):

- vorwoche: fand nie genug Muster, darum kein einziger Trade · 25’000.00 USD, 0 Trades
- 3wochen: fand nie genug Muster, darum kein einziger Trade · 25’000.00 USD, 0 Trades
- Claude Regel Bot Trend: kein klarer Vorteil gegenüber dem Claude Regel Bot · 25’000.00 USD, 0 Trades
- Claude Regel Bot Nacht: Nacht-Positionen laufen im Claude Geld Bot · 25’000.00 USD, 0 Trades

## Claude Regel Bot (US-Session, H-047)

Handelt 15:30–22:00 Uhr Schweizer Zeit (US-Börsenzeit) und wird nach Börsenschluss Minute für Minute nachgespielt. Ausgewertete Sessions: 4, letzte: 2026-12-29.

### 2026-12-22 · Claude Regel Bot · Short (Wette auf fallend) · -132.00 USD (-0.23 R)

- **Einstieg:** 22.12.2026 18:30, 1 MNQ zu 27583.75
- **Warum:** Um 18:30 steht NQ bei 27582.50 und damit unter der normalen Schwankung (27625.00; üblich sind bis zu dieser Uhrzeit 0.84 %). Der Kurs fällt stärker als normal, der Bot geht mit. VWAP 27727.68, Not-Stop 146 Punkte entfernt.
- **Ausstieg:** 22.12.2026 19:00 zu 27649.00 – Kurs zurück in der normalen Schwankung oder hinter dem VWAP


## Heutige Session (2026-12-30)

Status: abgeschlossen. Vollständige Setups (Sweep + SMT + BOS): 0.


<details><summary>Beobachtungen des Bots (Sweeps, verworfene Setups)</summary>

- 09:05: Ausbruch statt Sweep: Tief 28077.00 (09:00) – 2 Schlusskurse dahinter.
- 09:43: Sweep von Hoch 28073.00 (09:25): Extrem 28076.75 (3.75 Punkte dahinter), zurück innerhalb um 09:43. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 09:50: Sweep von Hoch 28076.75 (09:43): Extrem 28079.75 (3.00 Punkte dahinter), zurück innerhalb um 09:50. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 09:55: Sweep von Hoch 28079.75 (09:50): Extrem 28080.50 (0.75 Punkte dahinter), zurück innerhalb um 09:55. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 10:12: Sweep von Hoch 28096.25 (10:02): Extrem 28098.75 (2.50 Punkte dahinter), zurück innerhalb um 10:12. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 10:28: Sweep von Hoch 28108.50 (10:25): Extrem 28109.00 (0.50 Punkte dahinter), zurück innerhalb um 10:28. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 10:55: Sweep von Hoch 28123.50 (10:45): Extrem 28124.00 (0.50 Punkte dahinter), zurück innerhalb um 10:55. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 11:11: Sweep von Tief 28090.50 (11:02): Extrem 28088.50 (2.00 Punkte dahinter), zurück innerhalb um 11:11. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 11:53: Ausbruch statt Sweep: Hoch 28111.50 (11:45) – 2 Schlusskurse dahinter.
- 12:13: Sweep von Tief 28095.25 (12:01): Extrem 28094.00 (1.25 Punkte dahinter), zurück innerhalb um 12:13. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 12:29: Sweep von Hoch 28118.25 (12:22): Extrem 28125.00 (6.75 Punkte dahinter), zurück innerhalb um 12:29. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.
- 12:53: Sweep von Hoch 28125.00 (12:28): Extrem 28126.50 (1.50 Punkte dahinter), zurück innerhalb um 12:53. ES-Daten fehlen – keine SMT-Prüfung möglich, kein Setup.

</details>


## Letzte 15 Trades mit Begründung

### 2026-12-30 · ohne-filter · Short (Wette auf fallend) · 217.00 USD (+0.85 R)

- **Einstieg:** 30.12.2026 10:59, 7 MNQ zu 28108.25
- **Warum:** Liquidity Sweep am wichtigen Hoch bei 28123.50 (10:45), Extrem 28124.00, Kurs um 10:55 wieder innerhalb. SMT: ES hat sein entsprechendes Hoch nicht genommen. BOS um 10:58: Schlusskurs 28108.00 unter dem letzten Swing 28108.75, 3 Kerzen nach dem Sweep. Muster «short|BOS nach 3-5 Kerzen|Anlauf <3»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 28108.25, Stop 28124.50 (hinter dem Sweep), Ziel 28092.00 (1:1), Break-Even ab 28100.12 → Stop auf 28107.44.
- **Break-Even:** aktiviert 11:02, Stop auf 28107.44
- **Ausstieg:** 30.12.2026 11:03 zu 28092.00 – Ziel 1:1 erreicht
- **Korrektur:** Nachgetragen: Der Trade wurde am 30.12.2026 live gemacht und geschlossen, aber bei der Schlussabrechnung um 13:10 Uhr wegen fehlender ES-Kurse gelöscht.

### 2026-12-29 · ohne-filter · Long (Kauf) · -3.00 USD (-0.01 R)

- **Einstieg:** 29.12.2026 11:20, 6 MNQ zu 28114.75
- **Warum:** Liquidity Sweep am wichtigen Tief bei 28097.75 (11:12), Extrem 28097.25, Kurs um 11:17 wieder innerhalb. SMT: ES hat sein entsprechendes Tief nicht genommen. BOS um 11:19: Schlusskurs 28115.50 über dem letzten Swing 28114.50, 2 Kerzen nach dem Sweep. Muster «long|BOS nach 0-2 Kerzen|Anlauf <3»: in den Vergleichs-Sessions 1× aufgetreten, Ziel 1:1 in 0% erreicht. Einstieg sofort in der nächsten Kerze zu 28114.75, Stop 28096.75 (hinter dem Sweep), Ziel 28132.75 (1:1), Break-Even ab 28123.75 → Stop auf 28115.65.
- **Break-Even:** aktiviert 11:23, Stop auf 28115.65
- **Ausstieg:** 29.12.2026 11:26 zu 28115.25 – Break-Even-Stop im Plus erreicht (+5 % des Risikos)

### 2026-12-29 · ohne-filter · Short (Wette auf fallend) · 234.00 USD (+0.92 R)

- **Einstieg:** 29.12.2026 09:46, 4 MNQ zu 28222.50
- **Warum:** Liquidity Sweep am wichtigen Hoch bei 28251.25 (09:27), Extrem 28252.00, Kurs um 09:43 wieder innerhalb. SMT: ES hat sein entsprechendes Hoch nicht genommen. BOS um 09:45: Schlusskurs 28223.25 unter dem letzten Swing 28235.75, 2 Kerzen nach dem Sweep. Muster «short|BOS nach 0-2 Kerzen|Anlauf 3+»: ohne Musterfilter gehandelt. Einstieg sofort in der nächsten Kerze zu 28222.50, Stop 28252.50 (hinter dem Sweep), Ziel 28192.50 (1:1), Break-Even ab 28207.50 → Stop auf 28221.00.
- **Break-Even:** aktiviert 10:01, Stop auf 28221.00
- **Ausstieg:** 29.12.2026 10:06 zu 28192.50 – Ziel 1:1 erreicht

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
