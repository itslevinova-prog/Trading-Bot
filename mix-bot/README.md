# Claude-Bots: Treffer, Geld, Nasdaq, Krypto und Daytrading (H-048 bis H-050)

Fünf Paper-Konten mit je 25’000 USD. Kein echtes Geld, keine Keys, nur gratis Kursdaten (Yahoo Finance, Hyperliquid, öffentliche Binance-Spot-API).

Yahoo liefert den letzten US-Handelstag nach Börsenschluss teils stundenlang ohne Schlusskurs. Dann nimmt der Bot den Schlusskurs aus Yahoos Kursanzeige desselben Tages; fehlt auch der, steht im Bericht, dass der US-Teil warten muss.

- **Claude Treffer Bot:** nur Bausteine mit hoher Trefferquote.
- **Claude Geld Bot:** alles auf Gewinn, dafür mehr Trades im Minus.
- **Claude Nasdaq Bot:** nur Nasdaq 100 (QQQ), standhaft (H-049, siehe unten).
- **Claude Krypto Bot:** nur Krypto, standhaft (H-049, siehe unten).
- **Claude Daytrading Bot:** schnelle Trades in Nasdaq und Krypto (H-050, siehe unten).

Stand und Trades mit Begründung: Branch `mix-bot-state`, Datei `mix-bot/REPORT.md`.

## Die vier Bausteine

| Baustein | Regel in einem Satz | Treffer Bot | Geld Bot |
| --- | --- | ---: | ---: |
| US-Rücksetzer | SPY, QQQ, DIA, IWM nach schwachen Tagen in bis zu 4 Stufen kaufen, in die Erholung verkaufen, spätestens nach 10 Tagen | bis 3× Konto | bis 3× Konto |
| US-Nacht | nach schwachem Schluss im Aufwärtstrend bis zur nächsten Eröffnung halten | – | bis 2× Konto |
| Claude Regel | Nasdaq-Momentum in der US-Session, unverändert aus `ldn-nq/claude.py` (H-047) | – | bis 3× Konto |
| Funding-Ernte | Coin auf Binance Spot kaufen, gleich viel auf Hyperliquid shorten, Funding kassieren (7-Tage-Schnitt > 0,05 % pro Tag, raus sobald ≤ 0) | 70 % Kapital | 20 % Kapital |

Rücksetzer und Nacht sind nicht eine einzelne Regel, sondern 30 bzw. 6 benachbarte Regeln, die abstimmen. Der Anteil der Ja-Stimmen ist die Positionsgrösse. So hängt nichts an einer zufällig guten Einstellung. Kapitalbedarf zusammen höchstens 100 %: Spot voll bezahlt, Funding-Short mit einem Drittel Marge, US-Positionen mit 10 % Marge.

## Backtest mit dem Live-Code (`check.py`)

1.7.2020 bis 30.11.2026, nach Kosten und 5 % Finanzierung pro Jahr auf US-Positionen:

| | Treffer Bot | Geld Bot |
| --- | ---: | ---: |
| Rendite pro Jahr | +28,4 % | +66,6 % |
| Trefferquote | **88 %** (624 Trades) | 55 % (4061 Trades) |
| Monate im Plus | 86 % | 73 % |
| Grösster Rückgang | 11,0 % | 20,7 % |
| Schlechtester Monat | −4,9 % | −8,0 % |
| 2021 / 22 / 23 / 24 / 25 / 26 | +85 / +4 / +12 / +38 / +18 / +21 % | +84 / +83 / +64 / +61 / +43 / +65 % |
| Mit höheren Kosten | +27,5 % pro Jahr | +38,7 % pro Jahr |

Treffer je Baustein: Rücksetzer 92 %, Funding 78 %, Nacht 56 %, Claude Regel 40 % (gewinnt über grosse Gewinner).

### Was dagegen spricht

- **Längerer Zeitraum ist schlechter.** Nur der US-Teil seit 2001: Treffer Bot +5,5 % pro Jahr mit 29,5 % Rückgang, schlechtester Tag −19,1 % (8.8.2011). Der Zeitraum ab 2020 war günstig, das Jahr 2021 beim Funding aussergewöhnlich.
- **Die Trefferquote allein beweist nichts.** Mit zufällig gemischten Tagen haben die Rücksetzer immer noch 82 % Treffer. Der Gewinn verschwindet dann aber (Median +0,1 % pro Jahr); 0 von 60 Zufallsreihen waren besser als die echte (+5,5 %).
- **Crash-Risiko.** Mit 3× Hebel kostet ein Tag wie der 19.10.1987 (−20 %) bei voller Position rund 60 % des Treffer-Kontos; beim Geld Bot (Rücksetzer und Nacht zusammen bis 5×) wäre das Konto leer. Die Daten der Crash-Probe beginnen erst 1992.
- **Funding schwindet:** Hyperliquid 2023–24 rund +27 % pro Jahr, 2025–26 noch rund +5 bis +7 %.
- **Geld Bot reagiert auf Kosten:** Der Vorteil je Trade ist bei Nacht und Claude Regel nur rund 0,05 %.
- Die Gewichte wurden mit Blick auf denselben Zeitraum gewählt. Der Vorwärtstest ab 22.12.2026 zählt, nicht der Backtest.
- Vereinfachungen: ETF-Käufe mit 10 % Marge wie bei einem CFD, Nachschuss zwischen den Börsen ohne Verzögerung, keine Teilausführungen.

## Verworfen (rund 51’000 Varianten, `swing-bot/`)

| Idee | Ergebnis |
| --- | --- |
| Rücksetzer mit Hebel 5–10 (`lab7`) | bis 2009 +29 % pro Jahr, seit 2018 rund +2 % mit bis zu 83 % Rückgang |
| Krypto-Rücksetzer (`lab7`) | 2020–22 bis +446 % pro Jahr, 2025–26 −24 % |
| Neue Coins shorten (`lab4`) | 60–80 % Treffer, einzelne Verluste über 900 % |
| Funding-Differenz Hyperliquid/Binance (`lab10`) | 2023–24 +20 %, 2025–26 0 %, Treffer 61 % → 30 % |
| Funding nur auf Binance (`lab5`) | 2021 +95 %, 2025–26 rund 0 % |
| Krypto-Momentum (`lab4`, `lab9`) | auf Binance gut, auf Hyperliquid 2026 −2 % |
| Volatilität verkaufen, Monatswechsel (`lab3`, `lab11`) | seit 2018 kaum Vorteil bzw. zu schwach |

## Nur Nasdaq und nur Krypto (H-049)

**Claude Nasdaq Bot:** die US-Rücksetzer von oben, aber nur QQQ, bis 3× Konto.
**Claude Krypto Bot:** Rücksetzer in den 30 meistgehandelten Hyperliquid-Perpetuals (bis 1× Konto, je Coin höchstens 1/30) plus Funding-Ernte (60 % Kapital). Neue Rücksetzer-Käufe nur, wenn Coin **und** Bitcoin über ihrem 200-Tage-Schnitt stehen; Nachkauf ab −3 %, Verkauf in die Erholung, spätestens nach 10 Tagen.

| Backtest mit dem Live-Code (`check_single.py`) | Nasdaq Bot | Krypto Bot |
| --- | ---: | ---: |
| Zeitraum | 6/2001–12/2026 | 7/2020–11/2026 |
| Rendite pro Jahr | +9,6 % (ab 7/2020: +13,4 %) | +20,7 % |
| Trefferquote | **92 %** von 459 | **83 %** von 1759 |
| Monate im Plus | 82 % | 77 % |
| Grösster Rückgang | 24,1 % (ab 7/2020: 16,7 %) | 7,4 % |
| 2021 / 22 / 23 / 24 / 25 / 26 | +22 / +6 / +6 / +19 / +13 / +23 % | +70 / 0 / +15 / +31 / +11 / +3 % |

Was dagegen spricht:

- **Nasdaq:** nur rund 18 Trades pro Jahr. Schlechtester Tag −11,9 % (8.8.2011); ein Tag wie 1987 würde bei voller Position rund 60 % kosten. Mit gemischten Tagen bleiben 83 % Treffer, aber kein Gewinn; 0 von 60 Zufallsreihen waren besser als die echte.
- **Krypto:** Der Gewinn von 2021 kam grösstenteils vom Funding. 2026 brachten die Rücksetzer −1 %, 2022 gab es fast keine Trades. In schwachen Zeiten steht der Bot still.
- Die erste Krypto-Version (10 Coins, ohne Bitcoin-Bedingung) verlor auf Hyperliquid 2026 rund 5 % und wurde ersetzt. Die neue Version wurde nach 2020–2024 gewählt und auf drei Quellen geprüft (Binance Perpetual, Binance Spot, Hyperliquid), aber nach Blick auf das schlechte Jahr 2026.

Verworfen (rund 190 weitere Varianten, `swing-bot/lab13.py`, `lab14.py`): Nasdaq-Rücksetzer innerhalb des Tages (60–65 % Treffer, aber Verlust), Krypto-Shorts in fallenden Märkten (in 2020/21 deutliche Verluste), Krypto mit 5–20 Coins, Stop-Loss auf Rücksetzer (weniger Gewinn, kaum weniger Risiko).

## Daytrading: Nasdaq und Krypto (H-050)

1. **Nasdaq (3× Konto):** Claude Regel aus `ldn-nq/claude.py`, jeden Abend flach, im Schnitt ein Trade pro Handelstag, Dauer im Median 60 Minuten.
2. **Panik-Käufe in 34 grossen Coins (`panic.py`):** Fällt ein Coin in 4 Stunden um mindestens 10 % und mehr als viermal so stark wie üblich, kauft der Bot fünf Minuten nach der Signal-Kerze. Normale Grösse 5 % des Kontos bei 12 % Absturz, bei tieferen Abstürzen entsprechend mehr (höchstens 12,5 %), halb so viel, wenn nur 1–2 Coins fallen (H-051). Eine Hälfte wird verkauft, wenn 25 % des Absturzes aufgeholt sind, die andere bei 50 %, spätestens nach 12 Stunden. Zusammen höchstens 2× Konto. Grund: In solchen Momenten werden gehebelte Positionen zwangsverkauft.

Backtest mit dem Live-Code (`check_day.py`), 2/2020 bis 12/2026, nach Kosten:

| | Zusammen | nur Nasdaq 3× | nur Krypto |
| --- | ---: | ---: | ---: |
| Rendite pro Jahr | +109,7 % | +39,1 % | +50,9 % |
| ohne den Crash vom 10.10.2025 | +96,6 % | +39,1 % | +41,4 % |
| Trefferquote | 66 % | 40 % | 79 % |
| Grösster Rückgang | 18,7 % | 20,5 % | 10,2 % |
| Schlechtester Monat / Tag | −15,0 % / −10,9 % | −11,4 % / −10,9 % | −9,9 % / −10,2 % |
| 2021 / 22 / 23 / 24 / 25 / 26 | +241 / +163 / +81 / +98 / +103 / +40 % | +37 / +77 / +51 / +25 / +24 / +32 % | +149 / +49 / +20 / +59 / +64 / +6 % |

Mit deutlich höheren Kosten: +78,7 % pro Jahr.

### Verbesserung H-051 (22.12.2026, vor dem ersten Trade)

- **Krypto:** Grösse nach Absturztiefe und Zahl der fallenden Coins, Obergrenze 2× statt 1,5×. Vorher +91,6 % pro Jahr bei 18,7 % Rückgang. Tiefere Abstürze brachten in allen drei Zeiträumen mehr je Trade. Ohne den 10.10.2025 bleibt ein Vorsprung von +96,6 % gegen +87,4 %; in den letzten 12 Monaten gibt es keinen (+37,9 % gegen +39,2 %).
- **Nasdaq unverändert.** 23 Varianten der Positionsgrösse (nach Schwankung, nach Trend) wurden auf 2012–2020 geprüft, keine war dort klar besser. Wichtig: 2012–2020 brachte die Regel mit 3× nur **+16 % pro Jahr bei 27 % Rückgang**, deutlich weniger als ab 2021 (+39 %).

### Wie die Krypto-Regel geprüft wurde

Suche auf 16 Coins, danach die feste Regel auf 20 vorher nie betrachteten Coins (`lab18.py`). Mit der ursprünglichen Schwelle von 8 % bestätigte sich der Effekt dort für 2020–2024 klar (t 10,0 und 6,9), **2025–2026 aber nicht** (rund 0, das Jahr 2025 mit Verlust). Danach wurde die Schwelle auf 10 % angehoben, weil alle 18 Nachbarvarianten ab 10 % in jedem Jahr positiv waren. Diese Wahl fiel nach Blick auf alle Daten. Mit 10 % sind auch die 20 Coins allein in jedem Jahr positiv.

### Was dagegen spricht

- **Der Krypto-Teil wird schwächer:** 2026 nur +6 %; 2025 ohne den Crash vom 10. Oktober +5 % statt +64 %. In diesem Crash fielen Börsen teilweise aus, die Kurse waren kaum handelbar.
- Gewinne kommen an rund 30 Tagen pro Jahr gehäuft. Alle Coins fallen gleichzeitig, es gibt keinen Stop.
- Ein grosser Teil der Rendite stammt aus 2021.
- Der Backtest nutzt Binance-Kurse, live handelt der Bot mit Hyperliquid-Kursen.
- Der Bot läuft mehrmals täglich und spielt alle Fünf-Minuten-Kerzen seit dem letzten Lauf nach. Das Ergebnis hängt nicht von der Laufzeit ab, für echtes Geld bräuchte es aber ein dauernd laufendes Programm.

### Verworfen (rund 800 Varianten, `lab15.py` bis `lab17.py`)

Claude Regel auf Krypto (432 Varianten, keine in allen drei Zeiträumen im Plus), Bewegungen folgen, nach Sprüngen shorten (−80 %), Uhrzeit-Muster, Altcoins hinter Bitcoin, Rangfolge der Coins über Stunden, Nasdaq-Signal auf Bitcoin: alles kleiner als die Gebühren oder nicht stabil.

## Betrieb

- Workflow `mix-bot.yml`: nach US-Börsenschluss (21:37 UTC) und einmal pro Tag für Krypto (00:19 UTC). Panik-Käufe zusätzlich um 06:19, 12:19 und 17:19 UTC.
- Entscheid mit dem offiziellen Schlusskurs, Ausführung mit der ersten Minute fünf Minuten danach.
- Not-Aus für neue Einstiege: Datei `mix-bot/STOP` anlegen.
- Tests: `cd mix-bot && python -m unittest discover -s tests`.
- `check.py` braucht die Daten-Caches des Workflows `swing-lab.yml` (Branch `swing/lab`).
