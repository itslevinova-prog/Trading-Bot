# H-036 Trend-Rücksetzer – Ergebnis: **verworfen (rejected)**

Netto nach 0,1 % Gebühr pro Seite, Binance Spot, 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr). Kein Score-System, darum sind fixed und score identisch.

## Entwicklung 2020–2022 (Profil normal)

| Variante | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) |
|---|---:|---:|---:|---:|---:|
| v1 | 7748 | 37.6 % | 0.59 | -281.8 % | 94.8 % |
| v2 | 9153 | 38.1 % | 0.59 | -286.6 % | 97.3 % |

Gewählt: **v1**.

## Test 2023 (einmalig)

| Profil | Trades | Profit-Faktor | Netto | Max-DD |
|---|---:|---:|---:|---:|
| vorsichtig | 2162 | 0.42 | -79.3 % | 79.3 % |
| normal | 2670 | 0.44 | -95.7 % | 95.8 % |
| aggressiv | 2420 | 0.41 | -99.4 % | 99.4 % |
| fix2 | 1699 | 0.49 | -99.4 % | 99.4 % |

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 3133 | -9445 | 0.64 |
| 2021 | 2816 | -9460 | 0.66 |
| 2022 | 1799 | -9273 | 0.41 |
| 2023 | 2670 | -9566 | 0.44 |

- Brutto-Vorteil pro Trade: -0.170 % (nötig: ≥ 0,400 %) – schon **vor** Gebühren negativ
- Stresslauf (0,2 % pro Seite): -392.1 %
- Ausstiege: stop_loss 5860, trailing_stop_loss 2567, lab_time_stop 1131, h036_target 860
- Hauptursache: Der Stop (mindestens 0,6 %) wird auf 15m-Kerzen meist vom normalen Rauschen ausgelöst; das 2R-Ziel wird selten erreicht.

## Erfolgskriterien

- ❌ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ❌ ≥ 3 von 4 Jahren positiv
- ❌ Max-Drawdown normal < 20 %
- ❌ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ❌ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
