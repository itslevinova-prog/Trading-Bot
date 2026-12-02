# H-032 Kapitulations-Rebound – Ergebnis: **verworfen (rejected)**

Alle Zahlen netto nach 0,1 % Gebühr pro Seite, Binance Spot, Start 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr wegen Speicher, siehe PR #64).

## Entwicklung 2020–2022 (Profil normal)

| Variante | Einsatz | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) | Ø Haltedauer |
|---|---|---:|---:|---:|---:|---:|---:|
| v1 | fixed | 520 | 57.3 % | 0.71 | -25.1 % | 24.0 % | 126 min |
| v1 | score | 490 | 56.7 % | 0.72 | -30.0 % | 29.7 % | 125 min |
| v2 | fixed | 106 | 59.4 % | 0.78 | -3.4 % | 6.0 % | 155 min |
| v2 | score | 102 | 60.8 % | 0.92 | -1.6 % | 7.4 % | 155 min |

Gewählt nach Regel «höchster Profit-Faktor 2020–2022, Profil normal, fixer Einsatz»: **v2**.

## Test 2023 (einmalig)

| Profil | Einsatz | Trades | Profit-Faktor | Netto | Max-DD |
|---|---|---:|---:|---:|---:|
| vorsichtig | fixed | 33 | 0.98 | -0.0 % | 1.3 % |
| vorsichtig | score | 33 | 1.13 | +0.4 % | 1.8 % |
| normal | fixed | 39 | 1.05 | +0.2 % | 2.5 % |
| normal | score | 39 | 1.27 | +1.8 % | 3.6 % |
| aggressiv | fixed | 45 | 1.01 | +0.1 % | 6.4 % |
| aggressiv | score | 41 | 1.35 | +4.1 % | 6.6 % |

Einsatzmodus nach Regel aus #55: **score**.

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 38 | -36 | 0.95 |
| 2021 | 26 | +561 | 3.33 |
| 2022 | 38 | -687 | 0.31 |
| 2023 | 39 | +175 | 1.27 |

- Brutto-Vorteil pro Trade: 0.644 % (nötig: ≥ 0,400 %)
- Stresslauf (0,2 % pro Seite): -5.2 %
- lookahead-analysis: kein Bias (15 Signale geprüft)
- Ausstiege: h032_target 67, lab_time_stop 41, stop_loss 33

## Erfolgskriterien

- ✅ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ❌ ≥ 3 von 4 Jahren positiv
- ✅ Max-Drawdown normal < 20 %
- ✅ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ❌ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
