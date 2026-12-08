# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-08 14:58 UTC · Turnier seit 2026-12-02 (5.8 Tage) · Start je Bot 10'000 USDT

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
| 7 | H_035 Funding-Squeeze (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 8 | H_035 Funding-Squeeze (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 9 | H_035 Funding-Squeeze (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected · ⏸️ pausiert |
| 10 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 11 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 12 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 13 | H_037 Swing-Ausbruch (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 14 | H_037 Swing-Ausbruch (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 15 | H_037 Swing-Ausbruch (v2, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 16 | H_041 KI-Bot (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 17 | H_041 KI-Bot (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 18 | H_041 KI-Bot (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 19 | H_040 US-Session-Momentum (v1, score) | vorsichtig | 9,994.42 | -0.06 % | 0 | 1 | – | – | 0.00 % | 2.10 | 👻 Backtest: open |
| 20 | H_040 US-Session-Momentum (v1, score) | normal | 9,985.10 | -0.15 % | 0 | 1 | – | – | 0.00 % | 4.21 | 👻 Backtest: open |
| 21 | H_040 US-Session-Momentum (v1, score) | aggressiv | 9,973.12 | -0.27 % | 0 | 1 | – | – | 0.00 % | 8.42 | 👻 Backtest: open |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -21.87 % (≙ 7,813.36 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 91.3 % seit Start · 98.8 % in den letzten 24 h
- H_033: 83.7 % seit Start · 98.8 % in den letzten 24 h
- H_035: 91.3 % seit Start · 98.7 % in den letzten 24 h
- H_036: 90.9 % seit Start · 98.8 % in den letzten 24 h
- H_037: 91.0 % seit Start · 98.7 % in den letzten 24 h
- H_040: 99.1 % seit Start · 98.7 % in den letzten 24 h
- H_041: 99.1 % seit Start · 98.8 % in den letzten 24 h

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_040-aggressiv · Trade 1: BTC/USDT · Kauf 2026-12-08 14:51 UTC zu 46928.6

**Einsatz:** 4209.03 USDT, Risiko bis Stop 100.00 USDT · Profil aggressiv · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-08 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+2.18 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.00 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.1×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+2.18 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 45813.7 (-2.38 %)

**Status:** noch offen, aktuell 46722.5 (-0.44 %)

#### H_040-normal · Trade 1: BTC/USDT · Kauf 2026-12-08 14:50 UTC zu 46961.1

**Einsatz:** 2105.73 USDT, Risiko bis Stop 49.99 USDT · Profil normal · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-08 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+2.18 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.00 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.1×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+2.18 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 45846.2 (-2.37 %)

**Status:** noch offen, aktuell 46722.5 (-0.51 %)

#### H_040-vorsichtig · Trade 1: BTC/USDT · Kauf 2026-12-08 14:50 UTC zu 46878

**Einsatz:** 1051.01 USDT, Risiko bis Stop 25.00 USDT · Profil vorsichtig · Einsatzmodus score · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-08 13:00 UTC · Strategie US-Session-Momentum

**Warum gekauft (Pflichtregeln):**
- ✅ Kurs in den letzten 24 Stunden: **+2.18 %** (Regel: über 0 %)
- ✅ Kurs von 13 bis 14 Uhr UTC: **+0.00 %** (Regel: über 0 %)
- ✅ Volumen gegenüber derselben Stunde: **1.1×** (Regel: über dem Median der letzten 20 Tage)
- ✅ Bitcoin in den letzten 24 Stunden: **+2.18 %** (Regel: über −3 %)

**Plan zum Ausstieg:**
- Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)
- Verkauf um 20 Uhr UTC
- Stop-Preis beim Einstieg: 45763.1 (-2.38 %)

**Status:** noch offen, aktuell 46722.5 (-0.33 %)

