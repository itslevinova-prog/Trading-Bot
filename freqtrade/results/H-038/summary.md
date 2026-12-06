# H-038 Kurzfrist-Trend – Ergebnis: **verworfen (rejected)**

Netto nach 0,1 % Gebühr pro Seite, Binance Spot, 10'000 USDT pro Kalenderjahr (Wallet-Reset pro Jahr). Kein Score-System.

## Entwicklung 2020–2022 (Profil normal)

| Variante | Trades | Trefferquote | Profit-Faktor | Netto | Max-DD (schlechtestes Jahr) |
|---|---:|---:|---:|---:|---:|
| v1 | 3011 | 26.5 % | 0.43 | -226.4 % | 79.3 % |
| v2 | 2567 | 26.4 % | 0.43 | -209.8 % | 76.0 % |

Gewählt nach fester Regel: **v1**.

## Test 2023 (einmalig)

| Profil | Trades | Profit-Faktor | Netto | Max-DD |
|---|---:|---:|---:|---:|
| vorsichtig | 916 | 0.40 | -52.8 % | 52.8 % |
| normal | 1115 | 0.41 | -82.2 % | 82.2 % |
| aggressiv | 1127 | 0.42 | -96.2 % | 96.2 % |

## 2020–2023 gesamt (Profil normal)

| Jahr | Trades | Gewinn (USDT) | Profit-Faktor |
|---|---:|---:|---:|
| 2020 | 1146 | -7847 | 0.46 |
| 2021 | 1142 | -7849 | 0.45 |
| 2022 | 723 | -6942 | 0.38 |
| 2023 | 1115 | -8220 | 0.41 |

- Brutto-Vorteil pro Trade: -0.865 % (nötig: ≥ 0,400 %) – schon **vor** Gebühren deutlich negativ
- Trefferquote: 26 %
- lookahead-analysis: kein Bias
- Ausstiege: trailing_stop_loss 2953, stop_loss 1078, h038_channel_exit 91, force_exit 3, lab_time_stop 1
- Ursache: Ausbrüche über das 24h-Hoch auf 1h-Kerzen drehen meist sofort; Kauf am lokalen Hoch, der nachziehende Stop schliesst mit Verlust (wie H-002 und H-034).

## Erfolgskriterien

- ❌ Profit-Faktor 2023 ≥ 1,2
- ✅ ≥ 100 Trades 2020–2023
- ❌ ≥ 3 von 4 Jahren positiv
- ❌ Max-Drawdown normal < 20 %
- ❌ Brutto-Vorteil ≥ 2× Roundtrip-Kosten
- ❌ Stresslauf ≥ −5 %
- ✅ lookahead-analysis ohne Bias
