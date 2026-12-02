# H-033 BTC-Lead-Lag – Ergebnis: **verworfen (rejected)**

Alle Zahlen netto nach 0,1 % Gebühr pro Seite, Binance Spot, Start 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr wegen Speicher, siehe PR #64).

## Entwicklung 2020–2022 (Profil normal)

| Variante | Einsatz | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) | Ø Haltedauer |
|---|---|---:|---:|---:|---:|---:|---:|
| v1 | fixed | 309 | 33.3 % | 0.64 | -27.5 % | 17.1 % | 26 min |
| v1 | score | 240 | 31.7 % | 0.61 | -40.9 % | 25.4 % | 26 min |
| v2 | fixed | 483 | 35.4 % | 0.83 | -21.2 % | 18.4 % | 42 min |
| v2 | score | 368 | 32.3 % | 0.77 | -35.4 % | 27.0 % | 42 min |

Gewählt nach Regel «höchster Profit-Faktor 2020–2022, Profil normal, fixer Einsatz»: **v2**.

## Test 2023 (einmalig)

| Profil | Einsatz | Trades | Profit-Faktor | Netto | Max-DD |
|---|---|---:|---:|---:|---:|
| vorsichtig | fixed | 128 | 0.72 | -5.1 % | 6.8 % |
| vorsichtig | score | 102 | 0.62 | -8.8 % | 10.7 % |
| normal | fixed | 126 | 0.69 | -10.3 % | 12.9 % |
| normal | score | 95 | 0.60 | -15.2 % | 18.2 % |
| aggressiv | fixed | 107 | 0.62 | -18.1 % | 21.4 % |
| aggressiv | score | 97 | 0.61 | -19.5 % | 23.2 % |

Einsatzmodus nach Regel aus #55: **fixed**.

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 107 | +161 | 1.06 |
| 2021 | 215 | -1773 | 0.68 |
| 2022 | 161 | -510 | 0.88 |
| 2023 | 126 | -1027 | 0.69 |

- Brutto-Vorteil pro Trade: 0.072 % (nötig: ≥ 0,400 %)
- Stresslauf (0,2 % pro Seite): -108.2 %
- lookahead-analysis: kein Bias (20 Signale geprüft)
- Ausstiege: stop_loss 388, h033_target 175, lab_time_stop 45, trailing_stop_loss 1

## Erfolgskriterien

- ❌ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ❌ ≥ 3 von 4 Jahren positiv
- ✅ Max-Drawdown normal < 20 %
- ❌ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ❌ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
