# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-21 17:00 UTC · Turnier seit 2026-12-02 (18.9 Tage) · Start je Bot 10'000 USDT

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
| 16 | H_041 KI-Bot (v1, fixed) | vorsichtig | 9,960.25 | -0.40 % | 1 | 2 | 0.00 % | 0.00 | 0.25 % | 5.28 | 👻 Backtest: open |
| 17 | H_041 KI-Bot (v1, fixed) | normal | 9,946.50 | -0.54 % | 1 | 3 | 0.00 % | 0.00 | 0.50 % | 14.26 | 👻 Backtest: open |
| 18 | H_041 KI-Bot (v1, fixed) | aggressiv | 9,893.76 | -1.06 % | 1 | 3 | 0.00 % | 0.00 | 1.00 % | 26.25 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -24.34 % (≙ 7,566.04 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 97.1 % seit Start · 88.6 % in den letzten 24 h
- H_033: 95.6 % seit Start · 88.6 % in den letzten 24 h
- H_036: 95.6 % seit Start · 88.5 % in den letzten 24 h
- H_037: 95.7 % seit Start · 88.5 % in den letzten 24 h
- H_040: 98.5 % seit Start · 88.5 % in den letzten 24 h
- H_041: 96.9 % seit Start · 88.6 % in den letzten 24 h

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).
- H_035: Am 21.12.2026 abgeschaltet: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist, deshalb konnte der Bot nie einsteigen.

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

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

**Status:** noch offen, aktuell 0.3458 (+0.06 %)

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

**Status:** noch offen, aktuell 0.3458 (+0.03 %)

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

**Status:** noch offen, aktuell 3.91e-06 (+0.26 %)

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

**Status:** noch offen, aktuell 3.91e-06 (+0.26 %)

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

**Status:** noch offen, aktuell 3.91e-06 (+0.26 %)

#### H_041-normal · Trade 1: PEPE/USDT · Kauf 2026-12-21 11:00 UTC zu 3.97e-06

**Einsatz:** 1684.37 USDT, Risiko bis Stop 50.00 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 10:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.78 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.56** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.97 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.70 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.97 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.85215e-06 (-2.97 %)

**Verkauf:** 2026-12-21 14:40 UTC zu 3.86e-06 (-2.77 %) → **-49.99 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-vorsichtig · Trade 1: PEPE/USDT · Kauf 2026-12-21 11:00 UTC zu 3.97e-06

**Einsatz:** 842.19 USDT, Risiko bis Stop 25.00 USDT · Profil vorsichtig · Einsatzmodus fixed · Bonuspunkte 2 → Faktor ×1.0

**Signalkerze:** 2026-12-21 10:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+1.09 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.56** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.97 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.70 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.97 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.85215e-06 (-2.97 %)

**Verkauf:** 2026-12-21 14:40 UTC zu 3.86e-06 (-2.77 %) → **-25.00 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-aggressiv · Trade 1: PEPE/USDT · Kauf 2026-12-21 11:00 UTC zu 3.97e-06

**Einsatz:** 3368.74 USDT, Risiko bis Stop 100.00 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

**Signalkerze:** 2026-12-21 10:00 UTC · Strategie H-041 KI-Bot

**Warum gekauft (Pflichtregeln):**
- ✅ KI-Vorhersage: Rendite in den nächsten 6 Stunden: **+0.78 %** (Regel: über +0.50 % (2 × Gebühren und Spread))
- ✅ KI ist sicher (Markt ähnlich wie Trainingsdaten): **do_predict = 1, DI = 0.56** (Regel: do_predict = 1)
- ✅ Stop sinnvoll: **-2.97 %** (Regel: zwischen −1,5 % und −12 %)

**Bonuspunkte:**
- ✅ 24h-Rendite des Coins: -2.70 % (für Bonus: nur Info)
- ✅ Volumen relativ zum 24h-Schnitt: 0.4× (für Bonus: nur Info)

**Plan zum Ausstieg:**
- Start-Stop: 2,5 × ATR(1h) (-2.97 %)
- Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt
- Zeit-Stop nach 12 Stunden
- Stop-Preis beim Einstieg: 3.85215e-06 (-2.97 %)

**Verkauf:** 2026-12-21 14:40 UTC zu 3.86e-06 (-2.77 %) → **-99.98 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_041-normal · Trade 2: BCH/USDT · Kauf 2026-12-21 13:00 UTC zu 173.7

**Einsatz:** 1915.56 USDT, Risiko bis Stop 49.87 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 1 → Faktor ×1.0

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

**Status:** noch offen, aktuell 173.9 (+0.12 %)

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

**Status:** noch offen, aktuell 173.9 (+0.12 %)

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

**Status:** noch offen, aktuell 173.9 (-1.31 %)

