# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-22 11:04 UTC · Turnier seit 2026-12-02 (19.6 Tage) · Start je Bot 10'000 USDT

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
| 16 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,919.57 | -0.80 % | 9 | 2 | 44.44 % | 0.18 | 0.84 % | 18.21 | 👻 Backtest: open |
| 17 | H_041 KI-Bot (v1, fixed) | normal | 9,883.79 | -1.16 % | 9 | 3 | 44.44 % | 0.20 | 1.55 % | 41.55 | 👻 Backtest: open |
| 18 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,705.40 | -2.95 % | 11 | 4 | 45.45 % | 0.14 | 3.36 % | 84.12 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -23.71 % (≙ 7,628.95 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 96.9 % seit Start · 88.8 % in den letzten 24 h
- H_033: 95.5 % seit Start · 88.8 % in den letzten 24 h
- H_036: 95.5 % seit Start · 88.8 % in den letzten 24 h
- H_037: 95.6 % seit Start · 88.7 % in den letzten 24 h
- H_040: 98.2 % seit Start · 88.8 % in den letzten 24 h
- H_041: 96.8 % seit Start · 88.8 % in den letzten 24 h

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).
- H_035: Am 21.12.2026 abgeschaltet: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist, deshalb konnte der Bot nie einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_041-vorsichtig · Trade 11: PEPE/USDT · Kauf 2026-12-22 11:00 UTC zu 3.92e-06

**Einsatz:** 803.01 USDT, Risiko bis Stop 24.81 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-22 10:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.18 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.50** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.09 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -1.26 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.9× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.09 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.7989e-06 (-3.09 %)

**Status:** noch offen, aktuell 3.91e-06 (-0.26 %)

#### H_041-vorsichtig · Trade 10: SUI/USDT · Kauf 2026-12-22 10:00 UTC zu 0.5568

**Einsatz:** 986.98 USDT, Risiko bis Stop 24.78 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-22 09:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.71 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.51 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.47 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.9× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.51 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.542823 (-2.51 %)

**Verkauf:** 2026-12-22 11:00 UTC zu 0.562 (+0.93 %) → **+7.23 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 9: LTC/USDT · Kauf 2026-12-22 07:00 UTC zu 41.38

**Einsatz:** 975.95 USDT, Risiko bis Stop 24.79 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-22 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.60 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.51** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.54 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.59 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.1× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.54 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 40.3291 (-2.54 %)

**Verkauf:** 2026-12-22 10:00 UTC zu 41.6 (+0.53 %) → **+3.23 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 15: SUI/USDT · Kauf 2026-12-22 10:00 UTC zu 0.5568

**Einsatz:** 3804.95 USDT, Risiko bis Stop 95.51 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-22 09:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.71 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.51 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.47 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.9× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.51 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.542823 (-2.51 %)

**Status:** noch offen, aktuell 0.5625 (+1.02 %)

#### H_041-aggressiv · Trade 13: LTC/USDT · Kauf 2026-12-22 07:00 UTC zu 41.4

**Einsatz:** 3794.48 USDT, Risiko bis Stop 96.37 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-22 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.60 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.51** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.54 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.59 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.1× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.54 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 40.3486 (-2.54 %)

**Verkauf:** 2026-12-22 10:00 UTC zu 41.59 (+0.46 %) → **+9.81 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 14: NEAR/USDT · Kauf 2026-12-22 07:00 UTC zu 2.093

**Einsatz:** 148.81 USDT, Risiko bis Stop 5.00 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-22 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.56 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.60** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.36 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -8.96 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.6× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.36 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.02261 (-3.36 %)

**Status:** noch offen, aktuell 2.156 (+3.01 %)

#### H_041-normal · Trade 12: NEAR/USDT · Kauf 2026-12-22 07:00 UTC zu 2.094

**Einsatz:** 1461.40 USDT, Risiko bis Stop 49.15 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-22 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.56 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.60** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.36 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -8.96 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.6× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.36 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.02357 (-3.36 %)

**Status:** noch offen, aktuell 2.156 (+2.96 %)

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

**Verkauf:** 2026-12-22 07:00 UTC zu 0.5495 (-1.88 %) → **-83.46 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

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

**Verkauf:** 2026-12-22 07:00 UTC zu 0.5495 (-1.88 %) → **-41.90 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 7: SUI/USDT · Kauf 2026-12-22 06:00 UTC zu 0.5506

**Einsatz:** 966.03 USDT, Risiko bis Stop 24.81 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-22 05:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.06 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.57 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -5.90 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.57 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.536461 (-2.57 %)

**Verkauf:** 2026-12-22 07:00 UTC zu 0.5495 (-0.20 %) → **-3.86 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 11: PEPE/USDT · Kauf 2026-12-22 06:08 UTC zu 3.88e-06

**Einsatz:** 1618.30 USDT, Risiko bis Stop 49.21 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-22 05:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.78 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.04 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.99 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.04 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.76202e-06 (-3.04 %)

**Status:** noch offen, aktuell 3.91e-06 (+0.77 %)

#### H_041-normal · Trade 8: NEAR/USDT · Kauf 2026-12-22 04:00 UTC zu 2.154

**Einsatz:** 1610.98 USDT, Risiko bis Stop 49.94 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-22 03:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.17 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.63** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.10 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -6.99 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.2× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.10 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.08723 (-3.10 %)

**Verkauf:** 2026-12-22 06:08 UTC zu 2.092 (-2.88 %) → **-49.55 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-vorsichtig · Trade 8: DOT/USDT · Kauf 2026-12-22 06:03 UTC zu 0.54

**Einsatz:** 924.29 USDT, Risiko bis Stop 24.80 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-22 05:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.99 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.58** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.68 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -6.74 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.68 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.525514 (-2.68 %)

**Status:** noch offen, aktuell 0.539 (-0.19 %)

#### H_041-vorsichtig · Trade 5: NEAR/USDT · Kauf 2026-12-22 04:00 UTC zu 2.155

**Einsatz:** 803.82 USDT, Risiko bis Stop 24.92 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-22 03:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.17 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.63** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.10 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -6.99 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.2× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.10 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.0882 (-3.10 %)

**Verkauf:** 2026-12-22 06:02 UTC zu 2.093 (-2.88 %) → **-24.71 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-aggressiv · Trade 12: PEPE/USDT · Kauf 2026-12-22 06:02 UTC zu 3.89e-06

**Einsatz:** 3167.70 USDT, Risiko bis Stop 96.32 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-22 05:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.78 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.53** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.04 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.99 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.04 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.77172e-06 (-3.04 %)

**Status:** noch offen, aktuell 3.91e-06 (+0.51 %)

