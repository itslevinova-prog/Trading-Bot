# Wecker

GitHub startet geplante Läufe (`schedule`) in diesem Repo oft 2 bis 7 Stunden zu spät oder gar nicht. Am 22.12.2026 fiel dadurch die Abend-Auswertung des Mix-Bots um 21:37 UTC aus.

Der Wecker läuft als eigener Workflow durch und prüft jede Minute:

- **Geplante Bots** (`mix-bot`, `trend-bot`, `claude-bot`, `tiktok-strategy`, `ldn-nq`): Ist die letzte geplante Zeit vorbei und es gab seither keinen erfolgreichen Lauf, startet er den Bot. Schlägt ein Lauf fehl, versucht er es höchstens dreimal.
- **Dauerläufer** (`stock-bot`, `copy-bot`): Sie starten ihren nächsten Lauf selbst. Reisst die Kette, startet er sie nach 10 Minuten neu.

Von Hand abgebrochene Dauerläufer lässt er in Ruhe. `paper-v4` fasst er nicht an. Die bisherigen Zeitpläne der Bots bleiben als Reserve; doppelte Läufe ändern nichts, weil jeder Bot nur neue Kurse auswertet.

**Stoppen:** Workflow `wecker` in GitHub deaktivieren und den laufenden Lauf abbrechen.

Kostenlos: Standard-Runner im öffentlichen Repo, keine Schlüssel, nur Paper-Trading.
