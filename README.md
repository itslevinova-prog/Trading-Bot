# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-22 03:04 UTC · Turnier seit 2026-12-02 (19.3 Tage) · Start je Bot 10'000 USDT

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
| 7 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 8 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 9 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 10 | H_037 Swing-Ausbruch (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 11 | H_037 Swing-Ausbruch (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 12 | H_037 Swing-Ausbruch (v2, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 13 | H_040 US-Session-Momentum (v1, score) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 14 | H_040 US-Session-Momentum (v1, score) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 15 | H_040 US-Session-Momentum (v1, score) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 16 | H_041 KI-Bot (v1, fixed) | normal | 9,983.63 | -0.16 % | 6 | 1 | 66.67 % | 0.70 | 0.53 % | 25.19 | 👻 Backtest: open |
| 17 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,968.27 | -0.32 % | 4 | 0 | 50.00 % | 0.15 | 0.37 % | 5.61 | 👻 Backtest: open |
| 18 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,919.55 | -0.80 % | 7 | 1 | 57.14 % | 0.35 | 1.04 % | 46.01 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -23.90 % (≙ 7,610.34 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 97.4 % seit Start · 93.7 % in den letzten 24 h
- H_033: 96.0 % seit Start · 93.7 % in den letzten 24 h
- H_036: 96.0 % seit Start · 93.6 % in den letzten 24 h
- H_037: 96.1 % seit Start · 93.6 % in den letzten 24 h
- H_040: 98.8 % seit Start · 93.6 % in den letzten 24 h
- H_041: 97.3 % seit Start · 93.6 % in den letzten 24 h

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).
- H_035: Am 21.12.2026 abgeschaltet: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist, deshalb konnte der Bot nie einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_041-aggressiv · Trade 3: PEPE/USDT · Kauf 2026-12-21 15:00 UTC zu 3.9e-06

**Einsatz:** 3180.25 USDT, Risiko bis Stop 98.95 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-21 14:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.92 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.11 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.19 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.11 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.77866e-06 (-3.11 %)

**Verkauf:** 2026-12-22 03:00 UTC zu 3.92e-06 (+0.51 %) → **+9.93 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 5: LTC/USDT · Kauf 2026-12-21 20:00 UTC zu 41.63

**Einsatz:** 1798.75 USDT, Risiko bis Stop 49.68 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 19:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.81 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.52** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.76 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -5.54 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.76 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 40.4803 (-2.76 %)

**Verkauf:** 2026-12-22 03:00 UTC zu 41.97 (+0.82 %) → **+11.08 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 3: PEPE/USDT · Kauf 2026-12-21 15:00 UTC zu 3.9e-06

**Einsatz:** 1598.60 USDT, Risiko bis Stop 49.74 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-21 14:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.92 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.11 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.19 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.11 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.77866e-06 (-3.11 %)

**Verkauf:** 2026-12-22 03:00 UTC zu 3.93e-06 (+0.77 %) → **+9.09 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-aggressiv · Trade 5: LTC/USDT · Kauf 2026-12-21 20:00 UTC zu 41.63

**Einsatz:** 658.17 USDT, Risiko bis Stop 98.73 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** None UTC · Strategie 

**Warum gekauft (Pflichtregeln):**

**Verkauf:** 2026-12-22 03:00 UTC zu 41.98 (+0.84 %) → **+4.21 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 4: LTC/USDT · Kauf 2026-12-21 20:00 UTC zu 41.63

**Einsatz:** 165.94 USDT, Risiko bis Stop 24.89 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** None UTC · Strategie 

**Warum gekauft (Pflichtregeln):**

**Verkauf:** 2026-12-22 03:00 UTC zu 41.98 (+0.84 %) → **+1.06 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 8: ARB/USDT · Kauf 2026-12-22 00:00 UTC zu 0.1038

**Einsatz:** 1953.83 USDT, Risiko bis Stop 58.06 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-21 23:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.54 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.49** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.97 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -5.81 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.9× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.97 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.100716 (-2.97 %)

**Verkauf:** 2026-12-22 03:00 UTC zu 0.1033 (-0.48 %) → **-13.31 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 3: PEPE/USDT · Kauf 2026-12-21 15:00 UTC zu 3.9e-06

**Einsatz:** 800.26 USDT, Risiko bis Stop 24.90 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-21 14:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.92 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.11 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.19 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.11 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.77866e-06 (-3.11 %)

**Verkauf:** 2026-12-22 03:00 UTC zu 3.93e-06 (+0.77 %) → **+4.55 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 7: SUI/USDT · Kauf 2026-12-22 00:00 UTC zu 0.56

**Einsatz:** 2021.04 USDT, Risiko bis Stop 49.84 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-21 23:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.59 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.50** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.47 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.34 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.47 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.54619 (-2.47 %)

**Status:** noch offen, aktuell 0.5613 (+0.23 %)

#### H_041-aggressiv · Trade 7: SUI/USDT · Kauf 2026-12-22 00:00 UTC zu 0.56

**Einsatz:** 4026.01 USDT, Risiko bis Stop 99.29 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 23:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.86 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.50** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.47 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.34 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.47 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.54619 (-2.47 %)

**Status:** noch offen, aktuell 0.5613 (+0.23 %)

#### H_041-normal · Trade 6: ARB/USDT · Kauf 2026-12-21 21:00 UTC zu 0.1025

**Einsatz:** 1616.75 USDT, Risiko bis Stop 49.63 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 20:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.84 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.07 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -7.49 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.07 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0993537 (-3.07 %)

**Verkauf:** 2026-12-21 23:00 UTC zu 0.1037 (+1.17 %) → **+15.68 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 6: ARB/USDT · Kauf 2026-12-21 21:00 UTC zu 0.1026

**Einsatz:** 3216.16 USDT, Risiko bis Stop 98.72 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 20:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.94 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.07 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -7.49 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.07 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0994506 (-3.07 %)

**Verkauf:** 2026-12-21 22:00 UTC zu 0.1035 (+0.88 %) → **+21.75 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 4: APT/USDT · Kauf 2026-12-21 17:00 UTC zu 0.3457

**Einsatz:** 2801.45 USDT, Risiko bis Stop 71.26 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-21 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.60 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.58** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.54 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.33 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.54 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.336907 (-2.54 %)

**Verkauf:** 2026-12-21 20:00 UTC zu 0.3449 (-0.23 %) → **-12.08 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 2: BCH/USDT · Kauf 2026-12-21 13:00 UTC zu 173.7

**Einsatz:** 3821.75 USDT, Risiko bis Stop 99.50 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 12:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.93 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.60 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -5.13 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 4.1× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.60 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 169.177 (-2.60 %)

**Verkauf:** 2026-12-21 20:00 UTC zu 174.4 (+0.40 %) → **+7.74 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 4: APT/USDT · Kauf 2026-12-21 17:00 UTC zu 0.3456

**Einsatz:** 1956.88 USDT, Risiko bis Stop 49.78 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-21 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.60 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.58** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.54 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.33 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.54 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.336809 (-2.54 %)

**Verkauf:** 2026-12-21 20:00 UTC zu 0.3451 (-0.14 %) → **-6.74 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 2: BCH/USDT · Kauf 2026-12-21 12:00 UTC zu 176.2

**Einsatz:** 1011.04 USDT, Risiko bis Stop 24.97 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-21 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.67 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.51** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.47 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.98 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.9× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.47 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 171.848 (-2.47 %)

**Verkauf:** 2026-12-21 20:00 UTC zu 174.4 (-1.02 %) → **-12.34 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

