# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-22 12:49 UTC · Turnier seit 2026-12-02 (19.7 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,888.42 | -1.12 % | 10 | 2 | 40.00 % | 0.14 | 0.97 % | 19.62 | 👻 Backtest: open |
| 2 | H_041 KI-Bot (v1, fixed) | normal | 9,797.04 | -2.03 % | 10 | 2 | 40.00 % | 0.16 | 2.03 % | 41.51 | 👻 Backtest: open |
| 3 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,558.19 | -4.42 % | 12 | 3 | 41.67 % | 0.12 | 3.90 % | 84.06 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -24.34 % (≙ 7,566.28 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_041: 96.3 % seit Start · 81.5 % in den letzten 24 h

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

#### H_041-vorsichtig · Trade 12: NEAR/USDT · Kauf 2026-12-22 12:45 UTC zu 2.112

**Einsatz:** 716.18 USDT, Risiko bis Stop 24.74 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-22 11:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.87 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.55** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.45 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -6.18 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.1× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.45 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.03905 (-3.45 %)

**Status:** noch offen, aktuell 2.109 (-0.14 %)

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

**Verkauf:** 2026-12-22 12:45 UTC zu 0.527 (-2.41 %) → **-24.08 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-aggressiv · Trade 11: DOT/USDT · Kauf 2026-12-22 06:00 UTC zu 0.541

**Einsatz:** 2456.44 USDT, Risiko bis Stop 65.90 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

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
- Stop-Preis beim Einstieg: 0.526487 (-2.68 %)

**Verkauf:** 2026-12-22 12:42 UTC zu 0.528 (-2.40 %) → **-63.88 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-normal · Trade 10: DOT/USDT · Kauf 2026-12-22 06:00 UTC zu 0.541

**Einsatz:** 1836.85 USDT, Risiko bis Stop 49.28 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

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
- Stop-Preis beim Einstieg: 0.526487 (-2.68 %)

**Verkauf:** 2026-12-22 12:42 UTC zu 0.528 (-2.40 %) → **-47.77 USDT** · Grund: Stop getroffen (geplanter Stop)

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

**Status:** noch offen, aktuell 3.87e-06 (-1.28 %)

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

**Status:** noch offen, aktuell 0.5535 (-0.59 %)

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

**Status:** noch offen, aktuell 2.109 (+0.76 %)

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

**Status:** noch offen, aktuell 2.109 (+0.72 %)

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

**Status:** noch offen, aktuell 3.87e-06 (-0.26 %)

