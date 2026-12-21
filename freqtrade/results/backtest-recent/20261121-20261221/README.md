# Daytrading-Bots – Rückblick-Backtest 21.11.2026 bis 21.12.2026

Auf Wunsch des Repo-Besitzers. Gleiche Konfiguration wie im Turnier, keine Optimierung, 10’000 USDT Start je Bot, 0,1 % Gebühr pro Kauf und Verkauf (Binance Spot).

> ⚠️ Die Coin-Liste ist auf die heutige Liste der Live-Bots eingefroren (Freqtrade kann eine Volumen-Liste nicht backtesten). Das bevorzugt Coins, die heute gross sind. Ein Monat ist eine kleine Stichprobe; das Ergebnis ist keine Gewinnprognose.

| Bot | Profil | Trades | Gewinner | Ergebnis (USDT) | Rendite | Profit-Faktor | Max. Drawdown | Markt |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| H_032 Kapitulations-Rebound | aggressiv | 7 | 5 (71%) | +18,69 | +0,19 % | 1,06 | -2,98 % | +7,69 % |
| H_032 Kapitulations-Rebound | normal | 7 | 5 (71%) | +26,46 | +0,26 % | 1,18 | -1,49 % | +7,69 % |
| H_032 Kapitulations-Rebound | vorsichtig | 7 | 5 (71%) | +18,78 | +0,19 % | 1,25 | -0,75 % | +7,69 % |
| H_033 BTC-Lead-Lag | aggressiv | 2 | 1 (50%) | -10,09 | -0,10 % | 0,83 | -0,61 % | +7,69 % |
| H_033 BTC-Lead-Lag | normal | 3 | 1 (33%) | -23,73 | -0,24 % | 0,52 | -0,49 % | +7,69 % |
| H_033 BTC-Lead-Lag | vorsichtig | 3 | 1 (33%) | -22,35 | -0,22 % | 0,36 | -0,35 % | +7,69 % |
| H_036 Trend-Rücksetzer | aggressiv | 37 | 6 (16%) | -1’471,15 | -14,71 % | 0,06 | -14,71 % | +14,15 % |
| H_036 Trend-Rücksetzer | fix2 | 23 | 3 (13%) | -1’685,75 | -16,86 % | 0,05 | -17,16 % | +14,15 % |
| H_036 Trend-Rücksetzer | normal | 35 | 4 (11%) | -923,60 | -9,24 % | 0,05 | -9,24 % | +14,15 % |
| H_037 Swing-Ausbruch | aggressiv | 0 | – | +0,00 | +0,00 % | – | -0,00 % | +13,35 % |
| H_037 Swing-Ausbruch | fix2 | 0 | – | +0,00 | +0,00 % | – | -0,00 % | +13,35 % |
| H_037 Swing-Ausbruch | normal | 0 | – | +0,00 | +0,00 % | – | -0,00 % | +13,35 % |
| H_040 US-Session-Momentum | aggressiv | 20 | 4 (20%) | -1’421,81 | -14,22 % | 0,18 | -14,22 % | +0,47 % |
| H_040 US-Session-Momentum | normal | 23 | 6 (26%) | -850,13 | -8,50 % | 0,19 | -8,50 % | +0,47 % |
| H_040 US-Session-Momentum | vorsichtig | 21 | 5 (24%) | -386,96 | -3,87 % | 0,20 | -3,87 % | +0,47 % |
| H_041 KI-Bot | aggressiv | 72 | 35 (49%) | -1’065,73 | -10,66 % | 0,48 | -11,27 % | -8,09 % |
| H_041 KI-Bot | normal | 75 | 36 (48%) | -682,78 | -6,83 % | 0,46 | -7,15 % | -8,09 % |
| H_041 KI-Bot | vorsichtig | 57 | 24 (42%) | -400,35 | -4,00 % | 0,33 | -4,10 % | -8,09 % |

«Markt» = durchschnittliche Kursänderung der gehandelten Coins im selben Zeitraum.

## H_032 Kapitulations-Rebound – Trades (Profil normal)

| Coin | Kauf | Verkauf | Ergebnis (USDT) | Grund |
|---|---|---|---:|---|
| DODO/USDT | 2026-11-29 09:50 | 2026-11-29 13:10 | +50,18 | h032_target |
| ASTER/USDT | 2026-11-30 12:55 | 2026-11-30 18:45 | +11,99 | h032_target |
| TRX/USDT | 2026-12-01 02:25 | 2026-12-01 03:30 | +42,68 | h032_target |
| BTC/USDT | 2026-12-03 06:25 | 2026-12-03 07:25 | -75,86 | stop_loss |
| ASTER/USDT | 2026-12-03 08:20 | 2026-12-03 09:35 | -75,13 | stop_loss |
| LTC/USDT | 2026-12-04 23:20 | 2026-12-05 03:30 | +55,44 | h032_target |
| HOME/USDT | 2026-12-04 23:25 | 2026-12-05 05:25 | +17,16 | lab_time_stop |

## H_033 BTC-Lead-Lag – Trades (Profil normal)

| Coin | Kauf | Verkauf | Ergebnis (USDT) | Grund |
|---|---|---|---:|---|
| SOXLB/USDT | 2026-11-29 18:35 | 2026-11-29 18:50 | -48,94 | stop_loss |
| PEPE/USDT | 2026-11-29 18:35 | 2026-11-29 19:20 | -0,13 | stop_loss |
| ZEC/USDT | 2026-12-03 21:35 | 2026-12-04 00:35 | +25,33 | lab_time_stop |

## H_036 Trend-Rücksetzer – Trades (Profil normal)

| Coin | Kauf | Verkauf | Ergebnis (USDT) | Grund |
|---|---|---|---:|---|
| NEAR/USDT | 2026-11-27 04:15 | 2026-11-27 06:45 | -49,51 | stop_loss |
| PEPE/USDT | 2026-11-27 05:45 | 2026-11-27 08:15 | +11,41 | trailing_stop_loss |
| BTC/USDT | 2026-11-27 08:15 | 2026-11-27 11:45 | -25,89 | stop_loss |
| STRK/USDT | 2026-11-27 11:45 | 2026-11-27 12:00 | +6,61 | trailing_stop_loss |
| ONDO/USDT | 2026-11-27 12:00 | 2026-11-27 13:00 | -24,69 | stop_loss |
| BTC/USDT | 2026-11-27 13:00 | 2026-11-27 13:15 | -19,02 | stop_loss |
| SOL/USDT | 2026-11-27 13:30 | 2026-11-27 14:15 | -18,77 | stop_loss |
| RLUSD/USDT | 2026-11-27 06:45 | 2026-11-27 14:45 | -11,41 | lab_time_stop |
| RLUSD/USDT | 2026-12-01 04:00 | 2026-12-01 12:00 | -16,58 | lab_time_stop |
| UNI/USDT | 2026-12-01 12:15 | 2026-12-01 13:15 | -44,52 | stop_loss |
| ZEC/USDT | 2026-12-01 12:15 | 2026-12-01 14:00 | -49,28 | stop_loss |
| HYPE/USDT | 2026-12-01 14:15 | 2026-12-01 15:00 | -48,53 | stop_loss |
| ETH/USDT | 2026-12-01 15:00 | 2026-12-01 16:30 | -48,56 | stop_loss |
| BTC/USDT | 2026-12-01 15:00 | 2026-12-01 22:30 | -48,59 | stop_loss |
| SOL/USDT | 2026-12-01 15:00 | 2026-12-01 22:30 | -34,22 | stop_loss |
| PEPE/USDT | 2026-12-09 16:00 | 2026-12-09 16:45 | -47,01 | stop_loss |
| HYPE/USDT | 2026-12-09 17:15 | 2026-12-09 19:00 | -47,41 | stop_loss |
| ETH/USDT | 2026-12-09 18:00 | 2026-12-09 19:00 | -44,36 | stop_loss |
| SOL/USDT | 2026-12-09 18:15 | 2026-12-09 19:00 | -0,39 | stop_loss |
| ETH/USDT | 2026-12-09 19:45 | 2026-12-10 03:45 | -9,02 | lab_time_stop |
| TRX/USDT | 2026-12-09 19:45 | 2026-12-10 03:45 | -8,37 | lab_time_stop |
| ZEC/USDT | 2026-12-19 05:15 | 2026-12-19 05:15 | -10,00 | trailing_stop_loss |
| ZEC/USDT | 2026-12-19 05:30 | 2026-12-19 10:15 | -43,61 | stop_loss |
| SOXLB/USDT | 2026-12-19 05:15 | 2026-12-19 13:15 | -11,88 | lab_time_stop |
| BTC/USDT | 2026-12-19 13:15 | 2026-12-19 17:00 | -36,06 | stop_loss |
| HYPE/USDT | 2026-12-19 17:00 | 2026-12-19 17:15 | -42,74 | stop_loss |
| ZEC/USDT | 2026-12-19 17:15 | 2026-12-19 17:15 | -41,44 | stop_loss |
| TRX/USDT | 2026-12-19 10:15 | 2026-12-19 18:15 | -2,78 | lab_time_stop |
| BNB/USDT | 2026-12-20 00:00 | 2026-12-20 00:00 | -15,20 | stop_loss |
| STRK/USDT | 2026-12-20 00:00 | 2026-12-20 01:45 | -36,19 | stop_loss |
| SOL/USDT | 2026-12-19 18:00 | 2026-12-20 02:00 | +28,48 | lab_time_stop |
| ENA/USDT | 2026-12-20 03:00 | 2026-12-20 03:00 | -46,01 | stop_loss |
| SOXLB/USDT | 2026-12-20 03:00 | 2026-12-20 08:15 | -42,64 | stop_loss |
| BTC/USDT | 2026-12-20 08:15 | 2026-12-20 09:00 | -45,65 | stop_loss |
| ETH/USDT | 2026-12-20 08:15 | 2026-12-20 13:00 | +0,25 | trailing_stop_loss |

## H_040 US-Session-Momentum – Trades (Profil normal)

| Coin | Kauf | Verkauf | Ergebnis (USDT) | Grund |
|---|---|---|---:|---|
| STRK/USDT | 2026-11-22 14:00 | 2026-11-22 20:00 | -25,47 | h040_session_end_20 |
| NEAR/USDT | 2026-11-22 14:00 | 2026-11-22 20:00 | -22,02 | h040_session_end_20 |
| ETH/USDT | 2026-11-23 14:00 | 2026-11-23 15:00 | -17,44 | stop_loss |
| BTC/USDT | 2026-11-23 14:00 | 2026-11-23 16:00 | -163,58 | stop_loss |
| HYPE/USDT | 2026-11-27 14:00 | 2026-11-27 14:00 | -52,39 | stop_loss |
| BTC/USDT | 2026-11-29 14:00 | 2026-11-29 20:00 | +57,09 | h040_session_end_20 |
| ETH/USDT | 2026-11-29 14:00 | 2026-11-29 20:00 | +18,21 | h040_session_end_20 |
| NEAR/USDT | 2026-12-04 14:00 | 2026-12-04 18:00 | -50,50 | stop_loss |
| ENA/USDT | 2026-12-04 14:00 | 2026-12-04 18:00 | -50,02 | stop_loss |
| STRK/USDT | 2026-12-06 14:00 | 2026-12-06 20:00 | -31,92 | h040_session_end_20 |
| ENA/USDT | 2026-12-08 14:00 | 2026-12-08 14:00 | -75,04 | stop_loss |
| BTC/USDT | 2026-12-08 14:00 | 2026-12-08 15:00 | -52,39 | stop_loss |
| HYPE/USDT | 2026-12-09 14:00 | 2026-12-09 19:00 | -75,62 | stop_loss |
| ETH/USDT | 2026-12-09 14:00 | 2026-12-09 20:00 | +22,21 | h040_session_end_20 |
| SOL/USDT | 2026-12-09 14:00 | 2026-12-09 20:00 | -17,47 | h040_session_end_20 |
| STRK/USDT | 2026-12-13 14:00 | 2026-12-13 16:00 | -73,77 | stop_loss |
| HYPE/USDT | 2026-12-14 14:00 | 2026-12-14 20:00 | -29,83 | h040_session_end_20 |
| ETH/USDT | 2026-12-17 14:00 | 2026-12-17 20:00 | +60,39 | h040_session_end_20 |
| SOL/USDT | 2026-12-17 14:00 | 2026-12-17 20:00 | +25,03 | h040_session_end_20 |
| STRK/USDT | 2026-12-17 14:00 | 2026-12-17 20:00 | +11,11 | h040_session_end_20 |
| ETH/USDT | 2026-12-20 14:00 | 2026-12-20 14:00 | -52,83 | stop_loss |
| SOL/USDT | 2026-12-20 14:00 | 2026-12-20 14:00 | -103,93 | stop_loss |
| ZEC/USDT | 2026-12-20 14:00 | 2026-12-20 14:00 | -149,93 | stop_loss |

## H_041 KI-Bot – Trades (Profil normal)

| Coin | Kauf | Verkauf | Ergebnis (USDT) | Grund |
|---|---|---|---:|---|
| AVAX/USDT | 2026-12-03 04:00 | 2026-12-03 05:00 | -49,84 | stop_loss |
| NEAR/USDT | 2026-12-12 01:00 | 2026-12-12 13:00 | -17,27 | lab_time_stop |
| DOT/USDT | 2026-12-12 10:00 | 2026-12-12 15:00 | +15,99 | h041_ki_negativ |
| SOL/USDT | 2026-12-12 16:00 | 2026-12-12 23:00 | -49,73 | stop_loss |
| NEAR/USDT | 2026-12-12 14:00 | 2026-12-13 02:00 | -30,21 | lab_time_stop |
| PEPE/USDT | 2026-12-12 14:00 | 2026-12-13 02:00 | +1,15 | lab_time_stop |
| LTC/USDT | 2026-12-12 23:00 | 2026-12-13 10:00 | +16,58 | h041_ki_negativ |
| BTC/USDT | 2026-12-13 03:00 | 2026-12-13 10:00 | +11,01 | h041_ki_negativ |
| ETH/USDT | 2026-12-13 03:00 | 2026-12-13 10:00 | +28,76 | h041_ki_negativ |
| LINK/USDT | 2026-12-13 10:00 | 2026-12-13 12:00 | -25,42 | h041_ki_negativ |
| BNB/USDT | 2026-12-13 10:00 | 2026-12-13 22:00 | -22,52 | lab_time_stop |
| NEAR/USDT | 2026-12-13 10:00 | 2026-12-13 22:00 | -5,52 | lab_time_stop |
| PEPE/USDT | 2026-12-13 12:00 | 2026-12-14 00:00 | +5,69 | lab_time_stop |
| BTC/USDT | 2026-12-14 01:00 | 2026-12-14 08:00 | -49,44 | stop_loss |
| SOL/USDT | 2026-12-14 01:00 | 2026-12-14 13:00 | -21,13 | lab_time_stop |
| PEPE/USDT | 2026-12-14 01:00 | 2026-12-14 13:00 | -21,33 | lab_time_stop |
| ADA/USDT | 2026-12-14 13:00 | 2026-12-14 15:00 | +4,12 | h041_ki_negativ |
| NEAR/USDT | 2026-12-14 15:00 | 2026-12-14 16:00 | -48,31 | stop_loss |
| BNB/USDT | 2026-12-14 08:00 | 2026-12-14 20:00 | -28,34 | lab_time_stop |
| BCH/USDT | 2026-12-14 16:00 | 2026-12-14 21:00 | -37,33 | stop_loss |
| BTC/USDT | 2026-12-14 13:00 | 2026-12-14 22:00 | -48,91 | stop_loss |
| SOL/USDT | 2026-12-14 20:00 | 2026-12-14 22:00 | -48,49 | stop_loss |
| BTC/USDT | 2026-12-15 00:00 | 2026-12-15 04:00 | -47,94 | stop_loss |
| BNB/USDT | 2026-12-15 04:00 | 2026-12-15 05:00 | -47,55 | stop_loss |
| ETH/USDT | 2026-12-15 00:00 | 2026-12-15 10:00 | -14,25 | h041_ki_negativ |
| SOL/USDT | 2026-12-15 00:00 | 2026-12-15 10:00 | -11,75 | h041_ki_negativ |
| BTC/USDT | 2026-12-15 05:00 | 2026-12-15 11:00 | +18,95 | h041_ki_negativ |
| BNB/USDT | 2026-12-15 10:00 | 2026-12-15 11:00 | +10,56 | h041_ki_negativ |
| DOGE/USDT | 2026-12-15 10:00 | 2026-12-15 11:00 | +5,37 | h041_ki_negativ |
| LTC/USDT | 2026-12-15 11:00 | 2026-12-15 13:00 | +18,27 | h041_ki_negativ |
| NEAR/USDT | 2026-12-15 11:00 | 2026-12-15 20:00 | +39,95 | h041_ki_negativ |
| PEPE/USDT | 2026-12-15 11:00 | 2026-12-15 23:00 | +4,56 | lab_time_stop |
| XRP/USDT | 2026-12-15 23:00 | 2026-12-16 00:00 | -47,72 | stop_loss |
| SOL/USDT | 2026-12-15 20:00 | 2026-12-16 02:00 | -30,24 | h041_ki_negativ |
| BTC/USDT | 2026-12-15 15:00 | 2026-12-16 03:00 | -10,31 | lab_time_stop |
| DOGE/USDT | 2026-12-16 03:00 | 2026-12-16 09:00 | -47,45 | stop_loss |
| ETH/USDT | 2026-12-16 00:00 | 2026-12-16 12:00 | -9,45 | h041_ki_negativ |
| BNB/USDT | 2026-12-16 02:00 | 2026-12-16 14:00 | -23,24 | lab_time_stop |
| BTC/USDT | 2026-12-16 09:00 | 2026-12-16 15:00 | -47,05 | stop_loss |
| SUI/USDT | 2026-12-16 14:00 | 2026-12-16 19:00 | +7,20 | h041_ki_negativ |
| ETH/USDT | 2026-12-16 15:00 | 2026-12-16 19:00 | +1,14 | h041_ki_negativ |
| DOGE/USDT | 2026-12-16 12:00 | 2026-12-17 00:00 | +13,52 | lab_time_stop |
| SOL/USDT | 2026-12-17 00:00 | 2026-12-17 02:00 | +25,99 | h041_ki_negativ |
| BTC/USDT | 2026-12-16 19:00 | 2026-12-17 07:00 | +52,55 | lab_time_stop |
| BNB/USDT | 2026-12-16 19:00 | 2026-12-17 07:00 | +38,97 | lab_time_stop |
| BTC/USDT | 2026-12-17 08:00 | 2026-12-17 12:00 | +17,77 | h041_ki_negativ |
| BNB/USDT | 2026-12-17 08:00 | 2026-12-17 12:00 | +4,41 | h041_ki_negativ |
| PEPE/USDT | 2026-12-17 08:00 | 2026-12-17 12:00 | +34,39 | h041_ki_negativ |
| DOGE/USDT | 2026-12-17 13:00 | 2026-12-17 15:00 | +23,18 | h041_ki_negativ |
| PEPE/USDT | 2026-12-17 14:00 | 2026-12-17 15:00 | +10,05 | h041_ki_negativ |
| ETH/USDT | 2026-12-17 16:00 | 2026-12-17 17:00 | +10,84 | h041_ki_negativ |
| BNB/USDT | 2026-12-17 16:00 | 2026-12-17 21:00 | +27,39 | h041_ki_negativ |
| BCH/USDT | 2026-12-17 17:00 | 2026-12-17 23:00 | -47,49 | stop_loss |
| ETH/USDT | 2026-12-17 21:00 | 2026-12-17 23:00 | -48,23 | stop_loss |
| DOGE/USDT | 2026-12-17 23:00 | 2026-12-17 23:00 | -47,43 | stop_loss |
| XRP/USDT | 2026-12-17 23:00 | 2026-12-18 00:00 | -35,63 | h041_ki_negativ |
| ADA/USDT | 2026-12-17 23:00 | 2026-12-18 00:00 | -28,02 | h041_ki_negativ |
| BNB/USDT | 2026-12-18 00:00 | 2026-12-18 02:00 | +10,75 | h041_ki_negativ |
| BTC/USDT | 2026-12-17 16:00 | 2026-12-18 04:00 | -30,24 | lab_time_stop |
| NEAR/USDT | 2026-12-18 00:00 | 2026-12-18 04:00 | +6,01 | h041_ki_negativ |
| SOL/USDT | 2026-12-18 02:00 | 2026-12-18 08:00 | -17,63 | h041_ki_negativ |
| ETH/USDT | 2026-12-18 04:00 | 2026-12-18 09:00 | +2,18 | h041_ki_negativ |
| PEPE/USDT | 2026-12-18 04:00 | 2026-12-18 12:00 | -1,87 | h041_ki_negativ |
| BCH/USDT | 2026-12-18 08:00 | 2026-12-18 13:00 | -46,82 | stop_loss |
| BTC/USDT | 2026-12-18 14:00 | 2026-12-18 15:00 | +23,16 | h041_ki_negativ |
| BCH/USDT | 2026-12-18 14:00 | 2026-12-18 16:00 | +38,08 | h041_ki_negativ |
| XRP/USDT | 2026-12-18 20:00 | 2026-12-18 22:00 | +7,60 | h041_ki_negativ |
| BTC/USDT | 2026-12-18 20:00 | 2026-12-19 00:00 | -4,52 | h041_ki_negativ |
| ETH/USDT | 2026-12-18 20:00 | 2026-12-19 00:00 | +12,16 | h041_ki_negativ |
| BCH/USDT | 2026-12-19 16:00 | 2026-12-20 04:00 | -21,80 | h041_ki_negativ |
| PEPE/USDT | 2026-12-20 12:00 | 2026-12-20 22:00 | -46,69 | stop_loss |
| BCH/USDT | 2026-12-20 20:00 | 2026-12-20 22:00 | -46,13 | stop_loss |
| BCH/USDT | 2026-12-20 23:00 | 2026-12-21 00:00 | +14,86 | h041_ki_negativ |
| ARB/USDT | 2026-12-20 23:00 | 2026-12-21 00:00 | +13,14 | h041_ki_negativ |
| PEPE/USDT | 2026-12-20 23:00 | 2026-12-21 00:00 | +4,16 | force_exit |
