# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-28 16:02 UTC · Turnier seit 2026-12-02 (25.8 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,803.50 | -1.97 % | 27 | 2 | 33.33 % | 0.33 | 1.89 % | 54.19 | 👻 Backtest: open |
| 2 | H_041 KI-Bot (v1, fixed) | normal | 9,553.92 | -4.46 % | 31 | 2 | 32.26 % | 0.29 | 4.34 % | 121.98 | 👻 Backtest: open |
| 3 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,383.94 | -6.16 % | 33 | 2 | 30.30 % | 0.35 | 6.03 % | 218.05 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -18.92 % (≙ 8,108.08 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_041: 97.1 % seit Start · 80.8 % in den letzten 24 h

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

#### H_041-vorsichtig · Trade 29: TRX/USDT · Kauf 2026-12-28 16:00 UTC zu 0.2832

**Einsatz:** 1634.46 USDT, Risiko bis Stop 24.52 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-28 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.57 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -1.39 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.278952 (-1.50 %)

**Status:** noch offen, aktuell 0.2832 (+0.00 %)

#### H_041-aggressiv · Trade 35: TRX/USDT · Kauf 2026-12-28 16:00 UTC zu 0.2832

**Einsatz:** 6264.30 USDT, Risiko bis Stop 93.96 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-28 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.56 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -1.39 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.278952 (-1.50 %)

**Status:** noch offen, aktuell 0.2832 (+0.00 %)

#### H_041-normal · Trade 33: TRX/USDT · Kauf 2026-12-28 16:00 UTC zu 0.2832

**Einsatz:** 3186.76 USDT, Risiko bis Stop 47.80 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-28 15:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.56 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.54** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -1.39 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.278952 (-1.50 %)

**Status:** noch offen, aktuell 0.2832 (+0.00 %)

#### H_041-vorsichtig · Trade 25: TRX/USDT · Kauf 2026-12-28 03:00 UTC zu 0.2858

**Einsatz:** 1643.12 USDT, Risiko bis Stop 24.65 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-28 02:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.16 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.65** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -0.28 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.281513 (-1.50 %)

**Verkauf:** 2026-12-28 15:00 UTC zu 0.2832 (-0.91 %) → **-18.22 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 27: TRX/USDT · Kauf 2026-12-28 03:00 UTC zu 0.2858

**Einsatz:** 3232.14 USDT, Risiko bis Stop 48.48 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-28 02:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.16 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.65** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -0.28 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.281513 (-1.50 %)

**Verkauf:** 2026-12-28 15:00 UTC zu 0.2832 (-0.91 %) → **-35.84 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-aggressiv · Trade 29: TRX/USDT · Kauf 2026-12-28 03:00 UTC zu 0.2858

**Einsatz:** 6383.69 USDT, Risiko bis Stop 95.76 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-28 02:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.16 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.65** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -0.28 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.281513 (-1.50 %)

**Verkauf:** 2026-12-28 15:00 UTC zu 0.2832 (-0.91 %) → **-70.78 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-aggressiv · Trade 33: APT/USDT · Kauf 2026-12-28 07:11 UTC zu 0.3253

**Einsatz:** 2880.70 USDT, Risiko bis Stop 82.46 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-28 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.78 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.59** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.86 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.38 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.86 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.315988 (-2.86 %)

**Verkauf:** 2026-12-28 10:00 UTC zu 0.3256 (+0.09 %) → **-3.11 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 32: ARB/USDT · Kauf 2026-12-28 10:00 UTC zu 0.096

**Einsatz:** 1486.38 USDT, Risiko bis Stop 47.92 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-28 09:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.30 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.57** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.22 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -8.75 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.22 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0929049 (-3.22 %)

**Status:** noch offen, aktuell 0.0958 (-0.21 %)

#### H_041-normal · Trade 31: LTC/USDT · Kauf 2026-12-28 09:00 UTC zu 40.63

**Einsatz:** 318.95 USDT, Risiko bis Stop 47.84 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** None UTC · Strategie 

**Warum gekauft (Pflichtregeln):**

**Verkauf:** 2026-12-28 10:00 UTC zu 40.8 (+0.42 %) → **+0.70 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 29: APT/USDT · Kauf 2026-12-28 07:07 UTC zu 0.3281

**Einsatz:** 1682.76 USDT, Risiko bis Stop 48.17 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-28 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.78 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.59** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.86 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.38 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.86 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.318708 (-2.86 %)

**Verkauf:** 2026-12-28 10:00 UTC zu 0.3257 (-0.73 %) → **-15.66 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-aggressiv · Trade 34: ARB/USDT · Kauf 2026-12-28 09:00 UTC zu 0.0961

**Einsatz:** 111.83 USDT, Risiko bis Stop 3.65 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-28 08:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.11 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.57** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.27 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -8.92 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.27 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0929593 (-3.27 %)

**Status:** noch offen, aktuell 0.0958 (-0.31 %)

#### H_041-aggressiv · Trade 32: NEAR/USDT · Kauf 2026-12-28 07:00 UTC zu 2.124

**Einsatz:** 115.33 USDT, Risiko bis Stop 4.45 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-28 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.81 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.61** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.85 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -5.27 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.85 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.04212 (-3.85 %)

**Verkauf:** 2026-12-28 09:00 UTC zu 2.096 (-1.32 %) → **-1.75 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-vorsichtig · Trade 28: ARB/USDT · Kauf 2026-12-28 09:00 UTC zu 0.0961

**Einsatz:** 751.08 USDT, Risiko bis Stop 24.55 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 3 → Faktor ×1.0

**Signalkerze:** 2026-12-28 08:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+2.11 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.57** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.27 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -8.92 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.7× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.27 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0929593 (-3.27 %)

**Status:** noch offen, aktuell 0.0958 (-0.31 %)

#### H_041-vorsichtig · Trade 27: NEAR/USDT · Kauf 2026-12-28 07:11 UTC zu 2.106

**Einsatz:** 637.49 USDT, Risiko bis Stop 24.57 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-28 06:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.81 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.61** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.85 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -5.27 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.5× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.85 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.02482 (-3.85 %)

**Verkauf:** 2026-12-28 09:00 UTC zu 2.095 (-0.52 %) → **-4.60 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

#### H_041-normal · Trade 30: SUI/USDT · Kauf 2026-12-28 08:00 UTC zu 0.5468

**Einsatz:** 1661.18 USDT, Risiko bis Stop 47.90 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-28 07:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.88 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.58** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.88 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.76 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 4.2× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.88 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.531033 (-2.88 %)

**Verkauf:** 2026-12-28 09:00 UTC zu 0.5479 (+0.20 %) → **+0.02 USDT** · Grund: KI sagt fallende Kurse für die nächsten 6 Stunden voraus

