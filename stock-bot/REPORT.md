# Aktien-Bot – Aktien im Fokus (H-043)

Paper Trading mit gratis Kursdaten von Yahoo Finance · 10’000 USD Startkapital je Profil · US-Börse Mo–Fr 15:30–22:00 Uhr (Schweizer Zeit) · nie über Nacht.

Letzter Check: 30.12.2026 15:44 (Schweizer Zeit).

## Kontostand

Zum Vergleich: S&P 500 (SPY) seit Start (07.12.2026 15:36): +1,63%.

| Profil | Risiko pro Trade | Stop | Kontostand | Rendite | Abgeschlossene Trades | Trefferquote | Offen |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| atr (seit 21.12.2026 10:52) | 1,0% (max. 4× Kapital) | 10 % ATR vom Einstieg | 9’944.86 USD | -0,55% | 20 | 20% | 1 |
| atr-fokus (seit 21.12.2026 10:52), nur Volumen ≥ 2× normal | 1,0% (max. 4× Kapital) | 10 % ATR vom Einstieg | 10’114.77 USD | +1,15% | 5 | 20% | 0 |

### Stillgelegt (keine neuen Trades)

| Profil | Risiko pro Trade | Stop | Kontostand | Rendite | Abgeschlossene Trades | Trefferquote | Offen |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| vorsichtig | 0,5% (max. 1× Kapital) | andere Seite der ersten 5 Min. | 9’782.62 USD | -2,17% | 60 | 42% | 0 |
| normal | 1,0% (max. 2× Kapital) | andere Seite der ersten 5 Min. | 9’563.47 USD | -4,37% | 57 | 42% | 0 |
| aggressiv | 2,0% (max. 4× Kapital) | andere Seite der ersten 5 Min. | 8’721.22 USD | -12,79% | 51 | 43% | 0 |

- **aggressiv:** Seit 21.12.2026 stillgelegt: gleiche Trades wie normal, nur mit doppeltem Risiko; verdoppelte bis dahin nur den Verlust.
- **vorsichtig:** Seit 22.12.2026 stillgelegt: rund −2 % nach 60 Trades, ersetzt durch atr und atr-fokus mit dem Stop aus dem Paper.
- **normal:** Seit 22.12.2026 stillgelegt: rund −4 % nach 57 Trades, ersetzt durch atr und atr-fokus mit dem Stop aus dem Paper.

## Heutige Auswahl (2026-12-30, US-Datum)

Die 20 Aktien mit dem im Vergleich zu normal höchsten Volumen in den ersten 5 Minuten. Richtung = Richtung der ersten 5-Minuten-Kerze.

| Rang | Aktie | Volumen × normal | Erste 5 Min. | Richtung | Einstieg bei | Stop (normal) | Status |
| ---: | --- | ---: | ---: | --- | ---: | ---: | --- |
| 1 | ABT | 3.0× | +2,40% | Long (Kauf) | 113.16 | 109.43 | eingestiegen |
| 2 | LOW | 1.4× | -0,12% | Short (Wette auf fallend) | 219.11 | 220.07 | eingestiegen |
| 3 | GOOGL | 1.2× | -0,71% | Short (Wette auf fallend) | 282.95 | 285.19 | eingestiegen |
| 4 | PLTR | 1.1× | +0,47% | Long (Kauf) | 211.83 | 209.43 | eingestiegen |
| 5 | UBER | 1.1× | -0,53% | Short (Wette auf fallend) | 58.45 | 59.10 | wartet |
| 6 | CSCO | 1.0× | +0,71% | Long (Kauf) | 137.95 | 136.22 | eingestiegen |

## Offene Positionen (Profil atr)

| Aktie | Richtung | Stück | Einstieg | Stop | Kurs |
| --- | --- | ---: | ---: | ---: | ---: |
| LOW | Short (Wette auf fallend) | 181 | 219.07 | 219.48 | 219.01 |

## Letzte 15 Trades mit Begründung (Profil atr)

Das Profil atr-fokus macht davon nur die Trades mit mindestens doppeltem Volumen.

### GOOGL · Short (Wette auf fallend) · -107.59 USD

- **Einstieg:** 30.12.2026 15:36, 130 Stück zu 282.89 USD
- **Warum:** Aktie im Fokus (Rang 3/20): Volumen der ersten 5 Minuten 1.2× so hoch wie normal; erste Kerze gefallen (-0.71%). Short unter dem Tief der ersten 5 Minuten (282.95 USD), Einstieg 282.89 USD, Stop 283.66 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 30.12.2026 15:37 zu 283.72 USD – Stop erreicht

### PLTR · Long (Kauf) · -12.47 USD

- **Einstieg:** 30.12.2026 15:36, 16 Stück zu 211.87 USD
- **Warum:** Aktie im Fokus (Rang 4/20): Volumen der ersten 5 Minuten 1.1× so hoch wie normal; erste Kerze gestiegen (+0.47%). Kauf über dem Hoch der ersten 5 Minuten (211.83 USD), Einstieg 211.87 USD, Stop 211.17 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 30.12.2026 15:36 zu 211.09 USD – Stop erreicht

### ABT · Long (Kauf) · -88.77 USD

- **Einstieg:** 30.12.2026 15:36, 358 Stück zu 113.18 USD
- **Warum:** Aktie im Fokus (Rang 1/20): Volumen der ersten 5 Minuten 3.0× so hoch wie normal; erste Kerze gestiegen (+2.40%). Kauf über dem Hoch der ersten 5 Minuten (113.16 USD), Einstieg 113.18 USD, Stop 112.96 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 30.12.2026 15:36 zu 112.93 USD – Stop erreicht

### DIS · Long (Kauf) · 21.43 USD

- **Einstieg:** 23.12.2026 16:30, 129 Stück zu 134.63 USD
- **Warum:** Aktie im Fokus (Rang 3/20): Volumen der ersten 5 Minuten 1.1× so hoch wie normal; erste Kerze gestiegen (+0.37%). Kauf über dem Hoch der ersten 5 Minuten (134.60 USD), Einstieg 134.63 USD, Stop 134.35 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 23.12.2026 21:55 zu 134.79 USD – Börsenschluss: Position vor 22:00 Uhr (Schweizer Zeit) geschlossen

### QCOM · Long (Kauf) · 275.38 USD

- **Einstieg:** 23.12.2026 15:38, 136 Stück zu 161.83 USD
- **Warum:** Aktie im Fokus (Rang 2/20): Volumen der ersten 5 Minuten 1.2× so hoch wie normal; erste Kerze gestiegen (+0.33%). Kauf über dem Hoch der ersten 5 Minuten (161.54 USD), Einstieg 161.83 USD, Stop 161.10 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 23.12.2026 21:55 zu 163.85 USD – Börsenschluss: Position vor 22:00 Uhr (Schweizer Zeit) geschlossen

### MA · Long (Kauf) · -37.54 USD

- **Einstieg:** 23.12.2026 15:41, 26 Stück zu 673.30 USD
- **Warum:** Aktie im Fokus (Rang 4/20): Volumen der ersten 5 Minuten 1.0× so hoch wie normal; erste Kerze gestiegen (+0.06%). Kauf über dem Hoch der ersten 5 Minuten (673.17 USD), Einstieg 673.30 USD, Stop 672.08 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 23.12.2026 15:44 zu 671.86 USD – Stop erreicht

### INTC · Short (Wette auf fallend) · -89.42 USD

- **Einstieg:** 22.12.2026 15:42, 251 Stück zu 55.98 USD
- **Warum:** Aktie im Fokus (Rang 6/20): Volumen der ersten 5 Minuten 1.4× so hoch wie normal; erste Kerze gefallen (-1.41%). Short unter dem Tief der ersten 5 Minuten (55.99 USD), Einstieg 55.98 USD, Stop 56.32 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 19:42 zu 56.34 USD – Stop erreicht

### QCOM · Short (Wette auf fallend) · -105.81 USD

- **Einstieg:** 22.12.2026 15:43, 139 Stück zu 159.47 USD
- **Warum:** Aktie im Fokus (Rang 2/20): Volumen der ersten 5 Minuten 2.2× so hoch wie normal; erste Kerze gefallen (-0.71%). Short unter dem Tief der ersten 5 Minuten (159.50 USD), Einstieg 159.47 USD, Stop 160.20 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 19:30 zu 160.23 USD – Stop erreicht

### COST · Short (Wette auf fallend) · -9.55 USD

- **Einstieg:** 22.12.2026 16:31, 4 Stück zu 1040.09 USD
- **Warum:** Aktie im Fokus (Rang 7/20): Volumen der ersten 5 Minuten 1.3× so hoch wie normal; erste Kerze gefallen (-0.26%). Short unter dem Tief der ersten 5 Minuten (1040.30 USD), Einstieg 1040.09 USD, Stop 1042.11 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 16:56 zu 1042.48 USD – Stop erreicht

### PLTR · Long (Kauf) · -16.93 USD

- **Einstieg:** 22.12.2026 16:23, 20 Stück zu 206.26 USD
- **Warum:** Aktie im Fokus (Rang 5/20): Volumen der ersten 5 Minuten 1.5× so hoch wie normal; erste Kerze gestiegen (+0.56%). Kauf über dem Hoch der ersten 5 Minuten (206.22 USD), Einstieg 206.26 USD, Stop 205.46 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 16:25 zu 205.41 USD – Stop erreicht

### CRM · Short (Wette auf fallend) · -21.99 USD

- **Einstieg:** 22.12.2026 16:02, 28 Stück zu 154.45 USD
- **Warum:** Aktie im Fokus (Rang 4/20): Volumen der ersten 5 Minuten 1.6× so hoch wie normal; erste Kerze gefallen (-0.40%). Short unter dem Tief der ersten 5 Minuten (154.48 USD), Einstieg 154.45 USD, Stop 155.21 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 16:11 zu 155.24 USD – Stop erreicht

### KO · Short (Wette auf fallend) · -47.42 USD

- **Einstieg:** 22.12.2026 15:36, 285 Stück zu 93.49 USD
- **Warum:** Aktie im Fokus (Rang 10/20): Volumen der ersten 5 Minuten 1.1× so hoch wie normal; erste Kerze gefallen (-0.57%). Short unter dem Tief der ersten 5 Minuten (93.51 USD), Einstieg 93.49 USD, Stop 93.64 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 15:43 zu 93.66 USD – Stop erreicht

### AMD · Short (Wette auf fallend) · -104.71 USD

- **Einstieg:** 22.12.2026 15:36, 31 Stück zu 467.23 USD
- **Warum:** Aktie im Fokus (Rang 9/20): Volumen der ersten 5 Minuten 1.2× so hoch wie normal; erste Kerze gefallen (-2.41%). Short unter dem Tief der ersten 5 Minuten (467.33 USD), Einstieg 467.23 USD, Stop 470.52 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 22.12.2026 15:37 zu 470.61 USD – Stop erreicht

### QCOM · Short (Wette auf fallend) · 127.04 USD

- **Einstieg:** 21.12.2026 15:57, 124 Stück zu 164.21 USD
- **Warum:** Aktie im Fokus (Rang 5/20): Volumen der ersten 5 Minuten 1.7× so hoch wie normal; erste Kerze gefallen (-0.90%). Short unter dem Tief der ersten 5 Minuten (164.24 USD), Einstieg 164.21 USD, Stop 164.92 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 21.12.2026 21:55 zu 163.18 USD – Börsenschluss: Position vor 22:00 Uhr (Schweizer Zeit) geschlossen

### NVDA · Short (Wette auf fallend) · 398.22 USD

- **Einstieg:** 21.12.2026 15:37, 130 Stück zu 143.47 USD
- **Warum:** Aktie im Fokus (Rang 2/20): Volumen der ersten 5 Minuten 2.2× so hoch wie normal; erste Kerze gefallen (-0.51%). Short unter dem Tief der ersten 5 Minuten (143.50 USD), Einstieg 143.47 USD, Stop 144.23 USD (10 % der Tagesschwankung (ATR) vom Einstieg).
- **Ausstieg:** 21.12.2026 21:55 zu 140.41 USD – Börsenschluss: Position vor 22:00 Uhr (Schweizer Zeit) geschlossen

## Regeln

1. Jeden Börsentag um 15:36 Uhr: von rund 100 grossen US-Aktien die 20 mit dem höchsten Volumen der ersten 5 Minuten im Vergleich zu den letzten 14 Tagen (mindestens normal), Kurs ≥ 5 USD, ≥ 1 Mio. Aktien pro Tag, Tagesschwankung ≥ 0,50 USD.
2. Erste 5-Minuten-Kerze gestiegen: Kauf, sobald der Kurs ihr Hoch übersteigt. Gefallen: Short, sobald der Kurs ihr Tief unterschreitet.
3. Stop: vorsichtig und normal auf der anderen Seite der ersten 5 Minuten; atr und atr-fokus wie im Paper 10 % der durchschnittlichen Tagesschwankung (14-Tage-ATR) vom Einstieg. Spätestens um 21:55 Uhr wird alles geschlossen.
4. Grösse: Verlust bis zum Stop höchstens 0,5 % (vorsichtig) bzw. 1 % (normal, atr, atr-fokus) des Kontos; Gesamtposition höchstens 1× / 2× / 4× / 4× das Kapital. atr-fokus handelt nur Aktien mit mindestens doppeltem Volumen in den ersten 5 Minuten.
5. Kosten: 0,02 % Slippage pro Kauf und Verkauf, keine Kommission (wie bei gängigen US-Brokern).

Quelle der Idee: Zarattini, Barbon & Aziz (2023), *A Profitable Day Trading Strategy for the U.S. Equity Market*.
