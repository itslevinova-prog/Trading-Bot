# TikTok Strategy: 20 Schritte vor jedem Trade

Der Agent geht vor jedem Plan alle 20 Schritte durch und schreibt zu jedem kurz auf, was er gesehen hat. Fehlt ein Schritt, handelt der Code nicht. Markt: Nasdaq-Future (NQ, gerechnet in MNQ), Vergleich: S&P-500-Future (ES). Geplant wird vor der Session: welches Level angestochen werden muss und was danach passieren muss.

1. **Ziel:** Wiederkehrendes Verhalten der London-Session erkennen, keine Indikatoren. Unklares als Annahme benennen.
2. **Rahmen:** Nur 1-Minuten-Kerzen, nur London 08:00–12:00 Ortszeit. Vergleich mit Dienstag bis Freitag der Vorwoche. New York verhält sich anders.
3. **Daten:** Sind die Kerzen von NQ und ES vollständig und aktuell? Nur Daten nutzen, die es jetzt schon gibt.
4. **Muster der Vorwoche:** Was geschah nach Sweeps? Zum Beispiel: Bewegung erst zwei Kerzen nach dem Sweep, oder Umkehr nach drei Kerzen in eine Richtung. Steigend und fallend getrennt, ein einzelner Fall ist kein Muster.
5. **Liquidity Sweep:** Wurde ein wichtiges Hoch oder Tief kurz durchstochen und kam der Kurs zurück? Wichtig heisst: sticht heraus, mit Volumen. Swing mit 2 Kerzen auf jeder Seite. Asia-Hoch und -Tief zählen nicht. Schliesst der Kurs weiter dahinter, ist es ein Ausbruch.
6. **BOS:** Eine fertige 1-Minuten-Kerze schliesst hinter dem letzten bestätigten Gegen-Swing. Fair Value Gaps sind keine Pflicht.
7. **Einstieg:** Sweep, Muster und BOS passen zusammen. Dann sofort rein, kein Warten auf einen Rücksetzer. Nie nur wegen einer Kerzenzahl.
8. **Stop:** Hinter dem Sweep-Extrem mit etwas Abstand. Danach nie weiter weg.
9. **Ziel:** Genau 1:1, Kosten mitdenken.
10. **Break-Even:** Nach mehr als 50 % des Wegs Stop auf Einstieg plus 5 % des Stop-Abstands. Das Ziel bleibt.
11. **Marktzustand:** Klare Bewegung, Seitwärts oder wildes Hin und Her? Ohne erkennbares Setup bleibt der Agent draussen. Kein Trade ist ein gültiger Entscheid.
12. **Ausführung:** Auslöser, Stop und Richtung eindeutig, keine doppelten Aufträge.
13. **Risiko:** 1 % pro Trade, eine Position gleichzeitig, höchstens 3 Trades, Schluss bei 2 % Tagesverlust. Nie grösser werden, um Verluste aufzuholen.
14. **Prüfung:** Wie oft hat dieses Muster zuletzt wirklich funktioniert? Nicht an die letzte Woche überanpassen.
15. **Begründung:** Level, Sweep, BOS, Muster und Fallzahl notieren.
16. **SMT und Sonderfälle:** Nimmt NQ das Level und ES nicht (Divergenz), stützt das die Umkehr. Laufen beide mit, eher kein Trade. Widersprüchliche Signale, Datenlücken oder Kurssprünge: kein Trade.
17. **Aufbau:** Der Agent liefert nur den Plan. Auslösen, Stop, Ziel und Break-Even rechnet der Code.
18. **Reihenfolge:** Daten, Vorwoche, Sweep, BOS, Muster, Einstieg, Stop, Ziel. Keinen Punkt vorziehen.
19. **Grundsätze:** Nicht jeder Sweep dreht. Nichts erzwingen, nichts erfinden, Verlässlichkeit vor Anzahl.
20. **Endkontrolle:** Ist der Plan auswählend, begründet und regelkonform? Sonst kein Trade.

**Zur Einordnung:** Als starre Regeln verlor die Strategie im Test 2021–2026 rund 36 % (London). Rund zwei von drei Sweeps liefen einfach weiter. Der Agent soll zeigen, ob Auswahl mit Urteil besser ist.
