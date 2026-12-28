# Daytrading-Lab

Das Lab verwendet Freqtrade 2026.10 im gepinnten offiziellen Docker-Image. Installiere Docker Desktop mit Docker Compose v2. Unter Windows kann PowerShell direkt die Docker-Befehle ausführen. Die kürzeren Make-Befehle funktionieren mit GNU Make, zum Beispiel in WSL mit aktivierter Docker-Desktop-Integration.

Wechsle im Repo zuerst in den Ordner `freqtrade/`.

| Aufgabe | Make | Docker Compose |
|---|---|---|
| Historische Kerzen laden | `make download` | `docker compose run --rm lab download` |
| Beispielstrategie testen | `make backtest` | `docker compose run --rm lab backtest` |
| Lookahead-Bias prüfen | `make lookahead` | `docker compose run --rm lab lookahead` |
| Recursive-Analyse (Indikator-Stabilität) | `make recursive` | `docker compose run --rm lab recursive` |
| Parameter optimieren (nur 2020–2022) | `make hyperopt` | `docker compose run --rm lab hyperopt` |
| Offline-Tests des Risiko-Moduls | `make test` | siehe `Makefile` |
| Dry-Run mit FreqUI starten | `make dryrun` | `docker compose run --rm --service-ports lab dryrun` |

Alle Befehle ausser `download` akzeptieren `--strategy NAME`, `--profile vorsichtig|normal|aggressiv` (Standard `normal`) und `--sizing fixed|score` (Standard `fixed`). Beispiel: `make backtest ARGS="--strategy H_032 --profile aggressiv --sizing score --timerange 20230101-20240101"`. `hyperopt` akzeptiert nur Zeiträume bis zum 1. Januar 2023 (exklusiv) und höchstens 300 Epochen (`--epochs`), damit 2023 als unberührtes Testjahr erhalten bleibt. Der Dry-Run speichert je Strategie, Profil und Einsatzmodus eine eigene Datenbank `user_data/lab-<Strategie>-<Profil>-<Modus>.sqlite`.

Der Download verwendet standardmässig BTC/USDT und ETH/USDT auf Binance Spot für die Intervalle 5m, 15m, 1h und 1d. Weitere feste USDT-Paare lassen sich mit `--pairs` angeben. Für eine Erweiterung vorhandener Daten in die Vergangenheit nutze beim Download `--prepend`. Unter Make werden Optionen via `ARGS="..."` weitergegeben. Der Dry-Run bildet seine eigene Liste aus den 40 volumenstärksten USDT-Märkten und filtert Stablecoins, Fiat-Paare, Märkte unter 30 Tagen und Spreads über 0,5 % aus. Ein historischer Test nutzt die explizit gewählten Paare und vermeidet die Auswahl anhand des heutigen Volumens.

Historische Befehle akzeptieren nur abgeschlossene UTC-Zeiträume zwischen dem 1. Januar 2020 und dem 31. Dezember 2023. Das zweite Datum in `--timerange YYYYMMDD-YYYYMMDD` ist exklusiv. Für den ganzen Dezember 2023 gilt somit `--timerange 20231201-20240101`. Die Lab-Kommandos lehnen spätere Daten und offene Zeiträume ab. Kerzen und rohe Backtest-Ausgaben bleiben unter `freqtrade/user_data/` und werden ignoriert. Die Beispielstrategie dient dem Rauchtest. Der historische Test simuliert 0,1 % Gebühr je Seite.

Für FreqUI kopiere `.env.example` nach `.env` und trage dort ein eigenes lokales Passwort bei `LAB_UI_PASSWORD` ein. In PowerShell geht das Kopieren mit `Copy-Item .env.example .env`. Nach dem Start ist FreqUI unter `http://127.0.0.1:8080` mit dem Benutzernamen `lab` erreichbar. Mit Strg+C beendest du den Prozess. Die Datenbank bleibt für den nächsten Lauf erhalten.

**Dry-Run only, keine Gewinnprognose.** Das Startguthaben von 10’000 USDT ist simuliert. Das Lab nutzt öffentliche Marktdaten ohne Börsenschlüssel.

## Risiko

Hypothesen verwenden `LabStrategy` aus `lab_common.py`. Die Profil-Configs werden nach der Basis-Config geladen, beispielsweise mit `--config user_data/config.profile-normal.json`. Ohne Profil-Overlay verwendet das Modul «normal» und den fixen Einsatzmodus.

| Regel | Vorsichtig | Normal | Aggressiv |
|---|---:|---:|---:|
| Basisrisiko bis zum Stop | 0,25 % | 0,5 % | 1,0 % |
| Risikolimit je Trade | 0,5 % | 1,5 % | 3,0 % |
| Offene oder reservierte Positionen | 2 | 3 | 4 |
| Tagesverlust-Stopp | −1 % | −2 % | −4 % |
| Maximal investiert | 50 % | 80 % | 100 % |

Die Einsatzberechnung teilt den Risikobetrag durch den Stop-Abstand. Den geplanten Stop-Abstand liefert die Hypothese pro Einstiegskerze in der Spalte `lab_stop_pct` (Anteil des Einstiegspreises, z. B. `0.03` für 3 %, etwa aus einem ATR-Stop). Derselbe Wert wird über `custom_stoploss` zum tatsächlichen Stop des Trades. Er darf nicht weiter sein als der harte `stoploss` der Strategie; ungültige Werte (leer, ≤ 0 oder zu weit) blockieren den Einstieg. Fehlt die Spalte, gilt der harte `stoploss`. Wer `custom_stoploss` selbst überschreibt (z. B. für einen Trailing-Stop), ruft als Rückfallwert `super().custom_stoploss(...)` auf. Sie berücksichtigt den freien Einsatzrahmen, das Gesamtlimit offener Positionen und die Mindestorder. Ein Einsatz unter der Mindestorder wird übersprungen. Das Risikobudget bis zum Stop berücksichtigt keine Ausführungslücke oder zusätzlichen Gebühren.

Mit `lab_sizing: "score"` zählen die Punkte der letzten geschlossenen Einstiegskerze. Die Stufen 0 bis 3 multiplizieren das Basisrisiko mit 1, 1,5, 2 und 3. Das Risikolimit bleibt verbindlich. `lab_sizing: "fixed"` verwendet stets das Basisrisiko. Jede Hypothese berichtet 2023 beide Varianten. Der Score-Modus ist nur besser, wenn sein Profit-Faktor höher und sein Drawdown höchstens 1,5-mal so hoch wie im fixen Modus ist.

Der Tagesverlust-Stopp vergleicht die realisierte und offene Wertänderung seit 00:00 UTC mit dem Startwert des Tages. Offene Positionen werden anhand der letzten abgeschlossenen Kerze bewertet. Eine fehlende Bewertung sperrt neue Einstiege. Sobald das Tageslimit festgestellt wurde, bleiben Einstiege bis zum nächsten UTC-Tag gesperrt. Offene Exits bleiben möglich. Mit `lab_max_hold_minutes` lässt sich eine maximale Haltedauer setzen. `lab_flat_daily: true` schliesst ab 23:45 UTC auf 5m und 15m und sperrt weitere Einstiege bis Mitternacht.


## Forschung: Hypothesen H-032 bis H-035

Die vier Strategien liegen in `user_data/strategies/H_032.py` bis `H_035.py` und nutzen `lab_common.py` (Risiko) und `lab_research.py` (Universum, Indikatoren). Vorregistrierung und Ergebnis stehen in `docs/research/hypotheses.json`, die Zahlen in `freqtrade/results/<H-ID>/`.

- **Daten:** `research/fetch_data.py` lädt 2020–2023 kostenlos von data.binance.vision, auch für später delistete Coins. Das Universum (`universe_daily.feather`) rankt jeden Tag nach dem Quote-Volumen der **Vortage**. Freqtrade kann aber nur Paare backtesten, die Binance heute noch listet (Survivorship-Lücke).
- **Ablauf:** `research/run.py <H-ID> dev` testet beide Varianten auf 2020–2022 und wählt die beste. `research/run.py <H-ID> test` schaut einmalig auf 2023, rechnet 2020–2023 komplett, den Stresslauf mit 0,2 % Gebühr und die Lookahead-/Recursive-Analyse. Ein zweiter Test-Lauf wird verweigert.
- **Auf GitHub:** Auf einem `daytrading/*`-Branch `research/request.json` ändern und pushen. Der Workflow `freqtrade-research` lädt die Daten (im Cache), rechnet und committet die Ergebnisse zurück auf den Branch.

## H-036 Trend-Rücksetzer und Profil «fix2»

Eigene Strategie nach den Vorgaben des Repo-Besitzers (Minuten bis Stunden halten, 2 % Risiko pro Trade): Kauf von kurzen Rücksetzern liquider Top-20-Coins im 1h-Aufwärtstrend, nur wenn BTC auf 4h über seiner EMA 50 liegt. Das Profil `fix2` (`config.profile-fix2.json`) riskiert fix 2 % pro Trade, höchstens 3 Positionen, Tagesstopp −4 %.

## H-037 Swing-Ausbruch

Mehrtägiger Ausbruch auf 4h-Kerzen (aus 1h-Daten) für die Top-20-Coins, nur wenn BTC und der Coin über ihrer 4h-EMA 200 liegen. Ausstieg über nachziehenden Stop (3 × ATR), Kanal-Tief oder nach 14 Tagen. Wenige, grössere Trades statt vieler kleiner.

## H-038 Kurzfrist-Trend

1h-Ausbruch über das Hoch der letzten 24 bzw. 48 Stunden mit erhöhtem Volumen, nur wenn der Coin über seiner 1h-EMA 200 (~8 Tage) liegt. Kein langfristiger BTC-Filter: kann auch Erholungen in einem fallenden Markt traden. Nachziehender Stop 2,5 × ATR, Zeit-Stop 3 Tage.

## H-039 Retest

Verbesserter Nachfolger von H-038: Der 1h-Ausbruch über das 24h-Hoch ist nur das Setup, gekauft wird erst beim ersten Retest des alten Hochs, wenn es hält. Stop und nachziehender Stop 3 × ATR, Zeit-Stop 5 Tage. Ersetzt H-038 bei den Daytrading-Bots.

## H-040 US-Session-Momentum

H-040 ersetzt H-039 im Paper-Lauf und startet in den Profilen vorsichtig, normal und aggressiv. Die Auswahl verwendet die zehn volumenstärksten USDT-Spot-Paare nach 24-Stunden-Handelsvolumen. Stablecoins, Fiat-Paare und die bisherigen Wrapped- und Gold-Tokens sind ausgeschlossen. Die bisherigen Filter für Listingalter (mindestens 30 Tage) und Geld-Brief-Spanne (höchstens 0,5 %) können die Auswahl weiter verkleinern.

- **Kauf (v1)** nach Schluss der Stunde 13–14 Uhr UTC. Der Coin muss über 24 Stunden und in dieser Stunde gestiegen sein. Das Stundenvolumen muss über dem Median derselben Stunde der vergangenen 20 Tage liegen. Bitcoin darf in 24 Stunden weniger als 3 % gefallen sein. Pro Coin und UTC-Tag ist höchstens ein Kauf möglich.
- **Einsatz und Stop** richten sich nach der Kursschwankung (ATR über 14 Stunden). Der Stop liegt zwei ATR-Abstände unter dem Kaufkurs. Ein Kursanstieg von mindestens einem, zwei oder drei ATR-Abständen in der Signalstunde ergibt einen, zwei oder drei Bonuspunkte. Die Grenzen des jeweiligen Risikoprofils gelten weiterhin.
- **Verkauf** beim Stop oder ab 20 Uhr UTC. Wenn der Bot zum Stichtag offline ist, versucht er den Ausstieg unmittelbar nach dem Neustart. Die optionale Variante v2 verschiebt Kauf und Verkauf um je eine Stunde. Die Zeiten bleiben das ganze Jahr in UTC fest.

Der [Plausibilitätstest](../freqtrade/results/H-040/summary.md) verwendet ein Entwicklungsjahr und eine feste Stichprobe. Er prüft die Umsetzung. Die Bewertung der Hypothese bleibt offen.

## H-041 KI-Bot (FreqAI)

Issue #86. Ein lokales Machine-Learning-Modell (LightGBM über FreqAI, in Freqtrade eingebaut) sagt für 20 liquide Coins die Rendite der nächsten 6 Stunden voraus. Merkmale: Renditen, RSI, ATR, Volumen, EMA-Abstände, Donchian-Position, Uhrzeit, Wochentag sowie BTC und ETH, jeweils auf 1h und 4h. Das Modell trainiert auf den letzten 60 Tagen und lernt alle 6 Stunden neu.

- **Kauf:** Vorhersage über 0,5 % (2 × Gebühren und Spread) und FreqAI hält den Markt für bekannt (`do_predict = 1`).
- **Verkauf:** Vorhersage negativ, Stop 2,5 × ATR (1,5–12 %) oder nach 12 Stunden.
- **Grösse:** Profile vorsichtig, normal und aggressiv wie bei den anderen Bots.
- **Gratis:** Läuft im Image `freqtradeorg/freqtrade:2026.10_freqai` (Dienst `lab-ai`), Training im Container auf dem GitHub-Runner, keine Cloud-KI, keine Keys, nur Paper.
- **Prüfung:** Kein Backtest-Marathon. Der Workflow `freqtrade-ai-check.yml` macht einen kurzen FreqAI-Backtest (Okt.–Nov. 2025) und 15 Minuten Live-Dry-Run als Plausibilitätstest; bewertet wird im Live-Paper-Betrieb.

## Bot-Turnier (Issue #60)

**Seit 28.12.2026 läuft kein Bot mehr.** Der KI-Bot (H-041) wurde nach 27 bis 33 Trades bei −2,0 % (vorsichtig), −4,5 % (normal) und −6,2 % (aggressiv) abgeschaltet, dazu Zeitplan und Anschlusslauf von `freqtrade-tournament` und `freqtrade-report`. Die Angaben zum Betrieb unten gelten nur nach dem Wiedereinschalten.

**Vom 22. bis 28.12.2026 lief nur der KI-Bot (H-041).** H-032, H-033, H-036, H-037 und H-040 sind abgeschaltet, weil ihre Backtests durchfielen; Gründe und Wiedereinschalten: `DISABLED` in `tournament/bots.py`. Ihre Ergebnisse bleiben gespeichert. Früherer Stand: H-032, H-033, H-035 und H-040 laufen in drei Profilen, H-036 und H-037 in den Profilen normal, aggressiv und fix2. H-034 ist seit dem 05.12.2026 abgeschaltet. Alle laufen im Freqtrade-Dry-Run, auch nicht bestandene als markierte **Schattenbots**. Variante und Einsatzmodus kommen aus `results/<H-ID>/test.json`.

- **GitHub Actions:** Workflow `freqtrade-tournament` startet alle 6 Stunden (und manuell über «Run workflow»), je ein Job pro Strategie auf `ubuntu-latest` (gratis in öffentlichen Repos, keine Larger Runner). Jeder Job läuft rund 5 h 35 min, danach schreibt ein Bericht-Job `README.md` und `days/JJJJ-MM-TT.md` auf den Branch `daytrading-forward`.
- **Lokal:** `make tournament` (Laufzeit mit `SECONDS_RUN=...`), danach `make report`.
- **Live-Bericht:** Die Bots prüfen je nach Strategie alle 5 Minuten bis 1 Stunde, ob sie kaufen oder verkaufen. Ein Lauf dauert nur deshalb rund 5½ Stunden, weil GitHub einen Job nach 6 Stunden beendet. Während des Laufs pushen die Bots alle 5 Minuten ihren Stand auf `daytrading-forward`, aber nur wenn sich Trades geändert haben. Der Workflow `freqtrade-report` schreibt den Bericht alle 10 Minuten neu (GitHub startet geplante Läufe oft etwas verspätet).
- **Trade-Journal:** Beim Kauf speichert jeder Bot in seiner Datenbank, welche Regeln mit welchen gemessenen Werten erfüllt waren (Pflichtregeln, Bonuspunkte, Einsatz, Risiko, Stop, Ausstiegsplan). Der Bericht zeigt die neuesten 15 Trades mit Begründung und Verkaufsgrund, `journal.md` auf `daytrading-forward` alle Trades.
- **Regeln:** Bewertung frühestens nach 60 Tagen oder 100 Trades. Ausscheiden bei −15 % Drawdown im Profil normal oder Profit-Faktor < 1,0 nach Mindestdauer. Ein Schattenbot wird nie «freigegeben».
- **H-035 ist seit dem 21.12.2026 abgeschaltet:** Binance-Funding-Daten sind von GitHub-Runnern (USA) nicht kostenlos live abrufbar, der Bot konnte deshalb nie einsteigen.
- **Datenverlust bis 21.12.2026:** Freqtrade schreibt seine Datenbank im SQLite-WAL-Modus. Neue Trades lagen deshalb in der Nebendatei `*.sqlite-wal`, gesichert wurde aber nur `*.sqlite`. Jeder Lauf startete mit leerer Datenbank, offene Trades verschwanden nach 5½ Stunden, und der Bericht zeigte für H-032 bis H-041 immer 0 Trades (der KI-Bot H-041 hatte nachweislich offene Trades). Auch die Live-Snapshots kopierten die Datenbank, bevor die WAL-Daten darin waren. Seit dem Fix führt `consolidate()` in `tournament/snapshot.py` die WAL-Datei am Laufende in die Datenbank zurück, und die Snapshots kopieren vollständig. Die verlorenen Trades lassen sich nicht wiederherstellen; die Auswertung zählt ab dem 21.12.2026.
- **Zeitplan-Pause:** GitHub schaltet geplante Workflows in öffentlichen Repos nach 60 Tagen ohne Aktivität ab. Wieder einschalten: Tab «Actions» → `freqtrade-tournament` → «Enable workflow».
