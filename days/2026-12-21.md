# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-21 00:22 UTC · Turnier seit 2026-12-02 (18.2 Tage) · Start je Bot 10'000 USDT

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
| 19 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 9,840.27 | -1.60 % | 0 | 2 | – | – | 0.00 % | 15.98 | 👻 Backtest: rejected |
| 20 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 9,762.49 | -2.38 % | 0 | 1 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |
| 21 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 9,762.49 | -2.38 % | 0 | 1 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -22.66 % (≙ 7,734.08 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 96.9 % seit Start · 87.2 % in den letzten 24 h
- H_033: 95.4 % seit Start · 87.2 % in den letzten 24 h
- H_035: 95.3 % seit Start · 87.2 % in den letzten 24 h
- H_036: 95.3 % seit Start · 87.2 % in den letzten 24 h
- H_037: 95.4 % seit Start · 87.2 % in den letzten 24 h
- H_040: 98.3 % seit Start · 87.2 % in den letzten 24 h
- H_041: 96.7 % seit Start · 87.2 % in den letzten 24 h

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_036-normal · Trade 2: BNB/USDT · Kauf 2026-12-20 21:30 UTC zu 452.7

**Einsatz:** 1817.59 USDT, Risiko bis Stop 11.65 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-20 21:15 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **BNB** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46873 vs. 46423** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.61 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **451.805673 vs. 449.870512** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **451.100000** (Regel: über 449.870512)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 450.500000, RSI 52** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **452.600000** (Regel: über 452.100000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.28 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.64 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.28 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 449.797 (-0.64 %)

**Status:** noch offen, aktuell 450.7 (-0.44 %)

#### H_036-normal · Trade 1: ENA/USDT · Kauf 2026-12-20 21:30 UTC zu 0.1272

**Einsatz:** 6172.19 USDT, Risiko bis Stop 50.00 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-20 21:15 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ENA** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46873 vs. 46423** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.61 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **0.127309 vs. 0.125062** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **0.126800** (Regel: über 0.125062)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 0.126600, RSI 51** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **0.127200** (Regel: über 0.127000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.62 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.81 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.62 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 0.12617 (-0.81 %)

**Status:** noch offen, aktuell 0.1244 (-2.20 %)

#### H_036-aggressiv · Trade 1: ENA/USDT · Kauf 2026-12-20 21:30 UTC zu 0.1272

**Einsatz:** 9900.00 USDT, Risiko bis Stop 80.20 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-20 21:15 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ENA** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46873 vs. 46423** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.61 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **0.127309 vs. 0.125062** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **0.126800** (Regel: über 0.125062)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 0.126600, RSI 51** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **0.127200** (Regel: über 0.127000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.62 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.81 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.62 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 0.12617 (-0.81 %)

**Status:** noch offen, aktuell 0.1244 (-2.20 %)

#### H_036-fix2 · Trade 1: ENA/USDT · Kauf 2026-12-20 21:30 UTC zu 0.1272

**Einsatz:** 9900.00 USDT, Risiko bis Stop 80.20 USDT · Profil fix2 · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-20 21:15 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ENA** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **46873 vs. 46423** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.61 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **0.127309 vs. 0.125062** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **0.126800** (Regel: über 0.125062)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 0.126600, RSI 51** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **0.127200** (Regel: über 0.127000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.62 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.81 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.62 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 0.12617 (-0.81 %)

**Status:** noch offen, aktuell 0.1244 (-2.20 %)

