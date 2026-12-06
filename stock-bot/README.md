# Aktien-Bot – Aktien im Fokus (H-043)

Paper-Trading-Bot für US-Aktien. Nur Simulation: gratis Kursdaten von Yahoo Finance (ohne Key), keine Orders, kein Echtgeld.

**Strategie (5-Minuten-Opening-Range-Breakout auf «Stocks in Play»):**
1. Jeden Börsentag um 9:36 Uhr New Yorker Zeit (15:36 Uhr Schweizer Zeit) wählt der Bot aus rund 100 grossen US-Aktien die 20 mit dem höchsten Volumen der ersten 5 Minuten im Vergleich zum Schnitt der letzten 14 Tage (mindestens normal). Zusätzlich gilt: Kurs ≥ 5 USD, ≥ 1 Mio. Aktien Tagesvolumen, ATR ≥ 0,50 USD.
2. Ist die erste 5-Minuten-Kerze gestiegen, kauft er, sobald der Kurs ihr Hoch übersteigt. Ist sie gefallen, geht er Short, sobald der Kurs ihr Tief unterschreitet.
3. Der Stop liegt auf der anderen Seite der ersten 5 Minuten. Fünf Minuten vor Börsenschluss wird alles geschlossen, nie über Nacht.
4. Profile vorsichtig, normal und aggressiv: 0,5 % / 1 % / 2 % Risiko pro Trade, Gesamtposition höchstens 1× / 2× / 4× das Kapital. Je Profil 10’000 USD Startkapital.
5. Kosten: 0,02 % Slippage pro Ausführung, keine Kommission.

Geprüft wird jede Minute mit 1-Minuten-Kerzen. Nach einem Neustart werden höchstens 15 Minuten nachgeholt. Idee: Zarattini, Barbon & Aziz (2023), *A Profitable Day Trading Strategy for the U.S. Equity Market*.

**Betrieb:** Workflow `.github/workflows/stock-bot.yml`, Läufe von je 5,5 Stunden, die sich selbst verketten (Cron als Reserve). Der Zustand und der Bericht `REPORT.md` liegen im Branch `stock-bot-state`. Ausserhalb der Börsenzeiten wartet der Bot nur.

Lokal: `python stock-bot/run.py --replay --state-dir /tmp/replay` spielt den letzten Börsentag nach. Tests: `cd stock-bot && python -m unittest discover -s tests`.
