# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-26 18:21 UTC · Turnier seit 2026-12-02 (23.9 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,870.16 | -1.30 % | 23 | 0 | 39.13 % | 0.42 | 1.31 % | 40.08 | 👻 Backtest: open |
| 2 | H_041 KI-Bot (v1, fixed) | normal | 9,736.66 | -2.63 % | 24 | 0 | 33.33 % | 0.40 | 2.63 % | 86.78 | 👻 Backtest: open |
| 3 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,619.59 | -3.80 % | 27 | 0 | 37.04 % | 0.46 | 4.20 % | 167.70 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -17.00 % (≙ 8,300.43 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_041: 97.0 % seit Start · 82.6 % in den letzten 24 h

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

#### H_041-aggressiv · Trade 27: PEPE/USDT · Kauf 2026-12-26 12:00 UTC zu 3.89e-06

**Einsatz:** 3585.19 USDT, Risiko bis Stop 96.27 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-26 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.79 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.69 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.23 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.69 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.78555e-06 (-2.69 %)

**Verkauf:** 2026-12-26 15:00 UTC zu 3.89e-06 (+0.00 %) → **-7.17 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 24: PEPE/USDT · Kauf 2026-12-26 12:00 UTC zu 3.89e-06

**Einsatz:** 1813.74 USDT, Risiko bis Stop 48.70 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-26 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.79 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.69 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.23 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.69 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.78555e-06 (-2.69 %)

**Verkauf:** 2026-12-26 15:00 UTC zu 3.89e-06 (+0.00 %) → **-3.63 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 23: PEPE/USDT · Kauf 2026-12-26 12:00 UTC zu 3.89e-06

**Einsatz:** 919.13 USDT, Risiko bis Stop 24.68 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-26 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.65 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.69 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -3.23 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.69 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.78555e-06 (-2.69 %)

**Verkauf:** 2026-12-26 15:00 UTC zu 3.89e-06 (+0.00 %) → **-1.84 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 20: TRX/USDT · Kauf 2026-12-25 14:00 UTC zu 0.286

**Einsatz:** 1647.27 USDT, Risiko bis Stop 24.71 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.52 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.68** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.35 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.28171 (-1.50 %)

**Verkauf:** 2026-12-26 02:00 UTC zu 0.2863 (+0.10 %) → **-1.57 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-aggressiv · Trade 25: TRX/USDT · Kauf 2026-12-25 13:00 UTC zu 0.2862

**Einsatz:** 6463.63 USDT, Risiko bis Stop 96.95 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 12:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.58 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.66** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.00 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.281907 (-1.50 %)

**Verkauf:** 2026-12-26 01:00 UTC zu 0.2863 (+0.03 %) → **-10.67 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 23: PEPE/USDT · Kauf 2026-12-25 14:00 UTC zu 3.97e-06

**Einsatz:** 1493.31 USDT, Risiko bis Stop 48.78 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-25 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.88 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.62** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.27 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.53 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.27 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.84033e-06 (-3.27 %)

**Verkauf:** 2026-12-25 22:00 UTC zu 3.92e-06 (-1.26 %) → **-21.78 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 22: PEPE/USDT · Kauf 2026-12-25 21:00 UTC zu 3.89e-06

**Einsatz:** 832.42 USDT, Risiko bis Stop 24.67 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-25 20:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.83 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.51** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.96 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.26 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.96 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.77471e-06 (-2.96 %)

**Verkauf:** 2026-12-25 22:00 UTC zu 3.92e-06 (+0.77 %) → **+4.75 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 26: PEPE/USDT · Kauf 2026-12-25 14:00 UTC zu 3.97e-06

**Einsatz:** 2958.43 USDT, Risiko bis Stop 96.63 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.69 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.62** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.27 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.53 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.27 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.84033e-06 (-3.27 %)

**Verkauf:** 2026-12-25 22:00 UTC zu 3.92e-06 (-1.26 %) → **-43.14 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 21: PEPE/USDT · Kauf 2026-12-25 14:00 UTC zu 3.97e-06

**Einsatz:** 756.24 USDT, Risiko bis Stop 24.70 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.69 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.62** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.27 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +1.53 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.27 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.84033e-06 (-3.27 %)

**Verkauf:** 2026-12-25 19:00 UTC zu 3.9e-06 (-1.76 %) → **-14.83 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 22: TRX/USDT · Kauf 2026-12-25 13:00 UTC zu 0.2862

**Einsatz:** 3265.34 USDT, Risiko bis Stop 48.98 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 12:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.58 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.66** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.00 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.281907 (-1.50 %)

**Verkauf:** 2026-12-25 18:00 UTC zu 0.2866 (+0.14 %) → **-1.97 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 19: PEPE/USDT · Kauf 2026-12-25 12:00 UTC zu 4.02e-06

**Einsatz:** 814.27 USDT, Risiko bis Stop 24.77 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.66 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.68** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.04 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +2.29 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.04 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.89772e-06 (-3.04 %)

**Verkauf:** 2026-12-25 13:15 UTC zu 3.91e-06 (-2.74 %) → **-23.89 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-aggressiv · Trade 24: PEPE/USDT · Kauf 2026-12-25 12:00 UTC zu 4.02e-06

**Einsatz:** 3213.45 USDT, Risiko bis Stop 97.75 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.56 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.68** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.04 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +2.29 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.04 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.89772e-06 (-3.04 %)

**Verkauf:** 2026-12-25 13:15 UTC zu 3.91e-06 (-2.74 %) → **-94.27 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-normal · Trade 21: PEPE/USDT · Kauf 2026-12-25 12:00 UTC zu 4.02e-06

**Einsatz:** 1612.73 USDT, Risiko bis Stop 49.06 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-25 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.56 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.68** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.04 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +2.29 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.04 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.89772e-06 (-3.04 %)

**Verkauf:** 2026-12-25 13:15 UTC zu 3.91e-06 (-2.74 %) → **-47.31 USDT** · Grund: Stop getroffen (geplanter Stop)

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

