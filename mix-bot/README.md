# Claude-Bots: Treffer, Geld, Nasdaq und Krypto (H-048, H-049)

Vier Paper-Konten mit je 25’000 USD. Kein echtes Geld, keine Keys, nur gratis Kursdaten (Yahoo Finance, Hyperliquid, öffentliche Binance-Spot-API).

- **Claude Treffer Bot:** nur Bausteine mit hoher Trefferquote.
- **Claude Geld Bot:** alles auf Gewinn, dafür mehr Trades im Minus.
- **Claude Nasdaq Bot:** nur Nasdaq 100 (QQQ), standhaft (H-049, siehe unten).
- **Claude Krypto Bot:** nur Krypto, standhaft (H-049, siehe unten).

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

## Betrieb

- Workflow `mix-bot.yml`: nach US-Börsenschluss (21:37 UTC) und einmal pro Tag für Krypto (00:19 UTC).
- Entscheid mit dem offiziellen Schlusskurs, Ausführung mit der ersten Minute fünf Minuten danach.
- Not-Aus für neue Einstiege: Datei `mix-bot/STOP` anlegen.
- Tests: `cd mix-bot && python -m unittest discover -s tests`.
- `check.py` braucht die Daten-Caches des Workflows `swing-lab.yml` (Branch `swing/lab`).
