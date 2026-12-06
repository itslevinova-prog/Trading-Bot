# Python Paper-Bot v4 – separater Dauerlauf

Dieser Ordner ist unabhängig vom Spot Trading Lab und vom Freqtrade-Lab. Der Bot nutzt nur öffentliche Binance-Kurse und virtuelle Orders, ohne Börsenschlüssel. Kein Remote-Modell, kein Telegram, keine bezahlte Infrastruktur. Alle 13 Originalquelldateien einschliesslich Strategie, Konfiguration und Tests wurden importiert und anhand ihrer Git-Blob-Prüfsummen überprüft. Die ursprüngliche Integration wurde nach erfolgreicher CI-Prüfung gemergt.

## Betrieb

Im Repo-Root, auf einem bereits vorhandenen Rechner mit Docker Compose v2:

```sh
docker compose -f paper-bot-v4/compose.yml up -d --build
docker compose -f paper-bot-v4/compose.yml ps
docker compose -f paper-bot-v4/compose.yml logs --tail 100 -f
```

Der Build führt die mitgelieferten Offline-Tests aus. Der Container startet ausschliesslich `bot.py paper` und erhält keine Host-.env. Standard: BTC/USDT, ETH/USDT, SOL/USDT, 1h-Kerzen, 30 Sekunden Polling, 1'000 virtuelle USDT. Unveränderte Strategie, kein Gewinnnachweis.

Der eigene Docker-Volume `paper-v4-state` hält Zustand, Backup, Trades und Logs. Nicht mit mehreren Instanzen gleichzeitig beschreiben und niemals mit `down -v` entfernen. Zum Stoppen `docker compose -f paper-bot-v4/compose.yml stop` verwenden (nicht die STOP-Datei bei automatischem Neustart). Für spätere Fortsetzung `docker compose -f paper-bot-v4/compose.yml up -d` verwenden.

Dauerbetrieb setzt voraus, dass der Docker-Host, Docker und Internet verfügbar bleiben. Schlafmodus, Börsenausfälle und Neustarts können Messlücken verursachen. Alternativ gibt es den unten beschriebenen zeitlich begrenzten GitHub-Actions-Simulationslauf. Keine neue Cloud-Infrastruktur, kein Echtgeldbetrieb. Die Python-Syntaxprüfung war erfolgreich. Die vollständigen Tests und der Docker-Build werden in `paper-v4-ci` geprüft; ein tatsächlicher Dauerlauf auf einem dauerhaft verfügbaren Host ist noch nicht nachgewiesen.

## Geplante GitHub-Paper-Simulation

`paper-v4-forward` verwendet Standard-Runner eines öffentlichen Repos, ohne Börsenschlüssel oder bezahlte Dienste. Beim Einspielen des Workflows und bei manueller Ausführung auf `main` läuft ein dreiminütiger erster Versuch; der Zeitplan startet alle sechs Stunden einen maximal 19'500 Sekunden langen Versuch. Die Runner-Zeit ist begrenzt, es gibt Messlücken zwischen Läufen und bei verzögerten Jobs. Der Workflow prüft Binance direkt. Bei gesperrtem oder fehlendem Datenzugriff meldet er einen Fehler; keine Umgehung und kein Ersatz durch erfundene Kurse.

Der getrennte Branch `paper-v4-forward` enthält unter `paper-v4-results/` die virtuelle Kontodatei, Backup, geschlossene Trades und `latest.json`. Das JSON nennt Laufstatus, letzte erfolgreiche Probe, Anzahl erfolgreicher Polls, Cash, offene Positionen und realisierte Ergebnisse. Eine Gesamtbewertung offener Positionen ist nicht verfügbar; bei offenem Bestand bleibt Equity null. Kein beobachteter Poll bedeutet keine belegte aktuelle Performance. Die lokale Docker-Instanz hat einen separaten Zustand und wird nicht mit dem GitHub-Konto vermischt. Zum Pausieren den Workflow im Actions-Tab deaktivieren. Nach Inaktivität kann GitHub Zeitpläne automatisch deaktivieren.
