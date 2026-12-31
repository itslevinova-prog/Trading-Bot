# Aktien-Bot – Aktien im Fokus (H-043)

Paper-Trading-Bot für US-Aktien. Nur Simulation: gratis Kursdaten von Yahoo Finance (ohne Key), keine Orders, kein Echtgeld.

**Strategie (5-Minuten-Opening-Range-Breakout auf «Stocks in Play»):**
1. Jeden Börsentag um 9:36 Uhr New Yorker Zeit (15:36 Uhr Schweizer Zeit) wählt der Bot aus rund 100 grossen US-Aktien die 20 mit dem höchsten Volumen der ersten 5 Minuten im Vergleich zum Schnitt der letzten 14 Tage (mindestens normal). Zusätzlich gilt: Kurs ≥ 5 USD, ≥ 1 Mio. Aktien Tagesvolumen, ATR ≥ 0,50 USD.
2. Ist die erste 5-Minuten-Kerze gestiegen, kauft er, sobald der Kurs ihr Hoch übersteigt. Ist sie gefallen, geht er Short, sobald der Kurs ihr Tief unterschreitet.
3. Der Stop liegt bei vorsichtig und normal auf der anderen Seite der ersten 5 Minuten, bei atr und atr-fokus wie im Paper 10 % der 14-Tage-ATR vom Einstieg. Fünf Minuten vor Börsenschluss wird alles geschlossen, nie über Nacht.
4. Profile: vorsichtig 0,5 % Risiko pro Trade (max. 1× Kapital), normal 1 % (max. 2×), atr 1 % (max. 4×, wie im Paper), atr-fokus wie atr, aber nur Aktien mit mindestens doppeltem Volumen in den ersten 5 Minuten. Je Profil 10’000 USD Startkapital. aggressiv (2 %, max. 4×) ist seit 21.12.2026 stillgelegt, vorsichtig und normal seit 22.12.2026. Aktiv sind atr und atr-fokus.

**Auswertung bis 21.12.2026 (Profil normal, 52 Trades):** −6,4 %. Stops kosteten im Schnitt rund 58 USD, die bis Börsenschluss gehaltenen Trades brachten im Schnitt rund 21 USD (70 % davon im Plus). Long −713 USD, Short +76 USD. Der Stop auf der anderen Seite der ersten 5 Minuten weicht vom Paper ab (dort 10 % ATR); die neuen Profile atr und atr-fokus testen deshalb die Regel aus dem Paper parallel. Das Universum ist mit rund 100 Grosskonzernen viel kleiner als im Paper (über 7’000 Aktien), daher zusätzlich der Volumenfilter bei atr-fokus.
5. Kosten: 0,02 % Slippage pro Ausführung, keine Kommission.

Geprüft wird jede Minute mit 1-Minuten-Kerzen. Nach einem Neustart werden höchstens 15 Minuten nachgeholt. Idee: Zarattini, Barbon & Aziz (2023), *A Profitable Day Trading Strategy for the U.S. Equity Market*.

**Betrieb:** Workflow `.github/workflows/stock-bot.yml`, Läufe von je 5,5 Stunden, die sich selbst verketten (Cron als Reserve). Der Zustand und der Bericht `REPORT.md` liegen im privaten Ergebnis-Repository. Ausserhalb der Börsenzeiten wartet der Bot nur.

Lokal: `python stock-bot/run.py --replay --state-dir /tmp/replay` spielt den letzten Börsentag nach. Tests: `cd stock-bot && python -m unittest discover -s tests`.
