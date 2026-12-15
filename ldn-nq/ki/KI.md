# KI-Filter-Test (H-044)

2722 Setups (Sweep + BOS, mit und ohne SMT) aus London- und US-Session. Für jedes Testjahr lernt das Modell nur aus den Jahren davor (mindestens 2). Bewertet werden die Testjahre 2023–2026. Ergebnis je Setup in R nach Kosten (1 R = geplantes Risiko von 1 % des Kontos). Überlappende Positionen werden nicht ausgeschlossen. Die KI handelt nur die besten 30 % bzw. 15 % der Setups; die Grenze dafür stammt nur aus den Trainingsjahren und war vor dem Test festgelegt.

## Gesamt über alle Testjahre

| Strategie | Trades | Ziel erreicht | Ø R pro Trade | Summe R | Profit-Faktor | Zufall gleich gut oder besser |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| alle Setups (ohne KI) | 1730 | 27,6 % | -0.070 | -120.5 | 0,77 | – |
| nur mit SMT (Regel) | 583 | 27,4 % | -0.071 | -41.2 | 0,77 | 54% |
| KI Gradient Boosting, beste 30% | 461 | 29,7 % | -0.069 | -31.9 | 0,79 | 49% |
| KI Gradient Boosting, beste 15% | 210 | 32,9 % | -0.036 | -7.6 | 0,89 | 23% |
| KI Logistische Regression, beste 30% | 490 | 29,0 % | -0.088 | -43.2 | 0,73 | 76% |
| KI Logistische Regression, beste 15% | 207 | 27,1 % | -0.080 | -16.6 | 0,74 | 58% |

*Zufall gleich gut oder besser*: Anteil von 1000 zufälligen Auswahlen gleicher Grösse aus allen Setups der Testjahre, die mindestens dieselbe Summe R erreichen. Weil vier KI-Varianten getestet werden, sollte die beste unter etwa 1 % liegen, damit sie kaum noch durch Glück zu erklären ist.

## Pro Testjahr (Summe R / Trades)

| Strategie | 2023 | 2024 | 2025 | 2026 |
| --- | ---: | ---: | ---: | ---: |
| alle Setups (ohne KI) | -38.2 / 480 | -41.8 / 448 | -10.2 / 431 | -30.3 / 371 |
| nur mit SMT (Regel) | -15.8 / 179 | -9.3 / 157 | -3.0 / 120 | -13.1 / 127 |
| KI Gradient Boosting, beste 30% | -16.7 / 135 | -4.3 / 125 | -1.2 / 113 | -9.7 / 88 |
| KI Gradient Boosting, beste 15% | -4.2 / 60 | +0.4 / 55 | +1.0 / 54 | -4.8 / 41 |
| KI Logistische Regression, beste 30% | -17.0 / 168 | -14.6 / 134 | +0.7 / 114 | -12.4 / 74 |
| KI Logistische Regression, beste 15% | -13.0 / 79 | -6.5 / 53 | +6.2 / 42 | -3.4 / 33 |

## Nur London-Session

| Strategie | Trades | Ø R pro Trade | Summe R | Profit-Faktor |
| --- | ---: | ---: | ---: | ---: |
| alle Setups (ohne KI) | 1050 | -0.078 | -82.1 | 0,76 |
| nur mit SMT (Regel) | 310 | -0.090 | -28.0 | 0,73 |
| KI Gradient Boosting, beste 30% | 291 | -0.052 | -15.2 | 0,84 |
| KI Gradient Boosting, beste 15% | 126 | -0.015 | -1.9 | 0,95 |
| KI Logistische Regression, beste 30% | 379 | -0.091 | -34.5 | 0,73 |
| KI Logistische Regression, beste 15% | 164 | -0.112 | -18.3 | 0,66 |

## Nur US-Session

| Strategie | Trades | Ø R pro Trade | Summe R | Profit-Faktor |
| --- | ---: | ---: | ---: | ---: |
| alle Setups (ohne KI) | 680 | -0.056 | -38.4 | 0,80 |
| nur mit SMT (Regel) | 273 | -0.048 | -13.2 | 0,83 |
| KI Gradient Boosting, beste 30% | 170 | -0.099 | -16.7 | 0,71 |
| KI Gradient Boosting, beste 15% | 84 | -0.068 | -5.7 | 0,79 |
| KI Logistische Regression, beste 30% | 111 | -0.079 | -8.7 | 0,76 |
| KI Logistische Regression, beste 15% | 43 | +0.040 | +1.7 | 1,18 |

Ein Ø R über 0 nach Kosten in mehreren Testjahren wäre ein Hinweis auf einen echten Vorteil; ein einzelnes gutes Jahr nicht.
