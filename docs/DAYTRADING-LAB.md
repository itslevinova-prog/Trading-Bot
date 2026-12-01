# Daytrading-Lab

Das Lab verwendet Freqtrade 2026.10 im gepinnten offiziellen Docker-Image. Installiere Docker Desktop mit Docker Compose v2. Unter Windows kann PowerShell direkt die Docker-Befehle ausführen. Die kürzeren Make-Befehle funktionieren mit GNU Make, zum Beispiel in WSL mit aktivierter Docker-Desktop-Integration.

Wechsle im Repo zuerst in den Ordner `freqtrade/`.

| Aufgabe | Make | Docker Compose |
|---|---|---|
| Historische Kerzen laden | `make download` | `docker compose run --rm lab download` |
| Beispielstrategie testen | `make backtest` | `docker compose run --rm lab backtest` |
| Lookahead-Bias prüfen | `make lookahead` | `docker compose run --rm lab lookahead` |
| Dry-Run mit FreqUI starten | `make dryrun` | `docker compose run --rm --service-ports lab dryrun` |

Der Download verwendet standardmässig BTC/USDT und ETH/USDT auf Binance Spot für die Intervalle 5m, 15m, 1h und 1d. Weitere feste USDT-Paare lassen sich mit `--pairs` angeben. Für eine Erweiterung vorhandener Daten in die Vergangenheit nutze beim Download `--prepend`. Unter Make werden Optionen via `ARGS="..."` weitergegeben. Der Dry-Run bildet seine eigene Liste aus den 40 volumenstärksten USDT-Märkten und filtert Stablecoins, Fiat-Paare, Märkte unter 30 Tagen und Spreads über 0,5 % aus. Ein historischer Test nutzt die explizit gewählten Paare und vermeidet die Auswahl anhand des heutigen Volumens.

Historische Befehle akzeptieren nur abgeschlossene UTC-Zeiträume zwischen dem 1. Januar 2020 und dem 31. Dezember 2023. Das zweite Datum in `--timerange YYYYMMDD-YYYYMMDD` ist exklusiv. Für den ganzen Dezember 2023 gilt somit `--timerange 20231201-20240101`. Die Lab-Kommandos lehnen spätere Daten und offene Zeiträume ab. Kerzen und rohe Backtest-Ausgaben bleiben unter `freqtrade/user_data/` und werden ignoriert. Die Beispielstrategie dient dem Rauchtest. Der historische Test simuliert 0,1 % Gebühr je Seite.

Für FreqUI kopiere `.env.example` nach `.env` und trage dort ein eigenes lokales Passwort bei `LAB_UI_PASSWORD` ein. In PowerShell geht das Kopieren mit `Copy-Item .env.example .env`. Nach dem Start ist FreqUI unter `http://127.0.0.1:8080` mit dem Benutzernamen `lab` erreichbar. Mit Strg+C beendest du den Prozess. Die Datenbank `user_data/lab.sqlite` bleibt für den nächsten Lauf erhalten.

**Dry-Run only, keine Gewinnprognose.** Das Startguthaben von 10’000 USDT ist simuliert. Das Lab nutzt öffentliche Marktdaten ohne Börsenschlüssel.
