# Binance Paper-Trading-Bot v4 – mehrere Paare, gemeinsame Kasse

Long-only SMA-Crossover mit Trend-/ADX-Filter und ATR-Trailing-Stop, gleichzeitig auf mehreren Paaren
(Standard: BTC/USDT, ETH/USDT, SOL/USDT). **Nur Paper-Trading:** öffentliche Marktdaten, keine API-Keys,
keine echten Orders.

## Installation (Ubuntu 22.04 / 24.04, getestet unter 24.04)
```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip   # 'python3-venv' fehlt auf Ubuntu oft
cd trading_bot_v4
python3 -m venv .venv                                   # eigene Umgebung (nötig seit Ubuntu 23.04, PEP 668)
source .venv/bin/activate                               # in JEDEM neuen Terminal wiederholen
pip install -r requirements.txt
python bot.py --help                                    # Test: zeigt alle Optionen
```
- Ohne `source .venv/bin/activate` heißt der Befehl `.venv/bin/python bot.py ...`. Auf Ubuntu gibt es
  außerhalb der Umgebung meist nur `python3`, nicht `python`.
- `pip install` direkt (ohne venv) bricht mit `externally-managed-environment` ab. Nutze nicht
  `--break-system-packages`, das kann Ubuntu-eigene Programme beschädigen.
- Dauerbetrieb im Hintergrund (z. B. auf einem Server): `sudo apt install -y tmux`, dann `tmux new -s bot`,
  Umgebung aktivieren, `python bot.py paper` starten und mit Strg+B, dann D, lösen. Zurück mit `tmux attach -t bot`.

## Schnellstart
```bash
python bot.py backtest --days 730 --plot --export   # Kennzahlen, Monte-Carlo, equity.png, CSV
python bot.py compare  --days 730                   # Wirkung jedes Filters und jedes einzelnen Symbols
python bot.py optimize --days 730                   # Walk-Forward (Out-of-Sample)
python bot.py paper                                 # Live-Kurse, virtuelle Orders
python -m pytest tests -q                           # 50 Tests
```
Anderes Universum: `--symbols BTC/USDT,ETH/USDT,BNB/USDT` (1–10 Paare, gleiche Quote-Währung).
Alle Parameter: `python bot.py --help`. Eigene Werte per Datei: `--config meine.json`
(`{"symbols": "BTC/USDT,ETH/USDT", "risk_per_trade": 0.005}`); CLI-Flags haben Vorrang.

## Wie das gemeinsame Risikobudget funktioniert
Alle Paare teilen sich **eine** Kasse. Pro Einstieg gilt (der kleinste Wert gewinnt):

| Grenze | Standard | Bedeutung |
|---|---|---|
| `risk_per_trade` | 1 % | Verlust bis zum Stop, in % des Gesamtkapitals |
| `max_portfolio_risk` | 3 % | Summe des offenen Risikos *aller* Positionen bis zu ihren Stops ("Heat") |
| `max_open_positions` | 3 | gleichzeitig offene Positionen |
| `max_position_pct` | 50 % | Anteil des Kapitals in einer einzigen Position |
| Kasse | – | kein Hebel; nie mehr kaufen als vorhanden |

- Zieht der Trailing-Stop nach, sinkt das offene Risiko der Position – das Budget wird wieder frei.
- Konkurrieren mehrere Signale in derselben Kerze um ein knappes Budget, bekommt das Symbol mit dem
  **höchsten ADX** (stärkster Trend) zuerst den Zuschlag. Nicht umgesetzte Signale werden gezählt und im Report genannt.
- Das Tagesverlust-Limit (`max_daily_loss`) gilt für das **Gesamtkonto** und schließt alle Positionen.
- Alle Symbole nutzen dieselben Parameter (auch im Walk-Forward) – das begrenzt Overfitting.

**Wichtig:** Krypto-Paare sind stark korreliert (oft 0,7–0,9). Drei Paare sind deshalb keine drei unabhängigen
Wetten; in Crashphasen fallen alle gleichzeitig. Der Backtest zeigt dir die Durchschnittskorrelation, und
`max_portfolio_risk` ist die Bremse, die das auffängt.

## Empfohlener Ablauf
1. `backtest` und `compare`: Was bringt welcher Filter, und lohnt sich die Streuung gegenüber "nur BTC"?
2. `optimize`: Halten die Ergebnisse Out-of-Sample? Sind die gewählten Parameter stabil?
3. Mehrere Zeiträume und Symbolauswahlen prüfen (Bullen-, Bären-, Seitwärtsmarkt).
4. Erst dann `paper` über mehrere Wochen laufen lassen und mit dem Backtest vergleichen.

## Paper-Modus: Verhalten
- Käufe zum **Ask**, Verkäufe zum **Bid** (plus `slippage`), Gebühren eingerechnet. Ein API-Aufruf für alle Ticker.
- Signale nur auf **abgeschlossenen** Kerzen (zeitbasiert erkannt); Kerzen werden nur zum Kerzenwechsel geladen.
- Ordergröße je Symbol auf Binance-Schrittweite gerundet; Mindestvolumen/-menge kommen von der Börse.
- Zustand in `paper_state.json` (+ `.bak`); defekte Datei führt zum Abbruch statt stillem Reset.
  State-Dateien aus Version 2/3 werden übernommen.
- Beenden: Strg+C, SIGTERM oder Datei `STOP` anlegen. Log in `bot.log` (rotierend).
- Börsenfehler: exponentielles Backoff, Benachrichtigung nach 5 Fehlern in Folge.
- Optional Telegram: `TELEGRAM_TOKEN`, `TELEGRAM_CHAT_ID` (Trades, Tageslimit, Tagesbericht inkl. Positionen und Heat).
- Trades landen in `paper_trades.csv` (mit Spalte `symbol`).

## Struktur
`tradingbot/` – `config` · `data` (Cache, Lücken, gemeinsamer Zeitraum) · `indicators` · `portfolio` (Account –
**dieselbe Klasse für Backtest und Paper**) · `backtest` · `analysis` · `paper` · `cli`.
`tests/` – u. a. Tests gegen Lookahead, für Risikobudget, Prioritäten, Datenlücken und die Paper-Schleife.

## Grenzen (bitte ernst nehmen)
- Kein Gewinnversprechen. Backtests unterschätzen Slippage, Ausfälle und Marktphasenwechsel.
- Paper-Trading füllt jede Order sofort zum Bid/Ask; echte Orders können teilweise oder verzögert gefüllt werden.
- Haben Symbole unterschiedlich lange Historien, gilt der gemeinsame Zeitraum. Fehlt in einem Symbol mitten im Test
  eine Kerze, kann dort in dieser Kerze nicht gehandelt werden; ein Exit-Signal genau vor der Lücke geht verloren,
  der Stop bleibt aktiv.
- Es gibt bewusst **keinen Live-Order-Code**. Der Schritt zu echtem Geld verlangt zusätzlich Order-Typen,
  Fill-Überwachung, Abgleich mit dem Börsenkonto und API-Keys ohne Auszahlungsrechte.
