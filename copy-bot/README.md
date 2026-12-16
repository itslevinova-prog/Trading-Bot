# H-042 Copy-Bot

Der Copy-Bot beobachtet öffentliche Hyperliquid-Konten und simuliert eigene Trades auf steigende und fallende Kurse. Alles läuft auf einem Standard-GitHub-Runner mit Python und der Standardbibliothek. Die beiden Marktquellen (Hyperliquid und Binance) sind kostenlos und öffentlich, ohne Konto oder Schlüssel. Die Börsenanfragen lesen Ranglisten, Positionen, Handelsausführungen und Preise.

[Zum laufenden Bericht](https://github.com/itslevinova-prog/Trading-Bot/blob/copy-bot-state/copy-bot/REPORT.md)

## Welche Konten und Signale erfasst werden

- Die Auswahl beginnt täglich nach UTC. Zulässig sind Konten mit mindestens 100’000 USD, positiver Wochen-, Monats- und Gesamtrendite, maximal 200 % Monatsrendite und mindestens 30 verschiedenen ausgeführten Orders innerhalb der letzten 30 Tage. Teilausführungen derselben Order zählen einmal. Hyperliquid liefert bis zu 2’000 jüngste Ausführungen je Konto.
- Der Bot teilt die Monatsrendite durch die Standardabweichung der verfügbaren Tages-, Wochen-, Monats- und Gesamtrendite. Die Untergrenze der Schwankung beträgt 0,01 Prozentpunkte. Die vier Zeiträume überlappen. Diese Kennzahl ist eine Näherung für die Schwankung. Der Bot prüft die Kandidaten in dieser Reihenfolge bis zur Top 10, mit bis zu acht Konten pro Check, damit das öffentliche API-Limit eingehalten wird. Die laufende Auswahl wird gespeichert. Bis zum Abschluss gilt die letzte fertige Liste weiter.
- Jede Variante hat drei eigene Konten mit je 10’000 USDT. Variante a verlangt eine neue Position bei mindestens einem Konto. Variante b (Mehrheit) kauft, sobald mindestens drei ausgewählte Konten gerade denselben Coin in derselben Richtung halten, egal wann sie eingestiegen sind; sie verkauft, sobald eines dieser Konten aussteigt, und wartet danach 24 Stunden, bevor sie dieselbe Position wieder eröffnet. Sind die Konten bei einem Coin uneinig (mindestens drei long und drei short), kauft sie nicht. Beim ersten Check eines Kontos merkt sich der Bot dessen schon offene Positionen als Ausgangslage. Einzelne Eröffnungen und Schliessungen zwischen zwei Checks können unbemerkt bleiben.
- Beobachtet werden alle Märkte auf Hyperliquid: die normalen Krypto-Perps und alle HIP-3-Märkte (z. B. `xyz:TSLA`, `xyz:GOLD`, `xyz:XYZ100`: Aktien, Indizes, Rohstoffe, Devisen). Die Liste der HIP-3-Märkte wird täglich über `perpDexs` geladen; die Positionen jedes Kontos werden pro Markt abgefragt. Fällt eine dieser Abfragen aus, gilt der Stand des Kontos für diesen Check als unbekannt.
- Zum Einstieg beim nächsten Check müssen noch genügend der ursprünglichen Konten in derselben Richtung offen sein. Hat ein Coin ein handelbares Binance-Spotpaar mit USDT, gilt der Binance-Kurs als Ausführungskurs; er und der Hyperliquid-Kurs dürfen höchstens 5 % auseinanderliegen. Alles andere (Krypto nur auf Hyperliquid und alle HIP-3-Märkte) wird zum Hyperliquid-Mittelkurs simuliert, als würde dort gehandelt (Abrechnung in USDC, hier 1:1 als USDT gezählt). Bei Datenlücken kann ein Signal verfallen.
- Beim ersten Check mit allen Märkten gelten die dort schon offenen Positionen als Ausgangslage, nicht als neue Einstiege.
- HIP-3-Aktien laufen rund um die Uhr. Ausserhalb der Börsenzeiten hängt ihr Kurs nur an Oracle und Funding und ist weniger verlässlich. Funding-Zahlungen werden nicht simuliert.
- Seit 10.12.2026 kopieren a und c nur noch Krypto. Auf HIP-3-Märkten sprangen einzelne Konten meist innerhalb einer Stunde rein und raus; das kostete nach Gebühren Geld (a/normal am 09.12.: 50 von 57 Trades auf HIP-3, zusammen −306 USDT). b und d handeln weiter alle Märkte, weil sie mindestens drei Konten in derselben Position verlangen.
- Varianten c und d (seit 09.12.2026) testen eine andere Ausstiegsregel: c kauft wie a, d wie b. Beide setzen den Stop 6 × ATR statt 3 × ATR vom Einstieg entfernt, damit normale Schwankungen sie nicht aus Positionen werfen, die die kopierten Konten weiter halten. Das Risiko pro Trade bleibt gleich, die Positionen sind dafür halb so gross. d verkauft erst, wenn keines seiner kopierten Konten die Position mehr hält (b schon, sobald weniger als drei sie halten). Die neuen Konten starten mit je 10’000 USDT; ihr Abstand zu BTC zählt ab ihrem eigenen Start. Anlass: in den ersten Tagen kamen fast alle Verluste von a und b vom eigenen Stop, während die kopierten Konten ihre Positionen hielten.
- Bei a und b liegt der Stop 3 × ATR vom Einstieg entfernt. Der ATR ist das Mittel der letzten 14 Handelsspannen samt Kurslücken aus abgeschlossenen Binance-Stundenkerzen. Die Profile vorsichtig, normal und aggressiv planen höchstens 0,5 %, 1 % bzw. 2 % des jeweiligen Kontostands bis zum Stop ein, inklusive Gebühren. Jede Position bindet ihren vollen Einsatz, auch bei Shorts. Die Simulation bucht beim Einstieg und beim Ausstieg eine Gebühr auf den jeweiligen Gegenwert: 0,1 % bei Binance-Kursen, 0,045 % bei normalen Hyperliquid-Perps und 0,09 % bei HIP-3-Märkten (Taker, Standardstufe ohne Rabatte). Der Bericht zeigt bei jedem Trade die Marktart (Krypto, Aktie/Sonstiges, Index, Rohstoff, Devisen).
- Der Ausstieg erfolgt, wenn alle beteiligten Quellkonten ihre ursprüngliche Richtung geschlossen haben, der Stop erreicht wird oder drei Tage seit dem Einstieg verstrichen sind. Bei Kurslücken gilt der erste danach beobachtete Binance-Kurs. Der tatsächliche simulierte Verlust kann dadurch höher als geplant ausfallen.

## Betrieb

Der Workflow [copy-bot](../.github/workflows/copy-bot.yml) startet auf `main` bei Änderungen am Copy-Bot, per «Run workflow» oder über den Ersatz-Zeitplan alle sechs Stunden. Ein Lauf beobachtet den Markt rund fünfeinhalb Stunden und startet nach erfolgreichem Abschluss den nächsten Lauf. Jeder Check sichert die offenen Positionen, die Kontostände, das Journal und den Bericht auf dem separaten Branch `copy-bot-state`. `state.json` enthält die vollständigen Angaben zu Einstiegen und Ausstiegen. Der Bericht kürzt die Adressen der öffentlichen Quellkonten.

Der Vergleich mit Bitcoin beginnt beim ersten verfügbaren BTC/USDT-Kurs. Cash und offene Positionen ergeben den ausgewiesenen Kontostand. Dieser Versuch bewertet beide Varianten anhand der später beobachteten Ergebnisse und der Kostenhürde aus H-042.

Die Tests laufen mit Beispieldaten in CI. Lokal ab der Repo-Wurzel:

```sh
cd copy-bot
python3 -m unittest discover -s tests -v
```

## Ausstiegs-Labor

`exit_lab.py` rechnet alle bisherigen Einstiege des Paper-Bots mit verschiedenen Ausstiegsregeln nach (Stops, Ziele, nachziehender Stop, Zeitlimits, Ausstieg wie die kopierten Trader). Grundlage sind 5-Minuten-Kerzen und die echten Ausführungen der Trader, Gebühren wie im Bot. Start: Actions → `copy-exit-lab` → Run workflow. Das Ergebnis landet auf dem Branch `copy-bot-lab` (`copy-bot/EXIT_LAB.md`, `copy-bot/exit_lab.json`). Der Lauf liest den Paper-Zustand nur und schreibt nie auf `copy-bot-state`.
