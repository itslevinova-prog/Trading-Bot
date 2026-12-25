# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-25 11:00 UTC · Turnier seit 2026-12-02 (22.6 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,907.54 | -0.92 % | 18 | 0 | 44.44 % | 0.49 | 1.23 % | 30.17 | 👻 Backtest: open |
| 2 | H_041 KI-Bot (v1, fixed) | normal | 9,811.34 | -1.89 % | 20 | 0 | 40.00 % | 0.48 | 2.50 % | 70.46 | 👻 Backtest: open |
| 3 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,774.84 | -2.25 % | 23 | 0 | 43.48 % | 0.59 | 4.20 % | 135.39 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -15.68 % (≙ 8,432.46 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_041: 97.5 % seit Start · 95.2 % in den letzten 24 h

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).
- H_035: Am 21.12.2026 abgeschaltet: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist, deshalb konnte der Bot nie einsteigen.
- H_032: Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (Stresstest negativ). Die Idee „nach Abstürzen kaufen“ läuft besser im Claude Daytrading Bot.
- H_033: Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (2020–2023 Profit-Faktor 0,80).
- H_036: Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (2020–2023 in jedem Jahr im Minus).
- H_037: Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (2023 Profit-Faktor 0,85).
- H_040: Am 22.12.2026 abgeschaltet: Test 2022 −18,5 %; Momentum am Tag war bei Krypto auch in 432 Varianten nicht stabil (H-050). Auf dem Nasdaq läuft die Idee im Claude Daytrading Bot.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_041-aggressiv · Trade 23: PEPE/USDT · Kauf 2026-12-25 08:00 UTC zu 3.95e-06

**Einsatz:** 3624.83 USDT, Risiko bis Stop 96.81 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-25 07:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.20 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.66** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.67 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.03 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.67 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.8445e-06 (-2.67 %)

**Verkauf:** 2026-12-25 11:00 UTC zu 4.06e-06 (+2.78 %) → **+93.59 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 18: PEPE/USDT · Kauf 2026-12-25 00:00 UTC zu 3.92e-06

**Einsatz:** 834.64 USDT, Risiko bis Stop 24.70 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-24 23:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.64 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.61** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.96 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.03 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.96 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.80398e-06 (-2.96 %)

**Verkauf:** 2026-12-25 11:00 UTC zu 4.06e-06 (+3.57 %) → **+28.11 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 20: PEPE/USDT · Kauf 2026-12-25 06:00 UTC zu 3.92e-06

**Einsatz:** 1806.85 USDT, Risiko bis Stop 48.75 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-25 05:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.85 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.64** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.70 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.00 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.70 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.81423e-06 (-2.70 %)

**Verkauf:** 2026-12-25 11:00 UTC zu 4.06e-06 (+3.57 %) → **+60.85 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 22: PEPE/USDT · Kauf 2026-12-24 19:00 UTC zu 3.91e-06

**Einsatz:** 3137.88 USDT, Risiko bis Stop 95.30 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-24 18:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.62 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.65** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.04 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.51 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.04 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.79125e-06 (-3.04 %)

**Verkauf:** 2026-12-25 07:00 UTC zu 3.91e-06 (+0.00 %) → **-6.28 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 18: TRX/USDT · Kauf 2026-12-24 16:00 UTC zu 0.2865

**Einsatz:** 3270.97 USDT, Risiko bis Stop 49.06 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-24 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.76 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.76** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.24 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.282202 (-1.50 %)

**Verkauf:** 2026-12-25 04:00 UTC zu 0.286 (-0.17 %) → **-12.24 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-vorsichtig · Trade 16: TRX/USDT · Kauf 2026-12-24 16:00 UTC zu 0.2865

**Einsatz:** 1652.02 USDT, Risiko bis Stop 24.78 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-24 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.62 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.72** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.24 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.282202 (-1.50 %)

**Verkauf:** 2026-12-25 04:00 UTC zu 0.286 (-0.17 %) → **-6.18 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-aggressiv · Trade 21: TRX/USDT · Kauf 2026-12-24 16:00 UTC zu 0.2865

**Einsatz:** 6476.76 USDT, Risiko bis Stop 97.15 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-24 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.62 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.72** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.24 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.282202 (-1.50 %)

**Verkauf:** 2026-12-25 04:00 UTC zu 0.286 (-0.17 %) → **-24.25 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 19: PEPE/USDT · Kauf 2026-12-24 16:00 UTC zu 3.95e-06

**Einsatz:** 1715.04 USDT, Risiko bis Stop 49.01 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-24 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.86 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.72** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.86 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +2.07 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 5.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.86 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.83712e-06 (-2.86 %)

**Verkauf:** 2026-12-24 20:01 UTC zu 3.85e-06 (-2.53 %) → **-46.81 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-vorsichtig · Trade 17: PEPE/USDT · Kauf 2026-12-24 17:00 UTC zu 3.96e-06

**Einsatz:** 849.18 USDT, Risiko bis Stop 24.77 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-24 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.58 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.72** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.92 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +2.86 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.92 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.84447e-06 (-2.92 %)

**Verkauf:** 2026-12-24 20:00 UTC zu 3.86e-06 (-2.53 %) → **-23.12 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-aggressiv · Trade 20: PEPE/USDT · Kauf 2026-12-23 17:00 UTC zu 3.85e-06

**Einsatz:** 2757.49 USDT, Risiko bis Stop 96.34 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-23 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.71 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.43** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.49 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -0.52 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.49 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.71549e-06 (-3.49 %)

**Verkauf:** 2026-12-24 03:00 UTC zu 3.91e-06 (+1.56 %) → **+37.42 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 17: PEPE/USDT · Kauf 2026-12-23 17:00 UTC zu 3.85e-06

**Einsatz:** 1398.28 USDT, Risiko bis Stop 48.85 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-23 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.55 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.43** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.49 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -0.52 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.49 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.71549e-06 (-3.49 %)

**Verkauf:** 2026-12-24 03:00 UTC zu 3.91e-06 (+1.56 %) → **+18.97 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 15: PEPE/USDT · Kauf 2026-12-23 17:00 UTC zu 3.85e-06

**Einsatz:** 707.58 USDT, Risiko bis Stop 24.72 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-23 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.71 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.43** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.49 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -0.52 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.49 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.71549e-06 (-3.49 %)

**Verkauf:** 2026-12-24 03:00 UTC zu 3.91e-06 (+1.56 %) → **+9.60 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 19: NEAR/USDT · Kauf 2026-12-23 17:00 UTC zu 2.149

**Einsatz:** 2389.90 USDT, Risiko bis Stop 96.38 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-23 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.30 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.56** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-4.03 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +3.81 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.6× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-4.03 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.06234 (-4.03 %)

**Verkauf:** 2026-12-23 18:00 UTC zu 2.186 (+1.72 %) → **+36.33 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 14: NEAR/USDT · Kauf 2026-12-23 17:00 UTC zu 2.149

**Einsatz:** 612.89 USDT, Risiko bis Stop 24.72 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-23 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.30 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.56** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-4.03 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +3.81 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.6× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-4.03 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.06234 (-4.03 %)

**Verkauf:** 2026-12-23 18:00 UTC zu 2.186 (+1.72 %) → **+9.32 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 16: NEAR/USDT · Kauf 2026-12-23 17:00 UTC zu 2.149

**Einsatz:** 1211.61 USDT, Risiko bis Stop 48.86 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-23 16:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.61 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.56** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-4.03 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +3.81 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.6× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-4.03 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.06234 (-4.03 %)

**Verkauf:** 2026-12-23 18:00 UTC zu 2.185 (+1.68 %) → **+17.85 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

