# Daytrading-Lab – Bot-Turnier (Dry-Run)

Stand: 2026-12-04 19:04 UTC · Turnier seit 2026-12-02 (2.0 Tage) · Start je Bot 10'000 USDT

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
| 10 | H_034 Volumen-Explosion (v1, fixed) | vorsichtig | 9,944.73 | -0.55 % | 4 | 0 | 0.00 % | 0.00 | 0.55 % | 6.17 | 👻 Backtest: rejected |
| 11 | H_034 Volumen-Explosion (v1, fixed) | normal | 9,880.45 | -1.20 % | 4 | 0 | 0.00 % | 0.00 | 1.20 % | 12.29 | 👻 Backtest: rejected |
| 12 | H_034 Volumen-Explosion (v1, fixed) | aggressiv | 9,789.84 | -2.10 % | 5 | 0 | 20.00 % | 0.08 | 2.10 % | 28.08 | 👻 Backtest: rejected |

## Vergleich

- BTC kaufen und halten seit Turnierstart: -17.58 % (≙ 8,242.05 USDT)
- NostalgiaForInfinity: nicht im Turnier (optional laut #60, bewusst weggelassen, um die Runner-Ressourcen für die vier Hypothesen zu nutzen).

## Laufzeit-Abdeckung

GitHub-Jobs dürfen höchstens 6 Stunden laufen; zwischen den Läufen gibt es Lücken. In Lücken werden keine Trades erfunden; offene Positionen bleiben bestehen.

- H_032: 11.9 %
- H_033: 11.9 %
- H_034: 11.9 %
- H_035: 11.9 %

## Pausiert

- H_035: Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern erreichbar ist; Bot läuft, kann aber nicht einsteigen.

## Letzte Trades

**H_034-vorsichtig**
- 2026-12-04 13:59 KORUB/USDT h034_volume_burst → stop_loss: -23.45 USDT
- 2026-12-04 15:05 SNDKB/USDT h034_volume_burst → trailing_stop_loss: -20.55 USDT
- 2026-12-04 15:30 SOXSB/USDT h034_volume_burst → h034_distribution: -4.72 USDT
- 2026-12-04 16:00 KORUB/USDT h034_volume_burst → h034_distribution: -6.55 USDT

**H_034-normal**
- 2026-12-04 13:59 KORUB/USDT h034_volume_burst → stop_loss: -53.44 USDT
- 2026-12-04 15:05 SNDKB/USDT h034_volume_burst → stop_loss: -42.74 USDT
- 2026-12-04 15:30 SOXSB/USDT h034_volume_burst → h034_distribution: -10.37 USDT
- 2026-12-04 16:00 KORUB/USDT h034_volume_burst → h034_distribution: -13.00 USDT

**H_034-aggressiv**
- 2026-12-04 13:59 KORUB/USDT h034_volume_burst → stop_loss: -102.53 USDT
- 2026-12-04 15:05 SNDKB/USDT h034_volume_burst → trailing_stop_loss: -82.64 USDT
- 2026-12-04 15:30 SOXSB/USDT h034_volume_burst → h034_distribution: -18.61 USDT
- 2026-12-04 15:32 MMT/USDT h034_volume_burst → trailing_stop_loss: +19.44 USDT
- 2026-12-04 16:00 KORUB/USDT h034_volume_burst → h034_distribution: -25.83 USDT

