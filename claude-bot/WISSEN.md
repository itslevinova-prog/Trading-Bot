# Wissen für den täglichen Entscheid

Zusammengefasst aus der Strategie-Vorlage zu H-044 (20 Abschnitte), den Antworten des Traders auf Rückfragen und den eigenen Tests in diesem Repo.

## Was der Trader macht

1. **Markt:** Nasdaq-Futures, dazu immer der Blick auf den S&P 500. Vorlage für die London-Session, später empfahl er die US-Session und weniger strenge Filter.
2. **Liquidity Sweep:** Der Kurs sticht kurz über ein wichtiges Hoch oder unter ein wichtiges Tief und kommt gleich zurück. Dort liegen viele Stopps. Schliesst der Kurs mehrmals dahinter, ist es ein Ausbruch und kein Sweep.
3. **Wichtige Levels:** Hochs und Tiefs, die klar herausstechen und mit Volumen entstanden sind. Asia-Hoch und Asia-Tief sind ihm egal. Ein Swing braucht 2 Kerzen auf jeder Seite.
4. **SMT-Divergenz:** Der Nasdaq nimmt das Level, der S&P 500 nicht. Das spricht für eine Umkehr. Machen beide dasselbe, ist es keine Bestätigung.
5. **BOS (Strukturbruch):** Erst wenn danach eine Kerze hinter dem letzten Gegen-Swing schliesst, wird gehandelt, dann sofort und ohne auf einen Rücksetzer zu warten.
6. **Stop und Ziel:** Stop hinter dem Sweep, nie weiter weg schieben. Ziel 1:1. Nach mehr als der Hälfte des Wegs Stop knapp ins Plus (5 % des Stop-Abstands).
7. **Disziplin:** Kein Trade ist ein gültiger Entscheid, nichts erzwingen. Jede Entscheidung begründen. Keine Daten aus der Zukunft. Muster nur nutzen, wenn sie zuletzt oft genug funktioniert haben, und nicht überanpassen.

## Was die Tests hier gezeigt haben

- Als starre Regel verlor die Strategie 2021 bis 2026: London −36 %, US-Session −18 %. Rund zwei von drei Sweeps liefen einfach weiter. Ein Sweep allein ist darum kein Grund für einen Trade, nur ein Hinweis.
- Trends über 10 bis 200 Tage trugen bei Bitcoin und Nasdaq am besten (H-052). Gegen einen klaren Trend zu setzen braucht einen starken Grund.
- Viel handeln kostet: Die aktivsten Bots verloren am meisten. Enge Stopps und frühe Gewinnmitnahme halfen selten.
- «Zu weit gelaufen, muss drehen» war der schlechteste Filter.

## So wird es im Tagesentscheid genutzt

Die Vorlage arbeitet mit 1-Minuten-Kerzen, der Tages-Bot entscheidet einmal am Tag. Sweep, SMT und BOS werden deshalb auf den Stundenkerzen gesucht (QQQ gegen SPY, sinngemäss BTC gegen ETH) und nur als ein Argument neben Trend und Nachrichtenlage gewertet.
