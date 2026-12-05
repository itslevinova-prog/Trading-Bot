# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-05 18:45 UTC · Turnier seit 2026-12-02 (3.0 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_034 Volumen-Explosion (v1, fixed) | vorsichtig | 10,002.62 | +0.03 % | 9 | 0 | 55.56 % | 1.07 | 0.33 % | 14.29 | 👻 Backtest: rejected |
| 2 | H_032 Kapitulations-Rebound (v2, score) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 3 | H_032 Kapitulations-Rebound (v2, score) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 4 | H_032 Kapitulations-Rebound (v2, score) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 5 | H_033 BTC-Lead-Lag (v2, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 6 | H_033 BTC-Lead-Lag (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 7 | H_033 BTC-Lead-Lag (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 8 | H_035 Funding-Squeeze (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 9 | H_035 Funding-Squeeze (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 10 | H_035 Funding-Squeeze (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 11 | H_034 Volumen-Explosion (v1, fixed) | normal | 9,972.91 | -0.27 % | 13 | 0 | 46.15 % | 0.81 | 1.18 % | 38.20 | 👻 Backtest: rejected |
| 12 | H_034 Volumen-Explosion (v1, fixed) | aggressiv | 9,970.26 | -0.30 % | 16 | 0 | 43.75 % | 0.88 | 2.15 % | 79.56 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -27.33 % (≙ 7,267.38 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 7.9 %
- H_033: 7.9 %
- H_034: 7.9 %
- H_035: 7.9 %

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_034-aggressiv · Trade 16: STRK/USDT · Kauf 2026-12-05 18:30 UTC zu 0.04812

**Einsatz:** 3632.96 USDT, Risiko bis Stop 100.75 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 18:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.2×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.39 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **85 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.2× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.047960 (für Bonus: über 0.050330)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.42 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.046630, -2.77 %)
- Nachziehender Stop: 2 × ATR (0.004252) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0467856 (-2.77 %)

**Verkauf:** 2026-12-05 18:45 UTC zu 0.0477 (-0.87 %) → **-38.94 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 9: STRK/USDT · Kauf 2026-12-05 18:30 UTC zu 0.0481

**Einsatz:** 903.96 USDT, Risiko bis Stop 25.07 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 18:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.2×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.39 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **85 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.2× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.047960 (für Bonus: über 0.050330)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.42 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.046630, -2.77 %)
- Nachziehender Stop: 2 × ATR (0.004252) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0467661 (-2.77 %)

**Verkauf:** 2026-12-05 18:45 UTC zu 0.04771 (-0.81 %) → **-9.13 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 13: STRK/USDT · Kauf 2026-12-05 18:30 UTC zu 0.04811

**Einsatz:** 1806.00 USDT, Risiko bis Stop 50.08 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 18:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **8.2×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.39 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **85 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 8.2× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.047960 (für Bonus: über 0.050330)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.42 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.046630, -2.77 %)
- Nachziehender Stop: 2 × ATR (0.004252) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0467758 (-2.77 %)

**Verkauf:** 2026-12-05 18:45 UTC zu 0.04771 (-0.83 %) → **-18.61 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 10: FIL/USDT · Kauf 2026-12-05 17:00 UTC zu 0.3954

**Einsatz:** 3962.02 USDT, Risiko bis Stop 101.10 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 16:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.5×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.22 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **90 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.5× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.395800 (für Bonus: über 0.839200)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.385700, -2.55 %)
- Nachziehender Stop: 2 × ATR (0.014989) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.38531 (-2.55 %)

**Verkauf:** 2026-12-05 18:36 UTC zu 0.3962 (+0.20 %) → **+0.08 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-vorsichtig · Trade 6: FIL/USDT · Kauf 2026-12-05 17:00 UTC zu 0.3952

**Einsatz:** 982.58 USDT, Risiko bis Stop 25.07 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 16:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.5×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.22 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **90 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.5× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.395800 (für Bonus: über 0.839200)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.385700, -2.55 %)
- Nachziehender Stop: 2 × ATR (0.014989) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.385115 (-2.55 %)

**Verkauf:** 2026-12-05 18:36 UTC zu 0.3963 (+0.28 %) → **+0.77 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-normal · Trade 9: FIL/USDT · Kauf 2026-12-05 17:00 UTC zu 0.3954

**Einsatz:** 1972.85 USDT, Risiko bis Stop 50.34 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 16:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.5×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.22 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **90 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.5× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.395800 (für Bonus: über 0.839200)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.385700, -2.55 %)
- Nachziehender Stop: 2 × ATR (0.014989) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.38531 (-2.55 %)

**Verkauf:** 2026-12-05 18:36 UTC zu 0.3975 (+0.53 %) → **+6.52 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-normal · Trade 12: LTC/USDT · Kauf 2026-12-05 17:30 UTC zu 33

**Einsatz:** 1488.70 USDT, Risiko bis Stop 50.48 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 17:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **12.7×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.12 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **86 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 12.7× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 33.030000 (für Bonus: über 53.500000)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (31.910000, -3.39 %)
- Nachziehender Stop: 2 × ATR (1.152332) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 31.881 (-3.39 %)

**Verkauf:** 2026-12-05 18:27 UTC zu 32.11 (-2.70 %) → **-43.09 USDT** · Grund: Stop getroffen (geplanter oder nachgezogener Stop)

#### H_034-normal · Trade 11: ENA/USDT · Kauf 2026-12-05 17:30 UTC zu 0.0892

**Einsatz:** 1325.59 USDT, Risiko bis Stop 50.47 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 17:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.48 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **81 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.089300 (für Bonus: über 0.171800)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.085900, -3.81 %)
- Nachziehender Stop: 2 × ATR (0.003698) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0858038 (-3.81 %)

**Verkauf:** 2026-12-05 18:15 UTC zu 0.0889 (-0.34 %) → **-7.10 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 8: ENA/USDT · Kauf 2026-12-05 17:30 UTC zu 0.0893

**Einsatz:** 660.32 USDT, Risiko bis Stop 25.14 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 17:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.48 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **81 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.089300 (für Bonus: über 0.171800)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.085900, -3.81 %)
- Nachziehender Stop: 2 × ATR (0.003698) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0859 (-3.81 %)

**Verkauf:** 2026-12-05 18:15 UTC zu 0.0889 (-0.45 %) → **-4.28 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 12: ENA/USDT · Kauf 2026-12-05 17:30 UTC zu 0.0893

**Einsatz:** 2672.39 USDT, Risiko bis Stop 101.75 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 17:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.48 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **81 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.089300 (für Bonus: über 0.171800)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.085900, -3.81 %)
- Nachziehender Stop: 2 × ATR (0.003698) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0859 (-3.81 %)

**Verkauf:** 2026-12-05 18:15 UTC zu 0.0889 (-0.45 %) → **-17.30 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 15: XPL/USDT · Kauf 2026-12-05 18:00 UTC zu 0.02724

**Einsatz:** 509.48 USDT, Risiko bis Stop 101.90 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** None UTC · Strategie 

**Warum gekauft (Pflichtregeln):**

**Verkauf:** 2026-12-05 18:00 UTC zu 0.0272 (-0.15 %) → **-1.77 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 14: ALGO/USDT · Kauf 2026-12-05 17:30 UTC zu 0.1281

**Einsatz:** 544.17 USDT, Risiko bis Stop 19.93 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-05 17:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **43.5×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.97 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **94 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 43.5× (für Bonus: ≥ 20×)
- ✅ Bruch des 30-Tage-Hochs: 0.128300 (für Bonus: über 0.126300)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.123600, -3.66 %)
- Nachziehender Stop: 2 × ATR (0.007500) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.123407 (-3.66 %)

**Verkauf:** 2026-12-05 18:00 UTC zu 0.127 (-0.86 %) → **-5.76 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 13: TAO/USDT · Kauf 2026-12-05 17:30 UTC zu 144.2

**Einsatz:** 2765.67 USDT, Risiko bis Stop 101.58 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 17:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **18.0×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.44 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **79 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 18.0× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 144.300000 (für Bonus: über 227.500000)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (139.000000, -3.67 %)
- Nachziehender Stop: 2 × ATR (5.851161) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 138.904 (-3.67 %)

**Verkauf:** 2026-12-05 18:00 UTC zu 143.9 (-0.21 %) → **-11.28 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 10: XPL/USDT · Kauf 2026-12-05 17:00 UTC zu 0.02598

**Einsatz:** 1980.30 USDT, Risiko bis Stop 50.35 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 16:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **9.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.33 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **90 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 9.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.025960 (für Bonus: über 0.060210)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.025300, -2.54 %)
- Nachziehender Stop: 2 × ATR (0.001296) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0253195 (-2.54 %)

**Verkauf:** 2026-12-05 17:15 UTC zu 0.02566 (-1.23 %) → **-28.33 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 11: XPL/USDT · Kauf 2026-12-05 17:00 UTC zu 0.02598

**Einsatz:** 3976.21 USDT, Risiko bis Stop 101.09 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 16:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **9.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.33 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **90 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 9.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.025960 (für Bonus: über 0.060210)
- ✅ BTC in der letzten Stunde nicht gefallen: +2.59 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.025300, -2.54 %)
- Nachziehender Stop: 2 × ATR (0.001296) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0253195 (-2.54 %)

**Verkauf:** 2026-12-05 17:15 UTC zu 0.02564 (-1.31 %) → **-59.94 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

