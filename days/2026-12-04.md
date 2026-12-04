# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-04 13:13 UTC · Turnier seit 2026-12-02 (1.7 Tage) · Start je Bot 10'000 USDT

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
| 10 | H_034 Volumen-Explosion (v1, fixed) | vorsichtig | 9,953.63 | -0.46 % | 3 | 0 | 0.00 % | 0.00 | 0.46 % | 6.18 | 👻 Backtest: rejected |
| 11 | H_034 Volumen-Explosion (v1, fixed) | normal | 9,895.29 | -1.05 % | 4 | 0 | 0.00 % | 0.00 | 1.05 % | 17.30 | 👻 Backtest: rejected |
| 12 | H_034 Volumen-Explosion (v1, fixed) | aggressiv | 9,822.42 | -1.78 % | 3 | 0 | 0.00 % | 0.00 | 1.78 % | 26.39 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -13.25 % (≙ 8,674.61 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 13.6 %
- H_033: 13.6 %
- H_034: 13.6 %
- H_035: 13.6 %

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Letzte Trades

**H_034-vorsichtig**
- 2026-12-04 10:40 ALGO/USDT h034_volume_burst → stop_loss: -24.10 USDT
- 2026-12-04 11:30 WBTC/USDT h034_volume_burst → h034_distribution: -17.54 USDT
- 2026-12-04 12:45 MSTRB/USDT h034_volume_burst → h034_distribution: -4.72 USDT

**H_034-normal**
- 2026-12-04 09:45 ALGO/USDT h034_volume_burst → h034_distribution: -9.96 USDT
- 2026-12-04 10:40 ALGO/USDT h034_volume_burst → stop_loss: -50.08 USDT
- 2026-12-04 11:30 WBTC/USDT h034_volume_burst → h034_distribution: -34.96 USDT
- 2026-12-04 12:45 MSTRB/USDT h034_volume_burst → h034_distribution: -9.71 USDT

**H_034-aggressiv**
- 2026-12-04 10:45 CKB/USDT h034_volume_burst → h034_distribution: -88.40 USDT
- 2026-12-04 11:30 WBTC/USDT h034_volume_burst → h034_distribution: -71.12 USDT
- 2026-12-04 12:45 MSTRB/USDT h034_volume_burst → h034_distribution: -18.06 USDT

