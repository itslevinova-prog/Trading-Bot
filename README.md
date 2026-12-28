# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-28 07:13 UTC · Turnier seit 2026-12-02 (25.5 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,822.28 | -1.78 % | 25 | 2 | 36.00 % | 0.36 | 1.67 % | 49.44 | 👻 Backtest: open |
| 2 | H_041 KI-Bot (v1, fixed) | normal | 9,583.54 | -4.16 % | 27 | 2 | 29.63 % | 0.32 | 3.83 % | 108.71 | 👻 Backtest: open |
| 3 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,435.12 | -5.65 % | 30 | 3 | 33.33 % | 0.38 | 5.27 % | 205.35 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -19.85 % (≙ 8,014.82 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_041: 97.7 % seit Start · 93.8 % in den letzten 24 h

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

#### H_041-normal · Trade 28: NEAR/USDT · Kauf 2026-12-28 05:00 UTC zu 2.165

**Einsatz:** 1336.24 USDT, Risiko bis Stop 48.41 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-28 04:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.89 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.60** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.62 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.83 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.62 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.08656 (-3.62 %)

**Verkauf:** 2026-12-28 07:12 UTC zu 2.09 (-3.46 %) → **-48.92 USDT** · Grund: Stop getroffen (geplanter Stop)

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

**Status:** noch offen, aktuell 0.3239 (-0.43 %)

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

**Status:** noch offen, aktuell 2.088 (-0.85 %)

#### H_041-vorsichtig · Trade 26: ARB/USDT · Kauf 2026-12-28 03:00 UTC zu 0.0994

**Einsatz:** 766.93 USDT, Risiko bis Stop 24.66 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-28 02:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.22 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.68** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.22 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.34 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.22 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0962034 (-3.22 %)

**Verkauf:** 2026-12-28 07:11 UTC zu 0.0963 (-3.12 %) → **-25.43 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-aggressiv · Trade 30: ARB/USDT · Kauf 2026-12-28 03:00 UTC zu 0.0994

**Einsatz:** 2976.61 USDT, Risiko bis Stop 95.72 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-28 02:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.22 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.68** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.22 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.34 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.0× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.22 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0962034 (-3.22 %)

**Verkauf:** 2026-12-28 07:11 UTC zu 0.0963 (-3.12 %) → **-98.69 USDT** · Grund: Stop getroffen (geplanter Stop)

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

**Status:** noch offen, aktuell 0.3239 (-1.28 %)

#### H_041-normal · Trade 26: ARB/USDT · Kauf 2026-12-28 02:00 UTC zu 0.1001

**Einsatz:** 1524.76 USDT, Risiko bis Stop 48.57 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-28 01:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.14 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.66** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.19 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -4.40 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.3× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.19 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.0969113 (-3.19 %)

**Verkauf:** 2026-12-28 07:07 UTC zu 0.0972 (-2.90 %) → **-47.18 USDT** · Grund: Stop getroffen (geplanter Stop)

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

**Status:** noch offen, aktuell 2.088 (-1.69 %)

#### H_041-aggressiv · Trade 31: NEAR/USDT · Kauf 2026-12-28 04:00 UTC zu 2.187

**Einsatz:** 119.41 USDT, Risiko bis Stop 4.19 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-28 03:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.52 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.61** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-3.51 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.37 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 1.8× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-3.51 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 2.11019 (-3.51 %)

**Verkauf:** 2026-12-28 06:13 UTC zu 2.115 (-3.29 %) → **-4.17 USDT** · Grund: Stop getroffen (geplanter Stop)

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

**Status:** noch offen, aktuell 0.2856 (-0.07 %)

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

**Status:** noch offen, aktuell 0.2856 (-0.07 %)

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

**Status:** noch offen, aktuell 0.2856 (-0.07 %)

#### H_041-vorsichtig · Trade 24: TRX/USDT · Kauf 2026-12-27 14:00 UTC zu 0.2873

**Einsatz:** 1645.02 USDT, Risiko bis Stop 24.68 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-27 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.99 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.67** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.35 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.2× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.28299 (-1.50 %)

**Verkauf:** 2026-12-28 02:00 UTC zu 0.2859 (-0.49 %) → **-11.30 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-normal · Trade 25: TRX/USDT · Kauf 2026-12-27 14:00 UTC zu 0.2874

**Einsatz:** 3245.55 USDT, Risiko bis Stop 48.68 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-27 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.99 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.67** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.35 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.2× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.283089 (-1.50 %)

**Verkauf:** 2026-12-28 02:00 UTC zu 0.2859 (-0.52 %) → **-23.41 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

#### H_041-aggressiv · Trade 28: TRX/USDT · Kauf 2026-12-27 14:00 UTC zu 0.2873

**Einsatz:** 6413.05 USDT, Risiko bis Stop 96.20 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-27 13:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.87 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.67** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-1.50 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: +0.35 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 2.2× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-1.50 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 0.28299 (-1.50 %)

**Verkauf:** 2026-12-28 02:00 UTC zu 0.2859 (-0.49 %) → **-44.05 USDT** · Grund: Zeit-Stop – maximale Haltedauer erreicht

