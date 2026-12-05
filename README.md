# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-05 00:50 UTC · Turnier seit 2026-12-02 (2.2 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_034 Volumen-Explosion (v1, fixed) | aggressiv | 10,191.89 | +1.92 % | 7 | 1 | 71.43 % | 1.96 | 2.01 % | 43.48 | 👻 Backtest: rejected |
| 2 | H_034 Volumen-Explosion (v1, fixed) | normal | 10,068.93 | +0.69 % | 7 | 1 | 57.14 % | 1.62 | 1.12 % | 21.45 | 👻 Backtest: rejected |
| 3 | H_032 Kapitulations-Rebound (v2, score) | aggressiv | 10,048.77 | +0.49 % | 0 | 1 | – | – | 0.00 % | 5.08 | 👻 Backtest: rejected |
| 4 | H_032 Kapitulations-Rebound (v2, score) | normal | 10,024.77 | +0.25 % | 0 | 1 | – | – | 0.00 % | 2.54 | 👻 Backtest: rejected |
| 5 | H_034 Volumen-Explosion (v1, fixed) | vorsichtig | 10,017.74 | +0.18 % | 6 | 0 | 50.00 % | 1.33 | 0.54 % | 8.15 | 👻 Backtest: rejected |
| 6 | H_032 Kapitulations-Rebound (v2, score) | vorsichtig | 10,011.02 | +0.11 % | 0 | 1 | – | – | 0.00 % | 1.27 | 👻 Backtest: rejected |
| 7 | H_033 BTC-Lead-Lag (v2, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 8 | H_033 BTC-Lead-Lag (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 9 | H_033 BTC-Lead-Lag (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 10 | H_035 Funding-Squeeze (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 11 | H_035 Funding-Squeeze (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 12 | H_035 Funding-Squeeze (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -25.17 % (≙ 7,483.02 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 10.6 %
- H_033: 10.6 %
- H_034: 10.6 %
- H_035: 10.6 %

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_034-aggressiv · Trade 7: ZRO/USDT · Kauf 2026-12-05 00:00 UTC zu 0.701

**Einsatz:** 2703.76 USDT, Risiko bis Stop 100.28 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **30.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.04 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **96 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 30.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.701000 (für Bonus: über 1.860000)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.13 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.675000, -3.71 %)
- Nachziehender Stop: 2 × ATR (0.056002) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.675 (-3.71 %)

**Verkauf:** 2026-12-05 00:45 UTC zu 0.723 (+3.14 %) → **+79.36 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 3: STRK/USDT · Kauf 2026-12-04 23:30 UTC zu 0.03113

**Einsatz:** 1954.21 USDT, Risiko bis Stop 98.06 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **14.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+5.10 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **89 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 14.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.031090 (für Bonus: über 0.044680)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029530, -5.02 %)
- Nachziehender Stop: 2 × ATR (0.002176) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.029568 (-5.02 %)

**Verkauf:** 2026-12-05 00:45 UTC zu 0.03443 (+10.60 %) → **+203.04 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 7: ZRO/USDT · Kauf 2026-12-05 00:00 UTC zu 0.702

**Einsatz:** 1346.53 USDT, Risiko bis Stop 49.94 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **30.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.04 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **96 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 30.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.701000 (für Bonus: über 1.860000)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.13 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.675000, -3.71 %)
- Nachziehender Stop: 2 × ATR (0.056002) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.675963 (-3.71 %)

**Verkauf:** 2026-12-05 00:45 UTC zu 0.722 (+2.85 %) → **+35.63 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 6: ZRO/USDT · Kauf 2026-12-05 00:12 UTC zu 0.716

**Einsatz:** 672.50 USDT, Risiko bis Stop 24.94 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **30.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.04 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **96 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 30.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.701000 (für Bonus: über 1.860000)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.13 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.675000, -3.71 %)
- Nachziehender Stop: 2 × ATR (0.056002) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.689444 (-3.71 %)

**Verkauf:** 2026-12-05 00:45 UTC zu 0.722 (+0.84 %) → **+4.28 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 4: STRK/USDT · Kauf 2026-12-04 23:30 UTC zu 0.03112

**Einsatz:** 985.64 USDT, Risiko bis Stop 49.46 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **14.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+5.10 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **89 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 14.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.031090 (für Bonus: über 0.044680)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029530, -5.02 %)
- Nachziehender Stop: 2 × ATR (0.002176) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0295585 (-5.02 %)

**Verkauf:** 2026-12-05 00:45 UTC zu 0.03443 (+10.64 %) → **+102.76 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 4: STRK/USDT · Kauf 2026-12-04 23:30 UTC zu 0.03112

**Einsatz:** 495.53 USDT, Risiko bis Stop 24.86 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **14.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+5.10 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **89 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 14.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.031090 (für Bonus: über 0.044680)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029530, -5.02 %)
- Nachziehender Stop: 2 × ATR (0.002176) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0295585 (-5.02 %)

**Verkauf:** 2026-12-05 00:45 UTC zu 0.03444 (+10.67 %) → **+51.82 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 8: 牛来/USDT · Kauf 2026-12-05 00:30 UTC zu 0.03108

**Einsatz:** 2187.94 USDT, Risiko bis Stop 103.01 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 00:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.62 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **92 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.031010 (für Bonus: über 0.067530)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.13 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029550, -4.71 %)
- Nachziehender Stop: 2 × ATR (0.002929) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0296167 (-4.71 %)

**Status:** noch offen, aktueller Preis nicht verfügbar

#### H_034-normal · Trade 8: 牛来/USDT · Kauf 2026-12-05 00:30 UTC zu 0.03107

**Einsatz:** 1075.80 USDT, Risiko bis Stop 50.65 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 00:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.62 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **92 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.031010 (für Bonus: über 0.067530)
- ➖ BTC in der letzten Stunde nicht gefallen: -1.13 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029550, -4.71 %)
- Nachziehender Stop: 2 × ATR (0.002929) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0296072 (-4.71 %)

**Status:** noch offen, aktueller Preis nicht verfügbar

#### H_034-aggressiv · Trade 4: ALGO/USDT · Kauf 2026-12-04 23:30 UTC zu 0.0973

**Einsatz:** 1449.58 USDT, Risiko bis Stop 97.92 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **72.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+6.43 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **97 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 72.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.097700 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.091100, -6.76 %)
- Nachziehender Stop: 2 × ATR (0.005627) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.090727 (-6.76 %)

**Verkauf:** 2026-12-05 00:09 UTC zu 0.1017 (+4.52 %) → **+62.59 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-vorsichtig · Trade 5: ALGO/USDT · Kauf 2026-12-04 23:30 UTC zu 0.0973

**Einsatz:** 367.99 USDT, Risiko bis Stop 24.86 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **72.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+6.43 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **97 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 72.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.097700 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.091100, -6.76 %)
- Nachziehender Stop: 2 × ATR (0.005627) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.090727 (-6.76 %)

**Verkauf:** 2026-12-05 00:09 UTC zu 0.1017 (+4.52 %) → **+15.89 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-normal · Trade 5: ALGO/USDT · Kauf 2026-12-04 23:30 UTC zu 0.0973

**Einsatz:** 731.60 USDT, Risiko bis Stop 49.42 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **72.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+6.43 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **97 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 72.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.097700 (für Bonus: über 0.110900)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.091100, -6.76 %)
- Nachziehender Stop: 2 × ATR (0.005627) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.090727 (-6.76 %)

**Verkauf:** 2026-12-05 00:09 UTC zu 0.102 (+4.83 %) → **+33.84 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-normal · Trade 6: XLM/USDT · Kauf 2026-12-04 23:30 UTC zu 0.1027

**Einsatz:** 1490.18 USDT, Risiko bis Stop 49.43 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **26.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.43 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **83 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 26.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.102500 (für Bonus: über 0.169100)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.099100, -3.32 %)
- Nachziehender Stop: 2 × ATR (0.004469) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0992934 (-3.32 %)

**Verkauf:** 2026-12-05 00:00 UTC zu 0.1035 (+0.78 %) → **+8.62 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 6: HBAR/USDT · Kauf 2026-12-04 23:30 UTC zu 0.04331

**Einsatz:** 2389.67 USDT, Risiko bis Stop 97.86 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **28.4×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.25 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **86 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 28.4× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.043220 (für Bonus: über 0.073620)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.041450, -4.10 %)
- Nachziehender Stop: 2 × ATR (0.002291) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0415363 (-4.10 %)

**Verkauf:** 2026-12-05 00:00 UTC zu 0.04395 (+1.48 %) → **+30.50 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 5: XLM/USDT · Kauf 2026-12-04 23:30 UTC zu 0.1027

**Einsatz:** 2953.14 USDT, Risiko bis Stop 97.96 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **26.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.43 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **83 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 26.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.102500 (für Bonus: über 0.169100)
- ➖ BTC in der letzten Stunde nicht gefallen: -4.28 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.099100, -3.32 %)
- Nachziehender Stop: 2 × ATR (0.004469) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0992934 (-3.32 %)

**Verkauf:** 2026-12-05 00:00 UTC zu 0.1035 (+0.78 %) → **+17.07 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_032-vorsichtig · Trade 1: LTC/USDT · Kauf 2026-12-04 23:20 UTC zu 33.05

**Einsatz:** 635.22 USDT, Risiko bis Stop 50.04 USDT · Profil vorsichtig · Einsatzmodus score · Bonuspunkte 2 → Faktor ×2.0

**Signalkerze:** 2026-12-04 23:15 UTC · Strategie H-032 Kapitulations-Rebound

**Warum gekauft (Pflichtregeln):**
- ✅ Absturz in 15–60 min, gemessen in ATR vor dem Crash: **-12.3 ATR** (Regel: ≤ −4 ATR)
- ✅ Volumen der Crash-Kerze vs. 24h-Median: **21.6×** (Regel: mindestens 5×)
- ✅ RSI(14, 15m) beim Crash: **9.2** (Regel: unter 10)
- ✅ Rendite der letzten 24 h (Schutz vor Hack/Delisting): **-19.54 %** (Regel: besser als −35 %)
- ✅ Umkehr: 5m-Kerze schliesst über dem Hoch der Vorkerze: **32.870000** (Regel: über 32.790000, innerhalb 1 h nach dem Crash)
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Top 40 nach Handelsvolumen)

**Bonuspunkte:**
- ➖ Ganzer Markt crasht mit: 0 % der Coins (für Bonus: ≥ 30 %)
- ✅ BTC fällt stark: -9.36 % (für Bonus: ≤ −4 % in 1 h)
- ✅ Extrem-Volumen: 21.6× (für Bonus: ≥ 10×)

**Plan zum Ausstieg:**
- Ziel: 50 % des Crash-Wegs zurück (34.330000)
- Stop: Crash-Tief minus 1 ATR (30.280467)
- Zeit-Stop nach 6 Stunden
- Stop-Preis beim Einstieg: 30.4463 (-7.88 %)

**Status:** noch offen, aktuell 33.69 (+1.94 %)


Hinweis: Für 牛来/USDT war kein aktueller Preis abrufbar; offene Positionen dort ohne Bewertung.
