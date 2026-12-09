# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-09 19:14 UTC · Turnier seit 2026-12-02 (7.0 Tage) · Start je Bot 10'000 USDT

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
| 19 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 9,981.81 | -0.18 % | 0 | 1 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |
| 20 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 9,963.56 | -0.36 % | 0 | 2 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |
| 21 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 9,961.47 | -0.39 % | 1 | 1 | 0.00 % | 0.00 | 0.24 % | 15.96 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -16.87 % (≙ 8,312.92 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 93.6 % seit Start · 98.8 % in den letzten 24 h
- H_033: 88.1 % seit Start · 98.8 % in den letzten 24 h
- H_035: 93.5 % seit Start · 98.8 % in den letzten 24 h
- H_036: 93.4 % seit Start · 98.8 % in den letzten 24 h
- H_037: 93.6 % seit Start · 98.8 % in den letzten 24 h
- H_040: 99.2 % seit Start · 98.8 % in den letzten 24 h
- H_041: 99.2 % seit Start · 98.8 % in den letzten 24 h

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_036-normal · Trade 2: XAUT/USDT · Kauf 2026-12-09 19:06 UTC zu 3720.06

**Einsatz:** 3893.79 USDT, Risiko bis Stop 23.36 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-09 18:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **XAUT** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **50578 vs. 50191** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **+0.24 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **3761.016900 vs. 3755.333157** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **3768.380000** (Regel: über 3755.333157)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 3757.770000, RSI 52** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **3768.380000** (Regel: über 3765.720000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.20 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.60 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.20 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 3697.74 (-0.60 %)

**Verkauf:** 2026-12-09 19:10 UTC zu 3704.86 (-0.41 %) → **-23.68 USDT** · Grund: Stop getroffen (geplanter Stop)

#### H_036-fix2 · Trade 1: SOL/USDT · Kauf 2026-12-09 19:06 UTC zu 61.25

**Einsatz:** 9899.96 USDT, Risiko bis Stop 120.96 USDT · Profil fix2 · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-09 18:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **SOL** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **50578 vs. 50191** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **+0.24 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **61.165035 vs. 60.594244** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **62.460000** (Regel: über 60.594244)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 61.890000, RSI 59** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **62.460000** (Regel: über 62.290000)
- ✅ Kursziel lohnt sich nach Gebühren: **+2.44 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-1.22 %, 0,6–3 %)
- Ziel: 2 × Risiko (+2.44 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 60.5016 (-1.22 %)

**Status:** noch offen, aktuell 61.26 (+0.02 %)

#### H_036-aggressiv · Trade 2: XAUT/USDT · Kauf 2026-12-09 19:06 UTC zu 3719.52

**Einsatz:** 1715.07 USDT, Risiko bis Stop 10.29 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-09 18:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **XAUT** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **50578 vs. 50191** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **+0.24 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **3761.016900 vs. 3755.333157** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **3768.380000** (Regel: über 3755.333157)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 3757.770000, RSI 52** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **3768.380000** (Regel: über 3765.720000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.20 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.60 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.20 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 3697.2 (-0.60 %)

**Status:** noch offen, aktuell 3712.32 (-0.19 %)

#### H_036-aggressiv · Trade 1: SOL/USDT · Kauf 2026-12-09 19:06 UTC zu 61.36

**Einsatz:** 8184.63 USDT, Risiko bis Stop 100.00 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-09 18:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **SOL** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **50578 vs. 50191** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **+0.24 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **61.165035 vs. 60.594244** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **62.460000** (Regel: über 60.594244)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 61.890000, RSI 59** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **62.460000** (Regel: über 62.290000)
- ✅ Kursziel lohnt sich nach Gebühren: **+2.44 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-1.22 %, 0,6–3 %)
- Ziel: 2 × Risiko (+2.44 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 60.6103 (-1.22 %)

**Status:** noch offen, aktuell 61.26 (-0.16 %)

#### H_036-normal · Trade 1: SOL/USDT · Kauf 2026-12-09 19:06 UTC zu 61.36

**Einsatz:** 4092.96 USDT, Risiko bis Stop 50.01 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-09 18:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **SOL** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **50578 vs. 50191** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **+0.24 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **61.165035 vs. 60.594244** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **62.460000** (Regel: über 60.594244)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 61.890000, RSI 59** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **62.460000** (Regel: über 62.290000)
- ✅ Kursziel lohnt sich nach Gebühren: **+2.44 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-1.22 %, 0,6–3 %)
- Ziel: 2 × Risiko (+2.44 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 60.6103 (-1.22 %)

**Status:** noch offen, aktuell 61.26 (-0.16 %)

