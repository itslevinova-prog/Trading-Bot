# H-034 Volumen-Explosion – Ergebnis: **verworfen (rejected)**

Alle Zahlen netto nach 0,1 % Gebühr pro Seite, Binance Spot, Start 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr wegen Speicher, siehe PR #64).

## Entwicklung 2020–2022 (Profil normal)

| Variante | Einsatz | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) | Ø Haltedauer |
|---|---|---:|---:|---:|---:|---:|---:|
| v1 | fixed | 8169 | 12.8 % | 0.19 | -294.6 % | 99.4 % | 23 min |
| v1 | score | 6510 | 12.9 % | 0.18 | -297.8 % | 99.7 % | 23 min |
| v2 | fixed | 7512 | 11.5 % | 0.18 | -286.3 % | 99.6 % | 19 min |
| v2 | score | 5833 | 11.7 % | 0.16 | -292.4 % | 99.8 % | 19 min |

Gewählt nach Regel «höchster Profit-Faktor 2020–2022, Profil normal, fixer Einsatz»: **v1**.

## Test 2023 (einmalig)

| Profil | Einsatz | Trades | Profit-Faktor | Netto | Max-DD |
|---|---|---:|---:|---:|---:|
| vorsichtig | fixed | 2924 | 0.16 | -90.8 % | 90.8 % |
| vorsichtig | score | 2279 | 0.14 | -94.6 % | 94.6 % |
| normal | fixed | 2957 | 0.16 | -99.2 % | 99.2 % |
| normal | score | 2230 | 0.13 | -99.7 % | 99.7 % |
| aggressiv | fixed | 2077 | 0.16 | -99.9 % | 99.9 % |
| aggressiv | score | 1477 | 0.12 | -100.0 % | 100.0 % |

Einsatzmodus nach Regel aus #55: **fixed**.

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 2028 | -9599 | 0.18 |
| 2021 | 3423 | -9938 | 0.23 |
| 2022 | 2718 | -9921 | 0.16 |
| 2023 | 2957 | -9917 | 0.16 |

- Brutto-Vorteil pro Trade: -1.071 % (nötig: ≥ 0,400 %)
- Stresslauf (0,2 % pro Seite): -395.9 %
- lookahead-analysis: kein Bias (20 Signale geprüft)
- Ausstiege: trailing_stop_loss 4712, h034_distribution 4627, stop_loss 1640, lab_time_stop 147

## Erfolgskriterien

- ❌ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ❌ ≥ 3 von 4 Jahren positiv
- ❌ Max-Drawdown normal < 20 %
- ❌ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ❌ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
