# H-041 KI-Bot – Plausibilitätstest

Ein einziger kurzer Lauf aus dem Workflow `freqtrade-ai-check.yml` (06.12.2026), kein Optimieren. Image `freqtradeorg/freqtrade:2026.10_freqai` (LightGBM 4.7.0), Variante v1, Profil normal, 20 feste Coins, FreqAI-Backtest 1. Oktober bis 30. November 2025 mit Neutraining alle 7 Tage. Gebühr 0,10 % je Seite.

| Kennzahl | Ergebnis |
|---|---:|
| Markt im Zeitraum (Durchschnitt der Coins) | −37,4 % |
| Trades | 466 (7,6 pro Tag) |
| Trefferquote | 44,2 % |
| Nettoergebnis | −2’981 USDT (−29,8 %) |
| Profit-Faktor | 0,60 |
| Max. Drawdown | 33,7 % |

| Verkaufsgrund | Trades | Ergebnis |
|---|---:|---:|
| KI sagt fallende Kurse | 203 | +2’457 USDT (69,5 % Treffer) |
| Zeit-Stop 12 h | 129 | +292 USDT |
| Stop | 134 | −5’730 USDT |

**Einordnung:** Technisch funktioniert alles: Die Modelle trainieren in rund 1,6 Sekunden pro Coin, und der Live-Dry-Run hat 15 Minuten lang trainiert und Vorhersagen gemacht. Das Ergebnis ist trotzdem negativ. Die vom Modell ausgelösten Verkäufe waren profitabel, die Verluste kamen von Stops in einem Crash-Zeitraum (Markt −37 %). Zwei Monate in einem fallenden Markt sagen wenig über die Strategie aus. Bewertet wird gemäss Vorregistrierung im Live-Paper-Betrieb nach 100 Trades.
