# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-17 18:13 UTC · Turnier seit 2026-12-02 (14.9 Tage) · Start je Bot 10'000 USDT

> ⚠️ Forschungs-Forward-Test mit simuliertem Geld, nicht freigegeben, keine Gewinnprognose. Bots mit 👻 sind **Schattenbots**: Ihr Backtest hat nicht bestanden (oder ist noch offen) – nur Beobachtung.

## Rangliste

| # | Bot | Profil | Stand (USDT) | Rendite | Trades | offen | Trefferquote | Profit-Faktor | Max-DD | Gebühren | Status |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | H_040 US-Session-Momentum (v1, score) | aggressiv | 10,247.06 | +2.47 % | 0 | 2 | – | – | 0.00 % | 19.80 | 👻 Backtest: open |
| 2 | H_040 US-Session-Momentum (v1, score) | normal | 10,124.81 | +1.25 % | 0 | 2 | – | – | 0.00 % | 10.15 | 👻 Backtest: open |
| 3 | H_040 US-Session-Momentum (v1, score) | vorsichtig | 10,062.02 | +0.62 % | 0 | 2 | – | – | 0.00 % | 5.08 | 👻 Backtest: open |
| 4 | H_032 Kapitulations-Rebound (v2, score) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 5 | H_032 Kapitulations-Rebound (v2, score) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 6 | H_032 Kapitulations-Rebound (v2, score) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 7 | H_033 BTC-Lead-Lag (v2, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 8 | H_033 BTC-Lead-Lag (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 9 | H_033 BTC-Lead-Lag (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 10 | H_035 Funding-Squeeze (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 11 | H_035 Funding-Squeeze (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 12 | H_035 Funding-Squeeze (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 13 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 14 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 15 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 16 | H_037 Swing-Ausbruch (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 17 | H_037 Swing-Ausbruch (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 18 | H_037 Swing-Ausbruch (v2, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 19 | H_041 KI-Bot (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 20 | H_041 KI-Bot (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 21 | H_041 KI-Bot (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -22.39 % (≙ 7,760.61 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 95.9 % seit Start · 80.5 % in den letzten 24 h
- H_033: 94.0 % seit Start · 80.5 % in den letzten 24 h
- H_035: 93.9 % seit Start · 57.0 % in den letzten 24 h
- H_036: 93.9 % seit Start · 57.0 % in den letzten 24 h
- H_037: 94.0 % seit Start · 57.0 % in den letzten 24 h
- H_040: 97.7 % seit Start · 80.4 % in den letzten 24 h
- H_041: 95.6 % seit Start · 80.5 % in den letzten 24 h

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_040-aggressiv · Trade 2: SOL/USDT · Kauf 2026-12-17 14:15 UTC zu 56.91

**Einsatz:** 5038.70 USDT, Risiko bis Stop 95.18 USDT · Profil aggressiv · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-17 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+3.60 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.16 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.1×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+4.03 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 55.835 (-1.89 %)

**Status:** noch offen, aktuell 58.38 (+2.58 %)

#### H_040-aggressiv · Trade 1: ETH/USDT · Kauf 2026-12-17 14:15 UTC zu 1449.05

**Einsatz:** 4861.27 USDT, Risiko bis Stop 100.00 USDT · Profil aggressiv · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-17 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+5.64 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.43 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.4×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+4.03 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 1419.24 (-2.06 %)

**Status:** noch offen, aktuell 1489.88 (+2.82 %)

#### H_040-normal · Trade 2: SOL/USDT · Kauf 2026-12-17 14:15 UTC zu 56.95

**Einsatz:** 2646.81 USDT, Risiko bis Stop 49.96 USDT · Profil normal · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-17 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+3.60 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.16 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.1×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+4.03 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 55.875 (-1.89 %)

**Status:** noch offen, aktuell 58.38 (+2.51 %)

#### H_040-normal · Trade 1: ETH/USDT · Kauf 2026-12-17 14:15 UTC zu 1448.96

**Einsatz:** 2430.49 USDT, Risiko bis Stop 50.00 USDT · Profil normal · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-17 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+5.64 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.43 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.4×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+4.03 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 1419.15 (-2.06 %)

**Status:** noch offen, aktuell 1489.88 (+2.82 %)

#### H_040-vorsichtig · Trade 2: SOL/USDT · Kauf 2026-12-17 14:14 UTC zu 56.95

**Einsatz:** 1323.80 USDT, Risiko bis Stop 24.99 USDT · Profil vorsichtig · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-17 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+3.60 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.16 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.1×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+4.03 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 55.875 (-1.89 %)

**Status:** noch offen, aktuell 58.38 (+2.51 %)

#### H_040-vorsichtig · Trade 1: ETH/USDT · Kauf 2026-12-17 14:14 UTC zu 1449.43

**Einsatz:** 1215.64 USDT, Risiko bis Stop 25.00 USDT · Profil vorsichtig · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-17 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+5.64 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.43 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.4×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+4.03 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 1419.62 (-2.06 %)

**Status:** noch offen, aktuell 1489.88 (+2.79 %)

