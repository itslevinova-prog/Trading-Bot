# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-19 06:46 UTC · Turnier seit 2026-12-02 (16.5 Tage) · Start je Bot 10'000 USDT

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
| 10 | H_037 Swing-Ausbruch (v2, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 11 | H_037 Swing-Ausbruch (v2, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 12 | H_037 Swing-Ausbruch (v2, fixed) | fix2 | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: rejected |
| 13 | H_040 US-Session-Momentum (v1, score) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 14 | H_040 US-Session-Momentum (v1, score) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 15 | H_040 US-Session-Momentum (v1, score) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 16 | H_041 KI-Bot (v1, fixed) | vorsichtig | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 17 | H_041 KI-Bot (v1, fixed) | normal | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 18 | H_041 KI-Bot (v1, fixed) | aggressiv | 10,000.00 | +0.00 % | 0 | 0 | – | – | 0.00 % | 0.00 | 👻 Backtest: open |
| 19 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 9,983.11 | -0.17 % | 0 | 1 | – | – | 0.00 % | 10.18 | 👻 Backtest: rejected |
| 20 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 9,980.15 | -0.20 % | 0 | 1 | – | – | 0.00 % | 19.79 | 👻 Backtest: rejected |
| 21 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 9,976.73 | -0.23 % | 0 | 1 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -21.32 % (≙ 7,867.64 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 97.2 % seit Start · 95.4 % in den letzten 24 h
- H_033: 95.5 % seit Start · 95.4 % in den letzten 24 h
- H_035: 95.4 % seit Start · 95.4 % in den letzten 24 h
- H_036: 95.4 % seit Start · 95.4 % in den letzten 24 h
- H_037: 95.5 % seit Start · 95.4 % in den letzten 24 h
- H_040: 98.9 % seit Start · 95.4 % in den letzten 24 h
- H_041: 97.0 % seit Start · 95.4 % in den letzten 24 h

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_036-fix2 · Trade 1: ETH/USDT · Kauf 2026-12-19 05:51 UTC zu 1567.91

**Einsatz:** 9899.94 USDT, Risiko bis Stop 97.26 USDT · Profil fix2 · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 05:30 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ETH** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46935 vs. 46224** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.05 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **1510.105996 vs. 1471.059545** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **1556.670000** (Regel: über 1471.059545)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 1548.140000, RSI 62** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **1559.030000** (Regel: über 1557.160000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.96 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.98 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.96 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 1552.51 (-0.98 %)

**Status:** noch offen, aktuell 1567.36 (-0.04 %)

#### H_036-aggressiv · Trade 1: ETH/USDT · Kauf 2026-12-19 05:51 UTC zu 1567.37

**Einsatz:** 9895.43 USDT, Risiko bis Stop 97.21 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 05:30 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ETH** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46935 vs. 46224** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.05 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **1510.105996 vs. 1471.059545** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **1556.670000** (Regel: über 1471.059545)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 1548.140000, RSI 62** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **1559.030000** (Regel: über 1557.160000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.96 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.98 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.96 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 1551.97 (-0.98 %)

**Status:** noch offen, aktuell 1567.36 (-0.00 %)

#### H_036-normal · Trade 1: ETH/USDT · Kauf 2026-12-19 05:50 UTC zu 1569.43

**Einsatz:** 5089.50 USDT, Risiko bis Stop 50.00 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 05:30 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ETH** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46935 vs. 46224** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.05 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **1510.105996 vs. 1471.059545** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **1556.670000** (Regel: über 1471.059545)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 1548.140000, RSI 62** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **1559.030000** (Regel: über 1557.160000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.96 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.98 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.96 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 1554.01 (-0.98 %)

**Status:** noch offen, aktuell 1567.36 (-0.13 %)

