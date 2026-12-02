# H-035 Funding-Squeeze – Ergebnis: **verworfen (rejected)**

Alle Zahlen netto nach 0,1 % Gebühr pro Seite, Binance Spot, Start 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr wegen Speicher, siehe PR #64).

## Entwicklung 2020–2022 (Profil normal)

| Variante | Einsatz | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) | Ø Haltedauer |
|---|---|---:|---:|---:|---:|---:|---:|
| v1 | fixed | 3428 | 25.0 % | 0.88 | -93.2 % | 87.5 % | 166 min |
| v1 | score | 2691 | 25.2 % | 0.84 | -135.2 % | 90.2 % | 163 min |
| v2 | fixed | 1699 | 25.1 % | 0.82 | -85.9 % | 53.5 % | 158 min |
| v2 | score | 1483 | 24.3 % | 0.78 | -126.4 % | 68.7 % | 153 min |

Gewählt nach Regel «höchster Profit-Faktor 2020–2022, Profil normal, fixer Einsatz»: **v1**.

## Test 2023 (einmalig)

| Profil | Einsatz | Trades | Profit-Faktor | Netto | Max-DD |
|---|---|---:|---:|---:|---:|
| vorsichtig | fixed | 1223 | 0.76 | -41.4 % | 49.7 % |
| vorsichtig | score | 1024 | 0.71 | -57.2 % | 65.3 % |
| normal | fixed | 1285 | 0.76 | -67.5 % | 75.3 % |
| normal | score | 1062 | 0.72 | -80.9 % | 86.3 % |
| aggressiv | fixed | 1218 | 0.79 | -84.7 % | 89.7 % |
| aggressiv | score | 1026 | 0.78 | -91.0 % | 95.1 % |

Einsatzmodus nach Regel aus #55: **fixed**.

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 906 | -1529 | 0.95 |
| 2021 | 805 | +925 | 1.03 |
| 2022 | 1717 | -8720 | 0.64 |
| 2023 | 1285 | -6752 | 0.76 |

- Brutto-Vorteil pro Trade: -0.018 % (nötig: ≥ 0,400 %)
- Stresslauf (0,2 % pro Seite): -298.3 %
- lookahead-analysis: kein Bias (20 Signale geprüft)
- Ausstiege: stop_loss 3423, h035_target 734, h035_funding_normal 358, lab_time_stop 197, force_exit 1

## Erfolgskriterien

- ❌ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ❌ ≥ 3 von 4 Jahren positiv
- ❌ Max-Drawdown normal < 20 %
- ❌ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ❌ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
