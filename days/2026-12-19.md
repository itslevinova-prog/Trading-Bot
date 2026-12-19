# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-19 17:17 UTC · Turnier seit 2026-12-02 (16.9 Tage) · Start je Bot 10'000 USDT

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
| 19 | H_036 Trend-Rücksetzer (v1, fixed) | normal | 9,963.38 | -0.37 % | 0 | 2 | – | – | 0.00 % | 15.96 | 👻 Backtest: rejected |
| 20 | H_036 Trend-Rücksetzer (v1, fixed) | aggressiv | 9,960.68 | -0.39 % | 0 | 1 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |
| 21 | H_036 Trend-Rücksetzer (v1, fixed) | fix2 | 9,953.19 | -0.47 % | 0 | 1 | – | – | 0.00 % | 19.80 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -21.36 % (≙ 7,863.87 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

Anteil der Zeit, in der die Bots liefen – gemessen ab dem ersten Lauf des jeweiligen Bots und für die letzten 24 Stunden. Ein GitHub-Lauf dauert gut 5½ Stunden und startet am Ende selbst den nächsten; Lücken entstehen nur, wenn GitHub einen Lauf verspätet startet. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 97.5 % seit Start · 98.7 % in den letzten 24 h
- H_033: 95.8 % seit Start · 98.7 % in den letzten 24 h
- H_035: 95.8 % seit Start · 98.7 % in den letzten 24 h
- H_036: 95.8 % seit Start · 98.7 % in den letzten 24 h
- H_037: 95.9 % seit Start · 98.7 % in den letzten 24 h
- H_040: 99.1 % seit Start · 98.7 % in den letzten 24 h
- H_041: 97.3 % seit Start · 98.7 % in den letzten 24 h

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Abgeschaltet

- H_038: Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt (Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).
- H_039: Ersetzt durch H-040 US-Session-Momentum.
- H_034: Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier 95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).

## Letzte Trades mit Begründung

Die neuesten 15 Trades. Alle Trades: [journal.md](journal.md).

#### H_036-normal · Trade 2: ZEC/USDT · Kauf 2026-12-19 17:15 UTC zu 668.4

**Einsatz:** 1774.60 USDT, Risiko bis Stop 13.93 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 17:00 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **ZEC** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **47248 vs. 46339** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.14 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **672.365255 vs. 666.141884** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **666.300000** (Regel: über 666.141884)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 664.800000, RSI 44** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **668.500000** (Regel: über 666.800000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.57 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.79 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.57 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 663.152 (-0.79 %)

**Status:** noch offen, aktuell 667.7 (-0.10 %)

#### H_036-fix2 · Trade 1: HYPE/USDT · Kauf 2026-12-19 17:10 UTC zu 65.92

**Einsatz:** 9901.45 USDT, Risiko bis Stop 79.78 USDT · Profil fix2 · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 16:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **HYPE** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **47248 vs. 46339** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.14 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **65.916454 vs. 65.285935** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **66.000000** (Regel: über 65.285935)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 65.590000, RSI 50** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **66.000000** (Regel: über 65.900000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.61 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.81 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.61 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 65.3889 (-0.81 %)

**Status:** noch offen, aktuell 65.74 (-0.27 %)

#### H_036-aggressiv · Trade 1: HYPE/USDT · Kauf 2026-12-19 17:09 UTC zu 65.87

**Einsatz:** 9901.45 USDT, Risiko bis Stop 79.78 USDT · Profil aggressiv · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 16:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **HYPE** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **47248 vs. 46339** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.14 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **65.916454 vs. 65.285935** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **66.000000** (Regel: über 65.285935)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 65.590000, RSI 50** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **66.000000** (Regel: über 65.900000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.61 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.81 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.61 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 65.3393 (-0.81 %)

**Status:** noch offen, aktuell 65.74 (-0.20 %)

#### H_036-normal · Trade 1: HYPE/USDT · Kauf 2026-12-19 17:09 UTC zu 65.94

**Einsatz:** 6206.34 USDT, Risiko bis Stop 50.01 USDT · Profil normal · Einsatzmodus fixed · Bonuspunkte 0 → Faktor ×1.0

**Signalkerze:** 2026-12-19 16:45 UTC · Strategie H-036 Trend-Rücksetzer

**Warum gekauft (Pflichtregeln):**
- ✅ Coin-Auswahl: **HYPE** (Regel: Top 20 nach Volumen, keine Wrapped-/Gold-Tokens)
- ✅ Markt: BTC 4h über EMA 50: **47248 vs. 46339** (Regel: BTC-Schluss über EMA 50)
- ✅ Markt: BTC letzte Stunde: **-0.14 %** (Regel: nicht mehr als −1 %)
- ✅ Coin-Trend 1h: EMA 20 über EMA 50: **65.916454 vs. 65.285935** (Regel: EMA 20 > EMA 50)
- ✅ Coin-Kurs 1h über EMA 50: **66.000000** (Regel: über 65.285935)
- ✅ Rücksetzer in der letzten Stunde (15m): **Tief 65.590000, RSI 50** (Regel: Tief an/unter EMA 20 oder RSI < 40)
- ✅ Umkehr: 15m-Schluss über Hoch der Vorkerze: **66.000000** (Regel: über 65.900000)
- ✅ Kursziel lohnt sich nach Gebühren: **+1.61 %** (Regel: mindestens +1 %)

**Plan zum Ausstieg:**
- Stop unter dem Rücksetzer-Tief − 0,5 ATR (-0.81 %, 0,6–3 %)
- Ziel: 2 × Risiko (+1.61 %)
- Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)
- Zeit-Stop nach 8 Stunden
- Stop-Preis beim Einstieg: 65.4087 (-0.81 %)

**Status:** noch offen, aktuell 65.74 (-0.30 %)

