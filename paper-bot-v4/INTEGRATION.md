# Python Paper-Bot v4 – separater Dauerlauf

Dieser Ordner ist unabhängig vom Spot Trading Lab und vom Freqtrade-Lab. Der Bot nutzt nur öffentliche Binance-Kurse und virtuelle Orders, ohne Börsenschlüssel. Kein Remote-Modell, kein Telegram, keine bezahlte Infrastruktur. Alle 13 Originalquelldateien einschliesslich Strategie, Konfiguration und Tests wurden importiert und anhand ihrer Git-Blob-Prüfsummen überprüft. Der Draft bleibt offen, bis die Prüfungen bestanden sind.

## Betrieb

Im Repo-Root, auf einem bereits vorhandenen Rechner mit Docker Compose v2:

```sh
docker compose -f paper-bot-v4/compose.yml up -d --build
docker compose -f paper-bot-v4/compose.yml ps
docker compose -f paper-bot-v4/compose.yml logs --tail 100 -f
```

Der Build führt die mitgelieferten Offline-Tests aus. Der Container startet ausschliesslich `bot.py paper` und erhält keine Host-.env. Standard: BTC/USDT, ETH/USDT, SOL/USDT, 1h-Kerzen, 30 Sekunden Polling, 1'000 virtuelle USDT. Unveränderte Strategie, kein Gewinnnachweis.

Der eigene Docker-Volume `paper-v4-state` hält Zustand, Backup, Trades und Logs. Nicht mit mehreren Instanzen gleichzeitig beschreiben und niemals mit `down -v` entfernen. Zum Stoppen `docker compose -f paper-bot-v4/compose.yml stop` verwenden (nicht die STOP-Datei bei automatischem Neustart). Für spätere Fortsetzung `docker compose -f paper-bot-v4/compose.yml up -d` verwenden.

Dauerbetrieb setzt voraus, dass der Docker-Host, Docker und Internet verfügbar bleiben. Schlafmodus, Börsenausfälle und Neustarts können Messlücken verursachen. GitHub Actions wird für diesen Dauerlauf bewusst nicht verwendet: geplante Jobs sind zeitlich begrenzt, und öffentliche Binance-Endpunkte können auf Runnern nicht verfügbar sein. Keine neue Cloud-Infrastruktur, kein Echtgeldbetrieb. Die Python-Syntaxprüfung war erfolgreich. Die vollständigen Tests und der Docker-Build werden in `paper-v4-ci` geprüft; ein tatsächlicher Dauerlauf auf einem dauerhaft verfügbaren Host ist noch nicht nachgewiesen.
