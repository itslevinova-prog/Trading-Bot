# London-Session NQ (H-044)

Paper-Bot für Nasdaq-Futures (NQ/MNQ) in der London-Session. Nur Simulation: gratis 1-Minuten-Kurse von Yahoo Finance (`NQ=F`, `ES=F`, ohne Key), keine Orders, kein Echtgeld. Positionen werden in MNQ gerechnet (2 USD pro Punkt).

Grundlage ist eine Strategie-Vorlage, die der Repo-Besitzer erhalten hat, plus die Antworten des Traders auf Rückfragen. Was die Vorlage offen lässt, ist unten als **Annahme** markiert und in `engine.py` (`CONFIG`) einstellbar.

## Ablauf

1. **Session:** 08:00–12:00 Uhr Londoner Zeit (09:00–13:00 Uhr Schweizer Zeit), Sommer- und Winterzeit automatisch. Nur 1-Minuten-Kerzen.
2. **Swing:** Ein Hoch/Tief mit 2 Kerzen links und rechts (Trader). Bestätigt erst 2 Minuten später, also ohne Blick in die Zukunft.
3. **Wichtiges Level (Annahme):** Der Swing ist zugleich das Extrem der letzten 20 Kerzen und das Volumen rund um den Swing ist mindestens durchschnittlich. Der Trader achtet auf «wichtige» Hochs/Tiefs nach Volumen und nach Ausprägung, nicht auf Asia-Hoch/-Tief. Swings ab 1 Stunde vor der Session zählen mit.
4. **Liquidity Sweep (Annahme):** Docht mindestens 1 Tick hinter das Level, Schlusskurs innerhalb von 3 Kerzen wieder davor. 2 Schlusskurse dahinter gelten als Ausbruch, nicht als Sweep.
5. **SMT (Trader):** Nur wenn ES im gleichen Moment sein entsprechendes Hoch/Tief **nicht** nimmt (Divergenz). Ohne ES-Daten kein Trade.
6. **BOS (Trader):** Eine 1-Minuten-Kerze schliesst hinter dem letzten bestätigten Swing (innerhalb von 15 Kerzen, Annahme). Einstieg sofort mit der nächsten Kerze, kein Pullback.
7. **Stop/Ziel (Vorlage):** Stop hinter dem Sweep-Extrem plus 2 Ticks (Annahme), Ziel genau 1:1. Stop-Abstand 5–100 Punkte (Annahme), sonst kein Trade.
8. **Break-Even (Vorlage + Trader):** Läuft der Kurs mehr als 50 % Richtung Ziel, wandert der Stop auf Einstieg + 5 % des Stop-Abstands. Innerhalb einer Kerze rechnet der Bot vorsichtig: Stop vor Ziel, neuer Stop erst ab der nächsten Kerze.
9. **Muster aus der Vergangenheit (Vorlage):** Jedes Setup wird eingeordnet nach Richtung, Anzahl Kerzen zwischen Sweep und BOS (0–2 / 3–5 / 6+) und ob 3 oder mehr Kerzen in das Level gelaufen sind. Gehandelt wird ein Muster nur, wenn es in den Vergleichs-Sessions mindestens 5× vorkam und in mindestens 55 % der Fälle das Ziel erreichte (Annahme).
10. **Risiko:** 1 % des Kontos pro Trade, höchstens 3 Trades pro Session, 1 Position gleichzeitig, Tagesverlust höchstens 2 %. Positionen werden spätestens um 12:00 Uhr Londoner Zeit geschlossen.
11. **Kosten (Annahme):** 1 Tick Slippage je Markt-Ausführung (Einstieg, Stop, Sessionende), 0,75 USD Kommission je Kontrakt und Ausführung. Das Ziel wird als Limit ohne Slippage gefüllt.

12. **Speichern:** Der Bot rechnet alle 5 Minuten neu, aber gemachte Trades bleiben stehen. Fehlen nach Sessionende ES-Kurse, wird der Tag noch nicht abgeschlossen und später nochmals versucht, spätestens am nächsten Tag. Eine Datei `corrections.json` kann Trades nachtragen, die ein früherer Fehler gelöscht hat, jeden genau einmal. Zustand und Bericht liegen in einem privaten Repository des Repo-Besitzers.

## Varianten (je 25’000 USD Startkapital)

| Variante | Vergleichs-Sessions |
| --- | --- |
| `vorwoche` | Di–Fr der Vorwoche, genau wie in der Vorlage |
| `3wochen` | Di–Fr der letzten 3 Wochen (grössere Stichprobe) |
| `ohne-filter` | jedes Setup wird gehandelt (zeigt, ob der Musterfilter etwas bringt) |
| `strenger` | wie `ohne-filter`, aber kein Einstieg von 09 bis 10 Uhr (Schweizer Zeit), keiner am Freitag, Stop-Abstand mindestens 20 Punkte. Eigenes Konto, nur als Vergleich: auf den unberührten Jahren 2015–2020 kein Vorteil (H-056) |

## Claude Regel Bot (Variante `claude`, H-047)

**Stillgelegt seit 22.12.2026** (keine neuen Trades, Verlauf bleibt): `vorwoche`, `3wochen`, `claude-trend`, `claude-nacht`. Aktiv sind `ohne-filter` und `claude`.

Im Bericht heissen die Varianten «Claude Regel Bot» (`claude`), «Claude Regel Bot Trend» (`claude-trend`) und «Claude Regel Bot Nacht» (`claude-nacht`).

Auf Wunsch des Repo-Besitzers: eigene Variante, die profitabel sein soll. Die Varianten des Traders bleiben unverändert.

**Warum ein anderer Einstieg:** `lab.py` hat auf 6 Jahren Dukascopy-Daten 180 Kombinationen des Trader-Einstiegs geprüft (Ziel 1–3 R oder Sessionende, Break-Even keiner/50 %/80 %, mit/ohne SMT, mit/gegen Trend, London/US). Keine hatte in der Auswahlphase 2021–2023 einen belastbaren Vorteil (höchster t-Wert 0,6). Der Einstieg selbst bringt keinen Vorteil, das Management kann ihn nicht retten.

**Regeln** (Idee: Zarattini, Aziz, Barbon, «Beat the Market», SFI Research Paper 24-97; hier auf NQ, nicht SPY):

1. US-Session 09:30–16:00 Uhr New York (15:30–22:00 Uhr Schweizer Zeit), nur jede halbe Stunde eine Entscheidung.
2. Normale Schwankung = durchschnittliche Bewegung seit Eröffnung bis zu dieser Uhrzeit über die letzten 14 Sessions, gerechnet ab Eröffnung bzw. Vortagesschluss.
3. Kurs darüber: Long. Kurs darunter: Short. Dazwischen: nichts. Letzter Einstieg 15:30 Uhr New York.
4. Ausstieg, wenn der Kurs zur halben Stunde wieder in der normalen Schwankung oder hinter dem VWAP liegt, spätestens zum Börsenschluss.
5. Not-Stop (eigene Ergänzung): eine halbe durchschnittliche Tagesbewegung vom Einstieg entfernt (bis 21.12.2026 eine ganze).
6. Grösse: eine ganze durchschnittliche Tagesbewegung entspricht 1 % des Kontos, der Not-Stop also etwa 0,5 %; mindestens 1 MNQ, solange dieser höchstens 3 % des Kontos riskiert. Kosten wie oben.

**Nachrechnung** (`claude_check.py`, derselbe Code wie live, 25’000 USD, 04.01.2021–18.12.2026, nach Kosten):

| Version | Trades | Rendite | Profit-Faktor | Max-Drawdown | 2021–2023 | 2024–2026 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| erste Fassung (ganzer Not-Stop) | 1448 | +90,7 % | 1,24 | 15,5 % | +46,4 % | +44,0 % |
| `claude` (halber Not-Stop) | 1505 | +98,4 % | 1,27 | 12,6 % | +52,0 % | +48,0 % |
| `claude-trend` | 720 | +63,8 % | 1,42 | 6,4 % | +23,9 % | +36,1 % |

**Auswertung der Verlusttrades** (`claude_lab.py`): Trades, die nach höchstens 30 Minuten enden, kosten in beiden Zeiträumen am meisten; die Gewinne stammen aus Trades bis Börsenschluss. 23 vorher festgelegte Änderungen wurden geprüft, die Auswahl erfolgte automatisch nur mit 2021–2023. Übernommen: halber Not-Stop. Sein Zusatznutzen 2024–2026 ist klein (+0,5 R, statistisch nicht gesichert), der Rückgang wird aber kleiner. Verworfen u. a.: weniger Trades pro Tag, kein Trade nach Verlust, späterer Einstieg, Break-Even, S&P-500-Bestätigung.

**`claude-trend`** handelt nur in Richtung des 50-Tage-Durchschnitts. Der Filter fiel bei der automatischen Auswahl durch (weniger Gesamtgewinn 2021–2023) und wurde erst nach Blick auf 2024–2026 dazugenommen. Er läuft deshalb nur als Vergleich, seine Rückblick-Zahlen sind geschönt.

### Grosse Suche (22.12.2026, `deep*.py`, Workflow `ldn-nq-deep`)

Gratis-Minutendaten von Dukascopy 2012–2026: Nasdaq, S&P 500, Dow, DAX, Gold, Öl, EURUSD, GBPUSD. 1 R = eine durchschnittliche Tagesbewegung der letzten 14 Sessions. Kosten 0,5 Basispunkte je Seite beim Nasdaq, mehr bei den anderen.

- **Unberührte Jahre:** `claude` mit unveränderten Regeln auf Nasdaq 2012–2020, die vorher nie angeschaut wurden: 2220 Trades, +86 R, t = 2,3, 7 von 9 Jahren positiv. 2021–2026: +76 R. S&P 500 schwächer positiv, Dow, DAX und Gold ohne Vorteil, Öl und Währungen negativ.
- **Breite Suche:** 57’765 Strategien aus 9 Familien auf Nasdaq. Nur Momentum übersteht den Zufallstest (Block-Bootstrap über alle Strategien, p ≤ 1 % für die besten Momentum-Regeln). Rückkehr zum Mittelwert, Range-Ausbruch, Gap, Uhrzeit, Vortageslevel und VWAP-Trend fallen durch.
- **Andere Märkte und Sessions:** nochmals 10 × rund 57’000 Strategien, darunter der Nasdaq am London-Vormittag. Keine übersteht den Zufallstest (bester Fall p = 12 %). Am London-Vormittag sind nur 2 % aller Strategien nach Kosten im Plus.
- **Einstellungen:** 1260 Kombinationen rund um `claude` (Rückblick, Schwelle, Takt, Ausstieg, Stop) sind in allen drei Zeiträumen im Plus. Jährliches Neu-Optimieren bringt nichts (Sharpe 1,03–1,09 gegen 1,08 unverändert). Die Regeln bleiben deshalb.
- **`claude-trend`:** 2012–2020 kein klarer Vorteil gegenüber `claude` (Tages-Profit-Faktor 1,24 gegen 1,22, weniger Gewinn). Bleibt nur als Vergleich.
- **KI-Filter:** Random Forest wählt 70 % der Tage aus: etwa gleicher Gewinn, etwas ruhiger (Sharpe 1,05–1,30 gegen 1,06), kleiner und nicht ganz stabiler Nutzen. Nicht eingebaut.
- **Empfindlich:** Mit 1 Basispunkt Kosten je Seite und 1 Minute Verspätung bleibt 2012–2018 nichts übrig, später etwa die Hälfte. Echtes Handeln bräuchte schnelle Ausführung und tiefe Gebühren.

**`claude-nacht`** = `claude` am Tag plus NQ Long von 16:00 bis 09:30 Uhr New York, solange der letzte Schluss über dem 200-Tage-Durchschnitt liegt. Keine Nacht-Position rund um den Kontraktwechsel (Montag vor bis Dienstag nach dem Quartalsverfall), weil die Gratis-Kurse dort um rund 1 % springen. Tag und Nacht laufen unabhängig (Korrelation 0,00).

Live-Code, 25’000 USD, nach Kosten, bis 18.12.2026:

| Variante | ab 2015 | Max-Drawdown | ab 2021 | Max-Drawdown |
| --- | ---: | ---: | ---: | ---: |
| `claude` | +160 % | 23,0 % | +98 % | 12,6 % |
| `claude-trend` | +108 % | 13,8 % | +66 % | 6,3 % |
| `claude-nacht` | +459 % | 31,4 % | +228 % | 10,1 % |

Nasdaq halten zum Vergleich: +558 % ab 2015, +119 % ab 2021. Verlustjahre `claude-nacht`: 2016 (−18 %), 2019 (−3 %). In den Zahlen von `claude-nacht` fehlen die Finanzierungskosten, die in Futures-Preisen stecken (2023–2026 rund 3–4 % des Kontraktwerts pro Jahr); live mit Futures-Kursen sind sie automatisch enthalten. **Risiko:** über Nacht gibt es keinen wirksamen Stop. Schlimmste Nacht: 24.06.2016 (Brexit) mit −9,5 R; beim aktuellen Niveau wären das rund 5’600 USD je MNQ. Für echtes Geld ist ein Konto mit 25’000 USD dafür knapp.

**Grenzen:** aus 209 Kandidaten ausgewählt, danach 23 Änderungen und über 600’000 weitere Strategien geprüft; die Nacht-Regel stammt aus 87 Tagesregeln; die Studie benutzt teils denselben Zeitraum; Index- statt Futures-Daten; 1 MNQ riskiert beim aktuellen Kursniveau meist mehr als 1 % des Kontos; Futures-Kontraktwechsel (4× pro Jahr) können die Grenze an diesem Tag verschieben. Kein Gewinnversprechen, es zählt der Vorwärtstest ab 22.12.2026.

## Betrieb

- Variante `claude`: zusätzlicher Lauf nach US-Börsenschluss; verpasste Sessions werden beim nächsten Lauf nachgeholt.

- Workflow `.github/workflows/ldn-nq.yml`: Start an Werktagen kurz vor der London-Session, danach **alle 5 Minuten** ein Durchgang. Jeder Durchgang lädt die abgeschlossenen 1-Minuten-Kerzen und spielt die Session Minute für Minute in zeitlicher Reihenfolge nach, als wäre der Bot live dabei. Yahoo liefert Futures-Kurse teils einige Minuten verzögert; die Einstiegspreise bleiben trotzdem die der jeweiligen Kerze.
- 10 Minuten nach Sessionende wird der Tag eingefroren. Zustand und Bericht `REPORT.md` liegen im privaten Ergebnis-Repository.
- **Not-Aus:** Eine Datei `ldn-nq/STOP` auf `main` verhindert neue Einstiege. Offene Positionen laufen nach ihren Regeln weiter.

Lokal: `python ldn-nq/run.py --replay --state-dir /tmp/ldn` spielt die letzte London-Session nach. Tests: `cd ldn-nq && python -m unittest discover -s tests`.

## Backtest (auf Wunsch)

Workflow `ldn-nq-backtest` (Actions → Run workflow) mit derselben Engine, Tag für Tag mit Mustern nur aus den Wochen davor (Walk-forward):

- `yahoo`: die letzten ~29 Tage NQ/ES-Futures.
- `dukascopy`: Jahre zurück mit gratis 1-Minuten-Daten von Dukascopy (Nasdaq 100 und S&P 500 als Index, ohne Key). Download mit `fetch_history.cjs`.

Ergebnis `BACKTEST.md` (Kennzahlen laut Vorlage: Trefferquote, Profit-Faktor, Drawdown, nach Jahr, Wochentag, Uhrzeit, Muster) liegt im Branch `ldn-nq-backtest`. Zusätzlich wird eine Variante `ohne-SMT` gerechnet, die zeigt, was die SMT-Bedingung bringt.

## KI-Filter-Test (auf Wunsch)

Workflow `ldn-nq-ml`: Jedes Setup (London und US, mit und ohne SMT) bekommt Merkmale, die nur bis zum Einstieg bekannt sind (`features.py`): Sweep-Tiefe, Stop-Abstand und Volumen im Verhältnis zur Schwankung, Uhrzeit, Bewegung seit Sessionbeginn, SMT-Abstand und mehr. `ml.py` (scikit-learn, gratis) trainiert pro Testjahr nur auf früheren Jahren und handelt die besten 30 % bzw. 15 %. Jede Auswahl wird mit 1000 Zufallsauswahlen gleicher Grösse verglichen. Ergebnis `ldn-nq/ki/KI.md` im Branch `ldn-nq-backtest`.

## Bekannte Grenzen

- Gratis-Daten haben keine Bid/Ask-Kurse; Spread und Slippage sind geschätzt.
- Mit 4 Vergleichs-Sessions sind Muster selten oft genug da, um den Filter zu bestehen. Die Variante `vorwoche` handelt deshalb selten. Das ist so gewollt («kein Trade ist eine gültige Entscheidung»).
- Bei 1:1 ohne Kosten braucht es über 50 % Treffer, mit Kosten je nach Stop-Abstand grob 52–55 %.
