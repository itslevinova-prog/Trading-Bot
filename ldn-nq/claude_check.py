"""Checks the live code of the "claude" variant (H-047) on history: real contract sizes, costs, stress tests.

Usage: python claude_check.py <dir with nq.csv.gz/es.csv.gz> [--yahoo]
"""

from collections import defaultdict
import sys
import time

import claude
from backtest import load_csv
from engine import START_BALANCE


def play(sessions, first="0000", last="9999", trend=False, closes=None, **options):
    known, history, equity, trades, peak, drawdown = [], [], START_BALANCE, [], START_BALANCE, 0.0
    for day, start, bars in sessions:
        earlier = known if closes is None else [closes[key] for key in sorted(closes) if key < str(day)]
        if first <= str(day) < last and (not trend or len(earlier) >= claude.TREND_DAYS):
            only = claude.trend_side(earlier) if trend else None
            for trade in claude.trade_session(start, bars, history, equity, only=only, **options):
                equity += trade["pnl"]
                peak = max(peak, equity)
                drawdown = max(drawdown, 1 - equity / peak)
                trades.append(trade | {"day": str(day)})
        history.append(claude.profile(start, bars))
        known.append(bars[-1][4])
    return trades, equity, drawdown


def line(label, result):
    trades, equity, drawdown = result
    if not trades:
        return f"{label:34s} keine Trades"
    wins, losses = sum(t["pnl"] for t in trades if t["pnl"] > 0), -sum(t["pnl"] for t in trades if t["pnl"] < 0)
    days = defaultdict(float)
    for t in trades:
        days[t["day"]] += t["pnl"]
    return (f"{label:34s} {len(trades):5d} Trades an {len(days):4d} Tagen | im Plus {sum(t['pnl'] > 0 for t in trades) / len(trades):.0%} | "
            f"{equity / START_BALANCE - 1:+7.1%} | PF {wins / losses if losses else 0:.2f} | DD {drawdown:.1%} | "
            f"R {sum(t['r'] for t in trades) / len(trades):+.3f} | schlechtester Tag {min(days.values()):+.0f} USD | "
            f"Stops {sum(t['exit_reason'] == 'stop' for t in trades)}")


def main():
    sessions = claude.session_days(load_csv(sys.argv[1])["nq"])
    print(f"{len(sessions)} vollstaendige US-Sessions {sessions[0][0]} bis {sessions[-1][0]}")
    first, last = sessions[0][2], sessions[-1][2]
    print(f"Zum Vergleich, Nasdaq 100 halten: {last[-1][4] / first[0][1] - 1:+.1%}")
    print(line("Alles, mit Not-Stop (live)", play(sessions)))
    print(line("Alles, ohne Not-Stop", play(sessions, safety_stop=False)))
    print(line("Auswahl 2021-2023", play(sessions, last="2024")))
    print(line("Pruefung 2024-2026", play(sessions, first="2024")))
    print(line("Nach Veroeffentlichung ab 06/2024", play(sessions, first="2024-06")))
    for year in range(2021, 2027):
        print(line(str(year), play(sessions, first=str(year), last=str(year + 1))))
    for side in ("long", "short"):
        chosen = [t for t in play(sessions)[0] if t["side"] == side]
        print(f"{side}: {len(chosen)} Trades, {sum(t['pnl'] for t in chosen):+.0f} USD, R {sum(t['r'] for t in chosen) / len(chosen):+.3f}")
    for month in ("2026-07", "2026-08", "2026-09", "2026-10", "2026-11", "2026-12"):
        print(line(month, play(sessions, first=month, last=month + "-99")))
    recent = play(sessions, first="2026-11-19")
    print(line("Letzter Monat ab 19.11.2026", recent))
    for t in recent[0]:
        print("LM", t["day"], t["side"], t["qty"], round(t["entry"], 2), round(t["exit"], 2), t["exit_reason"], round(t["pnl"], 2))
    print("LM Sessions", [str(d) for d, _, _ in sessions if str(d) >= "2026-11-19"])
    claude.STOP_SHARE = 1.0
    print(line("ALT claude (ganzer Not-Stop)", play(sessions)))
    claude.STOP_SHARE = 0.5
    for label, trend in (("NEU claude", False), ("NEU claude-trend", True)):
        print(line(label, play(sessions, trend=trend)))
        for part, a, z in (("21-23", "0", "2024"), ("24-26", "2024", "9"), ("letzter Monat", "2026-11-19", "9"),
                           *((str(y), str(y), str(y + 1)) for y in range(2021, 2027))):
            print(line(f"  {label[4:]} {part}", play(sessions, first=a, last=z, trend=trend)))
        claude.SLIP *= 3
        print(line(f"  {label[4:]} 3 Ticks Slippage", play(sessions, trend=trend)))
        claude.SLIP /= 3
    normal = claude.SLIP
    for factor in (3, 6):
        claude.SLIP = normal * factor
        print(line(f"Slippage {factor} Ticks", play(sessions)))
    claude.SLIP = normal
    for mult in (10, 20):
        lookback, claude.LOOKBACK = claude.LOOKBACK, mult
        print(line(f"Rueckblick {mult} statt 14 Tage", play(sessions)))
        claude.LOOKBACK = lookback
    if "--yahoo" in sys.argv:
        import market
        now = int(time.time())
        recent = claude.session_days(market.download(now - market.MAX_AGE, now, now)["nq"])
        print(f"Yahoo: {len(recent)} Sessions {recent[0][0]} bis {recent[-1][0]}")
        result = play(recent)
        print(line("Yahoo-Futures", result))
        closes = claude.session_closes(market.download_hourly())
        print(f"Yahoo-Stunden: {len(closes)} Schlusskurse, letzter {max(closes)} {closes[max(closes)]:.2f}, "
              f"1-Minuten-Schluss {recent[-1][2][-1][4]:.2f}, Trend {claude.trend_side([closes[k] for k in sorted(closes)])}")
        print(line("Yahoo-Futures claude-trend", play(recent, trend=True, closes=closes)))
        for t in result[0]:
            print(t["day"], t["side"], t["qty"], round(t["entry"], 2), round(t["exit"], 2), t["exit_reason"], round(t["pnl"], 2))


if __name__ == "__main__":
    main()
