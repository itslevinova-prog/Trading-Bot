# H-037 Swing-Ausbruch – Ergebnis: **verworfen (rejected)**

Netto nach 0,1 % Gebühr pro Seite, Binance Spot, 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr, offene Trades werden am 31.12. geschlossen). Kein Score-System.

Bisher beste Daytrading-Lab-Hypothese: 2020–2022 positiv, aber der unberührte Test 2023 war negativ.

## Entwicklung 2020–2022 (Profil normal)

| Variante | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) |
|---|---:|---:|---:|---:|---:|
| v1 | 565 | 37.2 % | 1.12 | +17.3 % | 10.4 % |
| v2 | 505 | 38.2 % | 1.17 | +21.8 % | 8.6 % |

Gewählt nach fester Regel: **v2**.

## Test 2023 (einmalig)

| Profil | Trades | Profit-Faktor | Netto | Max-DD |
|---|---:|---:|---:|---:|
| vorsichtig | 154 | 0.88 | -2.0 % | 4.8 % |
| normal | 207 | 0.85 | -6.8 % | 14.0 % |
| aggressiv | 238 | 0.85 | -15.6 % | 28.8 % |
| fix2 | 192 | 0.74 | -34.7 % | 40.6 % |

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 212 | +806 | 1.15 |
| 2021 | 213 | +1349 | 1.24 |
| 2022 | 80 | +29 | 1.02 |
| 2023 | 207 | -677 | 0.85 |

- Brutto-Vorteil pro Trade: 0.398 % (nötig: ≥ 0,400 %)
- Stresslauf (0,2 % pro Seite): +1.3 %
- lookahead-analysis: kein Bias (20 Signale)
- Ausstiege: trailing_stop_loss 480, stop_loss 218, h037_channel_exit 9, force_exit 4, lab_time_stop 1

## Erfolgskriterien

- ❌ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ✅ ≥ 3 von 4 Jahren positiv
- ✅ Max-Drawdown normal < 20 %
- ❌ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ✅ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
