# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-05 07:07 UTC · Turnier seit 2026-12-02 (2.5 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_034 Volumen-Explosion (v1, fixed) | aggressiv | 10,060.85 | +0.61 % | 16 | 0 | 37.50 % | 1.14 | 2.86 % | 89.54 | 👻 Backtest: rejected |
| 2 | H_034 Volumen-Explosion (v1, fixed) | normal | 10,054.43 | +0.54 % | 13 | 0 | 38.46 % | 1.30 | 1.07 % | 35.08 | 👻 Backtest: rejected |
| 3 | H_034 Volumen-Explosion (v1, fixed) | vorsichtig | 10,034.87 | +0.35 % | 10 | 0 | 40.00 % | 1.48 | 0.53 % | 15.09 | 👻 Backtest: rejected |
| 4 | H_032 Kapitulations-Rebound (v2, score) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 5 | H_032 Kapitulations-Rebound (v2, score) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 6 | H_032 Kapitulations-Rebound (v2, score) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 7 | H_033 BTC-Lead-Lag (v2, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 8 | H_033 BTC-Lead-Lag (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 9 | H_033 BTC-Lead-Lag (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 10 | H_035 Funding-Squeeze (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 11 | H_035 Funding-Squeeze (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 12 | H_035 Funding-Squeeze (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -24.93 % (≙ 7,507.15 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 9.5 %
- H_033: 9.5 %
- H_034: 9.5 %
- H_035: 9.5 %

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_034-normal · Trade 7: TIA/USDT · Kauf 2026-12-05 03:00 UTC zu 0.2342

**Einsatz:** 1264.34 USDT, Risiko bis Stop 50.19 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-05 02:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **35.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.13 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **95 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 35.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.234300 (für Bonus: über 0.480000)
- ✅ BTC in der letzten Stunde nicht gefallen: +1.49 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.225000, -3.97 %)
- Nachziehender Stop: 2 × ATR (0.014524) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.224904 (-3.97 %)

**Verkauf:** 2026-12-05 07:00 UTC zu 0.2348 (+0.26 %) → **+0.71 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_034-aggressiv · Trade 8: TIA/USDT · Kauf 2026-12-05 03:00 UTC zu 0.2343

**Einsatz:** 2193.17 USDT, Risiko bis Stop 87.05 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-05 02:45 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **35.9×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.13 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **95 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ✅ Extrem-Volumen: 35.9× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.234300 (für Bonus: über 0.480000)
- ✅ BTC in der letzten Stunde nicht gefallen: +1.49 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.225000, -3.97 %)
- Nachziehender Stop: 2 × ATR (0.014524) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.225 (-3.97 %)

**Verkauf:** 2026-12-05 07:00 UTC zu 0.2347 (+0.17 %) → **-0.65 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_034-aggressiv · Trade 14: ICP/USDT · Kauf 2026-12-05 05:15 UTC zu 1.539

**Einsatz:** 3032.15 USDT, Risiko bis Stop 72.95 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 05:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.33 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **93 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 1.538000 (für Bonus: über 2.670000)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.99 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (1.501000, -2.41 %)
- Nachziehender Stop: 2 × ATR (0.063205) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 1.50198 (-2.41 %)

**Verkauf:** 2026-12-05 06:45 UTC zu 1.507 (-2.08 %) → **-69.05 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 10: ACT/USDT · Kauf 2026-12-05 06:15 UTC zu 0.0094

**Einsatz:** 1183.59 USDT, Risiko bis Stop 25.16 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 06:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.17 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **83 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.009410 (für Bonus: über 0.012980)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.58 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.009210, -2.13 %)
- Nachziehender Stop: 2 × ATR (0.000716) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00920021 (-2.13 %)

**Verkauf:** 2026-12-05 06:32 UTC zu 0.0092 (-2.13 %) → **-27.52 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-aggressiv · Trade 16: ACT/USDT · Kauf 2026-12-05 06:15 UTC zu 0.00941

**Einsatz:** 4825.73 USDT, Risiko bis Stop 102.57 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 06:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.17 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **83 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.009410 (für Bonus: über 0.012980)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.58 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.009210, -2.13 %)
- Nachziehender Stop: 2 × ATR (0.000716) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00921 (-2.13 %)

**Verkauf:** 2026-12-05 06:32 UTC zu 0.0092 (-2.23 %) → **-117.24 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-normal · Trade 13: ACT/USDT · Kauf 2026-12-05 06:15 UTC zu 0.00941

**Einsatz:** 2389.15 USDT, Risiko bis Stop 50.78 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-05 06:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.17 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **83 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.009410 (für Bonus: über 0.012980)
- ➖ BTC in der letzten Stunde nicht gefallen: -0.58 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.009210, -2.13 %)
- Nachziehender Stop: 2 × ATR (0.000716) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00921 (-2.13 %)

**Verkauf:** 2026-12-05 06:32 UTC zu 0.00921 (-2.13 %) → **-55.51 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-normal · Trade 12: XPL/USDT · Kauf 2026-12-05 05:30 UTC zu 0.02995

**Einsatz:** 1983.08 USDT, Risiko bis Stop 51.04 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 05:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.47 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **82 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.029920 (für Bonus: über 0.065880)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.99 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029150, -2.57 %)
- Nachziehender Stop: 2 × ATR (0.002196) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0291792 (-2.57 %)

**Verkauf:** 2026-12-05 05:44 UTC zu 0.02921 (-2.47 %) → **-52.91 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-vorsichtig · Trade 9: XPL/USDT · Kauf 2026-12-05 05:30 UTC zu 0.02994

**Einsatz:** 980.65 USDT, Risiko bis Stop 25.24 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 05:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.47 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **82 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.029920 (für Bonus: über 0.065880)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.99 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029150, -2.57 %)
- Nachziehender Stop: 2 × ATR (0.002196) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0291695 (-2.57 %)

**Verkauf:** 2026-12-05 05:44 UTC zu 0.02921 (-2.44 %) → **-25.85 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-aggressiv · Trade 15: XPL/USDT · Kauf 2026-12-05 05:30 UTC zu 0.02999

**Einsatz:** 4056.11 USDT, Risiko bis Stop 104.39 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 05:15 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **10.6×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+2.47 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **82 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 10.6× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.029920 (für Bonus: über 0.065880)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.99 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.029150, -2.57 %)
- Nachziehender Stop: 2 × ATR (0.002196) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0292182 (-2.57 %)

**Verkauf:** 2026-12-05 05:43 UTC zu 0.02924 (-2.50 %) → **-109.45 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_034-aggressiv · Trade 13: ACT/USDT · Kauf 2026-12-05 04:45 UTC zu 0.00885

**Einsatz:** 2234.37 USDT, Risiko bis Stop 98.91 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 04:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.26 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **89 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.008810 (für Bonus: über 0.012980)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.26 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.008420, -4.43 %)
- Nachziehender Stop: 2 × ATR (0.000705) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00845823 (-4.43 %)

**Verkauf:** 2026-12-05 05:30 UTC zu 0.00934 (+5.54 %) → **+119.12 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-aggressiv · Trade 10: STRK/USDT · Kauf 2026-12-05 04:15 UTC zu 0.03738

**Einsatz:** 2564.40 USDT, Risiko bis Stop 101.01 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 04:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.52 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **81 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.037320 (für Bonus: über 0.044680)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.26 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.035850, -3.94 %)
- Nachziehender Stop: 2 × ATR (0.002426) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0359076 (-3.94 %)

**Verkauf:** 2026-12-05 05:30 UTC zu 0.0391 (+4.60 %) → **+112.75 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 11: ACT/USDT · Kauf 2026-12-05 04:45 UTC zu 0.00885

**Einsatz:** 1140.99 USDT, Risiko bis Stop 50.51 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 04:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.26 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **89 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.008810 (für Bonus: über 0.012980)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.26 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.008420, -4.43 %)
- Nachziehender Stop: 2 × ATR (0.000705) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00845823 (-4.43 %)

**Verkauf:** 2026-12-05 05:30 UTC zu 0.00934 (+5.54 %) → **+60.83 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-normal · Trade 9: STRK/USDT · Kauf 2026-12-05 04:15 UTC zu 0.03735

**Einsatz:** 1277.62 USDT, Risiko bis Stop 50.32 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 04:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.52 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **81 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.037320 (für Bonus: über 0.044680)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.26 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.035850, -3.94 %)
- Nachziehender Stop: 2 × ATR (0.002426) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.0358788 (-3.94 %)

**Verkauf:** 2026-12-05 05:30 UTC zu 0.03909 (+4.66 %) → **+56.91 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 8: ACT/USDT · Kauf 2026-12-05 04:59 UTC zu 0.00898

**Einsatz:** 568.07 USDT, Risiko bis Stop 25.15 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 04:30 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **11.1×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+4.26 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **89 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 11.1× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.008810 (für Bonus: über 0.012980)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.26 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.008420, -4.43 %)
- Nachziehender Stop: 2 × ATR (0.000705) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.00858247 (-4.43 %)

**Verkauf:** 2026-12-05 05:30 UTC zu 0.00935 (+4.12 %) → **+22.25 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

#### H_034-vorsichtig · Trade 6: STRK/USDT · Kauf 2026-12-05 04:15 UTC zu 0.03737

**Einsatz:** 638.00 USDT, Risiko bis Stop 25.13 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-05 04:00 UTC · Strategie H-034 Volumen-Explosion

**Warum gekauft (Pflichtregeln):**
- ✅ Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median: **13.8×** (Regel: mindestens 8×)
- ✅ Kursanstieg der Kerze (Eröffnung → Schluss): **+3.52 %** (Regel: +2 % bis +8 %)
- ✅ Schlusskurs innerhalb der Kerzenspanne: **81 %** (Regel: im obersten Viertel (≥ 75 %))
- ✅ Coin-Auswahl: **von der Pairlist zugelassen** (Regel: Rang 20–80 nach 24h-Volumen, ≥ 1 Mio USDT)

**Bonuspunkte:**
- ➖ Extrem-Volumen: 13.8× (für Bonus: ≥ 20×)
- ➖ Bruch des 30-Tage-Hochs: 0.037320 (für Bonus: über 0.044680)
- ✅ BTC in der letzten Stunde nicht gefallen: +0.26 % (für Bonus: ≥ 0 %)

**Plan zum Ausstieg:**
- Stop am Tief der Signalkerze (0.035850, -3.94 %)
- Nachziehender Stop: 2 × ATR (0.002426) unter dem höchsten Kurs seit Einstieg
- Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)
- Zeit-Stop nach 240 Minuten
- Stop-Preis beim Einstieg: 0.035898 (-3.94 %)

**Verkauf:** 2026-12-05 05:30 UTC zu 0.03908 (+4.58 %) → **+27.89 USDT** · Grund: Rote 15m-Kerze mit ≥ 5× Volumen – Verkaufsdruck, sofort raus

