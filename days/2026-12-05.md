# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-05 12:54 UTC · Turnier seit 2026-12-02 (2.7 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_032 Kapitulations-Rebound (v2, score) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 2 | H_032 Kapitulations-Rebound (v2, score) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 3 | H_032 Kapitulations-Rebound (v2, score) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 4 | H_033 BTC-Lead-Lag (v2, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 5 | H_033 BTC-Lead-Lag (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 6 | H_033 BTC-Lead-Lag (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 7 | H_035 Funding-Squeeze (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 8 | H_035 Funding-Squeeze (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 9 | H_035 Funding-Squeeze (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 10 | H_034 Volumen-Explosion (v1, fixed) | vorsichtig | 9,946.06 | -0.54 % | 3 | 2 | 33.33 % | 0.01 | 0.32 % | 8.33 | 👻 Backtest: rejected |
| 11 | H_034 Volumen-Explosion (v1, fixed) | normal | 9,824.57 | -1.75 % | 5 | 2 | 20.00 % | 0.01 | 1.32 % | 24.19 | 👻 Backtest: rejected |
| 12 | H_034 Volumen-Explosion (v1, fixed) | aggressiv | 9,712.41 | -2.88 % | 5 | 2 | 0.00 % | 0.00 | 2.20 % | 47.81 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -30.21 % (≙ 6,979.12 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 8.6 %
- H_033: 8.6 %
- H_034: 8.6 %
- H_035: 8.6 %

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_034-vorsichtig · Trade 5: COMP/USDT · Kauf 2026-12-05 12:45 UTC zu 13.5

**Einsatz:** 782.20 USDT, Risiko bis Stop 24.93 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 12:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **70.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.51 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **100 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 70.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 13.490000 (für Bonus: über 20.580000)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.48 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (13.060000, -3.19 %)
- Nachziehender Stop: 2 × ATR (0.650033) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 13.0697 (-3.19 %)

**Status:** noch offen, aktuell 13.36 (-1.04 %)

#### H_034-aggressiv · Trade 7: COMP/USDT · Kauf 2026-12-05 12:45 UTC zu 13.5

**Einsatz:** 3071.68 USDT, Risiko bis Stop 97.91 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 12:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **70.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.51 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **100 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 70.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 13.490000 (für Bonus: über 20.580000)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.48 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (13.060000, -3.19 %)
- Nachziehender Stop: 2 × ATR (0.650033) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 13.0697 (-3.19 %)

**Status:** noch offen, aktuell 13.36 (-1.04 %)

#### H_034-normal · Trade 7: COMP/USDT · Kauf 2026-12-05 12:45 UTC zu 13.5

**Einsatz:** 1547.26 USDT, Risiko bis Stop 49.32 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 12:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **70.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.51 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **100 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 70.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 13.490000 (für Bonus: über 20.580000)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.48 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (13.060000, -3.19 %)
- Nachziehender Stop: 2 × ATR (0.650033) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 13.0697 (-3.19 %)

**Status:** noch offen, aktuell 13.36 (-1.04 %)

#### H_034-aggressiv · Trade 4: STRK/USDT · Kauf 2026-12-05 11:30 UTC zu 0.0401

**Einsatz:** 2816.96 USDT, Risiko bis Stop 99.60 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.61 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **84 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.040160 (für Bonus: über 0.044250)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.038740, -3.54 %)
- Nachziehender Stop: 2 × ATR (0.002288) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0386821 (-3.54 %)

**Verkauf:** 2026-12-05 12:30 UTC zu 0.03943 (-1.67 %) → **-52.65 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 4: STRK/USDT · Kauf 2026-12-05 11:30 UTC zu 0.04009

**Einsatz:** 1409.75 USDT, Risiko bis Stop 49.85 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.61 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **84 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.040160 (für Bonus: über 0.044250)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.038740, -3.54 %)
- Nachziehender Stop: 2 × ATR (0.002288) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0386725 (-3.54 %)

**Verkauf:** 2026-12-05 12:30 UTC zu 0.03943 (-1.65 %) → **-26.01 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 4: STRK/USDT · Kauf 2026-12-05 11:30 UTC zu 0.0401

**Einsatz:** 706.17 USDT, Risiko bis Stop 24.97 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.61 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **84 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.040160 (für Bonus: über 0.044250)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.038740, -3.54 %)
- Nachziehender Stop: 2 × ATR (0.002288) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0386821 (-3.54 %)

**Verkauf:** 2026-12-05 12:30 UTC zu 0.03943 (-1.67 %) → **-13.20 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 6: COMP/USDT · Kauf 2026-12-05 11:45 UTC zu 13.47

**Einsatz:** 4513.26 USDT, Risiko bis Stop 93.75 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **165.5×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.04 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **100 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 165.5× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 13.480000 (für Bonus: über 20.580000)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (13.200000, -2.08 %)
- Nachziehender Stop: 2 × ATR (0.667187) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 13.1902 (-2.08 %)

**Verkauf:** 2026-12-05 12:15 UTC zu 13.31 (-1.19 %) → **-62.58 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 6: COMP/USDT · Kauf 2026-12-05 11:47 UTC zu 13.56

**Einsatz:** 2395.25 USDT, Risiko bis Stop 49.75 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **165.5×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.04 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **100 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 165.5× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 13.480000 (für Bonus: über 20.580000)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (13.200000, -2.08 %)
- Nachziehender Stop: 2 × ATR (0.667187) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 13.2783 (-2.08 %)

**Verkauf:** 2026-12-05 11:50 UTC zu 13.29 (-1.99 %) → **-52.44 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-aggressiv · Trade 5: ALGO/USDT · Kauf 2026-12-05 11:30 UTC zu 0.1053

**Einsatz:** 2838.15 USDT, Risiko bis Stop 99.63 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.64 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **97 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.105400 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.101700, -3.51 %)
- Nachziehender Stop: 2 × ATR (0.005187) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.101604 (-3.51 %)

**Verkauf:** 2026-12-05 11:45 UTC zu 0.1046 (-0.66 %) → **-24.52 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 5: ALGO/USDT · Kauf 2026-12-05 11:30 UTC zu 0.1053

**Einsatz:** 1420.81 USDT, Risiko bis Stop 49.88 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.64 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **97 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.105400 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.101700, -3.51 %)
- Nachziehender Stop: 2 × ATR (0.005187) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.101604 (-3.51 %)

**Verkauf:** 2026-12-05 11:45 UTC zu 0.1046 (-0.66 %) → **-12.28 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 3: ACT/USDT · Kauf 2026-12-05 11:17 UTC zu 0.00907

**Einsatz:** 2469.20 USDT, Risiko bis Stop 99.30 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.25 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **92 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.009200 (für Bonus: über 0.012980)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.008830, -4.02 %)
- Nachziehender Stop: 2 × ATR (0.000548) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00870523 (-4.02 %)

**Status:** noch offen, aktuell 0.00898 (-0.99 %)

#### H_034-normal · Trade 3: ACT/USDT · Kauf 2026-12-05 11:15 UTC zu 0.00915

**Einsatz:** 1239.61 USDT, Risiko bis Stop 49.85 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.25 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **92 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.009200 (für Bonus: über 0.012980)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.008830, -4.02 %)
- Nachziehender Stop: 2 × ATR (0.000548) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00878201 (-4.02 %)

**Status:** noch offen, aktuell 0.00898 (-1.86 %)

#### H_034-vorsichtig · Trade 3: ACT/USDT · Kauf 2026-12-05 11:15 UTC zu 0.00915

**Einsatz:** 621.16 USDT, Risiko bis Stop 24.98 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 11:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.25 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **92 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.009200 (für Bonus: über 0.012980)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.51 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.008830, -4.02 %)
- Nachziehender Stop: 2 × ATR (0.000548) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00878201 (-4.02 %)

**Status:** noch offen, aktuell 0.00898 (-1.86 %)

#### H_034-vorsichtig · Trade 2: ALGO/USDT · Kauf 2026-12-05 10:15 UTC zu 0.1022

**Einsatz:** 911.62 USDT, Risiko bis Stop 25.00 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 10:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.20 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **88 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.102100 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.88 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.099300, -2.74 %)
- Nachziehender Stop: 2 × ATR (0.004810) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0993973 (-2.74 %)

**Verkauf:** 2026-12-05 10:30 UTC zu 0.1003 (-1.86 %) → **-18.75 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 2: ALGO/USDT · Kauf 2026-12-05 10:17 UTC zu 0.1024

**Einsatz:** 1823.33 USDT, Risiko bis Stop 50.00 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 10:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.20 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **88 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.102100 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.88 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.099300, -2.74 %)
- Nachziehender Stop: 2 × ATR (0.004810) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0995918 (-2.74 %)

**Verkauf:** 2026-12-05 10:30 UTC zu 0.1003 (-2.05 %) → **-41.00 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

