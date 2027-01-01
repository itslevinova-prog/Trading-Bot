import json
import sys
import tempfile
from datetime import date, datetime, time as dtime, timedelta, timezone
from pathlib import Path
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import engine  # noqa: E402
from engine import (CONFIG, LONDON, find_setups, history_days, learn, pattern_key, run_session,  # noqa: E402
                    session_bounds, simulate)
import run  # noqa: E402
from report import render  # noqa: E402

DAY = date(2026, 12, 8)  # a Tuesday (GMT)


def ts(day, hh, mm):
    return int(datetime.combine(day, dtime(hh, mm), LONDON).timestamp())


def candle(t, o, c, v=100.0):
    """Up candles have only an upper wick, down candles only a lower one (no equal highs at turns)."""
    if c >= o:
        return (t, o, c + 0.5, o, c, v)
    return (t, o, o, c - 0.5, c, v)


def scenario(day=DAY, smt=True, sweep=None, after=None):
    """Swing high 21020.5 at 08:10, structure low 20989.5 at 08:20, sweep at 08:30, BOS at 08:32."""
    closes = {}
    t = ts(day, 7, 0)
    for k in range(60):
        closes[t + 60 * k] = 21001.0 if k % 2 else 21000.0
    t = ts(day, 8, 0)
    path = [21000 + 2 * k for k in range(11)]               # 08:00–08:10 up to 21020
    path += [21020 - 3 * k for k in range(1, 11)]           # 08:11–08:20 down to 20990
    path += [20990 + 3 * k for k in range(1, 10)]           # 08:21–08:29 up to 21017
    for k, close in enumerate(path):
        closes[t + 60 * k] = float(close)
    bars, prev = [], 21000.0
    for stamp in sorted(closes):
        minute = (stamp - ts(day, 8, 0)) // 60
        volume = 300.0 if 5 <= minute <= 15 else 100.0
        bars.append(candle(stamp, prev, closes[stamp], volume))
        prev = closes[stamp]
    bars.append(sweep or (ts(day, 8, 30), 21017.0, 21022.0, 21014.0, 21016.0, 200.0))
    tail = after or [(31, 21016, 21005), (32, 21005, 20985), (33, 20985, 20970), (34, 20970, 20940)]
    for minute, o, c in tail:
        bars.append(candle(ts(day, 8, 0) + 60 * minute, float(o), float(c)))
    base = bars[-1][4]
    for n, k in enumerate(range(bars[-1][0] + 60, ts(day, 12, 0), 60)):
        bars.append(candle(k, bars[-1][4], base + n % 2))   # flat until the end of the session
    es = []
    for bar in bars:
        high = 5000.0
        if bar[0] == ts(day, 8, 10):
            high = 5005.0
        if bar[0] == ts(day, 8, 30):
            high = 5003.0 if smt else 5007.0
        es.append((bar[0], 4999.0, high, 4998.0, 4999.0, 50.0))
    return bars, es


class SessionTest(unittest.TestCase):
    def test_london_session_handles_daylight_saving(self):
        winter = session_bounds(date(2026, 12, 8))
        summer = session_bounds(date(2026, 7, 7))
        self.assertEqual(datetime.fromtimestamp(winter[0], timezone.utc).hour, 8)
        self.assertEqual(datetime.fromtimestamp(summer[0], timezone.utc).hour, 7)
        self.assertEqual(winter[1] - winter[0], 4 * 3600)

    def test_history_days_are_tuesday_to_friday_of_previous_weeks(self):
        self.assertEqual(history_days(date(2026, 12, 14), 1),
                         [date(2026, 12, 8), date(2026, 12, 9), date(2026, 12, 10), date(2026, 12, 11)])
        self.assertEqual(len(history_days(date(2026, 12, 16), 3)), 12)
        self.assertEqual(history_days(date(2026, 12, 16), 3)[0], date(2026, 11, 24))


class SetupTest(unittest.TestCase):
    def test_sweep_smt_bos_gives_short_event(self):
        nq, es = scenario()
        events, notes = find_setups(nq, es, DAY)
        self.assertEqual(len(events), 1, notes)
        event = events[0]
        self.assertEqual(event["side"], "short")
        self.assertEqual(event["level"], 21020.5)
        self.assertEqual(event["extreme"], 21022.0)
        self.assertEqual(event["structure"], 20989.5)
        self.assertEqual(event["k"], 2)
        self.assertTrue(event["smt"])
        self.assertEqual(event["entry_ts"], ts(DAY, 8, 33))
        self.assertEqual(pattern_key(event), "short|BOS nach 0-2 Kerzen|Anlauf 3+")

    def test_no_smt_divergence_means_no_setup(self):
        nq, es = scenario(smt=False)
        events, notes = find_setups(nq, es, DAY)
        self.assertEqual(events, [])
        self.assertTrue(any("keine SMT-Divergenz" in n["text"] for n in notes))

    def test_missing_es_data_means_no_setup(self):
        nq, _ = scenario()
        events, notes = find_setups(nq, [], DAY)
        self.assertEqual(events, [])
        self.assertTrue(any("ES-Daten fehlen" in n["text"] for n in notes))

    def test_breakout_is_not_a_sweep(self):
        nq, es = scenario(sweep=(ts(DAY, 8, 30), 21017.0, 21024.0, 21016.0, 21023.0, 200.0),
                          after=[(31, 21023, 21026), (32, 21026, 21000), (33, 21000, 20980)])
        events, notes = find_setups(nq, es, DAY)
        self.assertEqual([e for e in events if e["side"] == "short"], [])
        self.assertTrue(any("Ausbruch statt Sweep" in n["text"] for n in notes))

    def test_only_completed_candles_are_used(self):
        nq, es = scenario()
        self.assertEqual(find_setups(nq, es, DAY, upto=ts(DAY, 8, 33))[0], [])   # entry candle still running
        self.assertEqual(len(find_setups(nq, es, DAY, upto=ts(DAY, 8, 34))[0]), 1)
        _, notes = find_setups(nq, es, DAY, upto=ts(DAY, 8, 31))
        self.assertTrue(any("SMT-Divergenz mit ES bestätigt" in n["text"] for n in notes))

    def test_future_candles_do_not_change_earlier_decisions(self):
        nq, es = scenario()
        early = find_setups(nq, es, DAY, upto=ts(DAY, 8, 34))[0][0]
        late = find_setups(nq, es, DAY)[0][0]
        for key in ("side", "level", "extreme", "structure", "bos_ts", "entry_ts", "entry_open"):
            self.assertEqual(early[key], late[key])


class TradeTest(unittest.TestCase):
    def event(self, **kw):
        nq, es = scenario(**kw)
        return find_setups(nq, es, DAY)[0][0]

    def test_one_to_one_target_with_costs(self):
        trade = simulate(self.event(), CONFIG, session_bounds(DAY)[1])
        self.assertEqual(trade["entry"], 20984.75)          # open minus 1 tick slippage
        self.assertEqual(trade["stop_initial"], 21022.5)    # sweep high plus 2 ticks
        self.assertAlmostEqual(trade["target"], 20984.75 - 37.75)
        self.assertEqual(trade["exit_reason"], "target")

    def test_break_even_moves_stop_into_profit(self):
        event = self.event(after=[(31, 21016, 21005), (32, 21005, 20985), (33, 20985, 20960), (34, 20960, 20990)])
        trade = simulate(event, CONFIG, session_bounds(DAY)[1])
        self.assertTrue(trade["be_active"])
        self.assertAlmostEqual(trade["be_stop"], 20984.75 - 0.05 * 37.75)
        self.assertEqual(trade["exit_reason"], "breakeven")
        self.assertLess(trade["exit"], trade["entry"])  # short: exit below entry = profit

    def test_stop_before_target_in_same_candle(self):
        event = self.event(after=[(31, 21016, 21005), (32, 21005, 20985), (33, 20985, 20985)])
        bars = event["bars"]
        i = event["entry_idx"]
        bars[i] = (bars[i][0], 20985.0, 21030.0, 20900.0, 20985.0, 100.0)
        trade = simulate(event, CONFIG, session_bounds(DAY)[1])
        self.assertEqual(trade["exit_reason"], "stop")

    def test_stop_too_wide_is_skipped(self):
        event = self.event(sweep=(ts(DAY, 8, 30), 21017.0, 21100.0, 21014.0, 21016.0, 200.0))
        self.assertIn("skip", simulate(event, CONFIG, session_bounds(DAY)[1]))

    def test_session_end_closes_position(self):
        event = self.event(after=[(31, 21016, 21005), (32, 21005, 20985), (33, 20985, 20980)])
        trade = simulate(event, CONFIG, session_bounds(DAY)[1])
        self.assertEqual(trade["exit_reason"], "session_end")
        self.assertEqual(trade["exit_ts"], session_bounds(DAY)[1])


class LearningTest(unittest.TestCase):
    def history(self, days):
        nq, es = [], []
        for day in days:
            a, b = scenario(day)
            nq += a
            es += b
        return nq, es

    def test_reliability_filter(self):
        today = date(2026, 12, 14)
        one = history_days(today, 1)
        nq, es = self.history(one)
        stats = learn(nq, es, one)
        key = "short|BOS nach 0-2 Kerzen|Anlauf 3+"
        self.assertEqual(stats[key]["n"], 4)
        self.assertEqual(stats[key]["target"], 4)
        self.assertFalse(stats[key]["eligible"])                 # 4 < 5 samples
        self.assertEqual(len(stats[key]["examples"]), 4)
        three = history_days(today, 3)
        nq3, es3 = self.history(three)
        self.assertTrue(learn(nq3, es3, three)[key]["eligible"])

        tq, te = scenario(today)
        events, _ = find_setups(tq, te, today)
        end = session_bounds(today)[1]
        trades, decisions = run_session(events, stats, True, 10_000.0, CONFIG, end)
        self.assertEqual(trades, [])
        self.assertIn("nicht zuverlässig", decisions[0]["reason"])
        trades, _ = run_session(events, stats, False, 10_000.0, CONFIG, end)
        self.assertEqual(len(trades), 1)
        trade = trades[0]
        self.assertEqual(trade["qty"], 1)                        # 100 USD risk / (37.75 * 2 + 1.5)
        self.assertAlmostEqual(trade["pnl"], 37.75 * 2 - 1.5)
        self.assertIn("SMT", trade["reason"])

    def test_kill_switch_blocks_new_entries(self):
        tq, te = scenario()
        events, _ = find_setups(tq, te, DAY)
        trades, decisions = run_session(events, {}, False, 10_000.0, CONFIG, session_bounds(DAY)[1], kill=True)
        self.assertEqual(trades, [])
        self.assertIn("Not-Aus", decisions[0]["reason"])

    def test_one_position_at_a_time(self):
        tq, te = scenario()
        events, _ = find_setups(tq, te, DAY)
        twin = dict(events[0], entry_ts=events[0]["entry_ts"] + 60)
        trades, decisions = run_session([events[0], twin], {}, False, 10_000.0, CONFIG, session_bounds(DAY)[1])
        self.assertEqual(len(trades), 1)
        self.assertIn("bereits eine Position", decisions[1]["reason"])


class StateTest(unittest.TestCase):
    def test_freeze_and_report(self):
        state = run.new_state()
        nq, es = scenario()
        end = session_bounds(DAY)[1]
        result = engine.evaluate_day(nq, es, DAY, {}, end, state["balances"], final=True)
        state["today"] = {"day": str(DAY), "final": False, "stats": {}, "history_days": [], "result": result}
        run.freeze(state)
        self.assertTrue(state["today"]["final"])
        self.assertGreater(state["balances"]["ohne-filter"], engine.START_BALANCE)
        self.assertEqual(state["balances"]["vorwoche"], engine.START_BALANCE)
        text = render(state)
        self.assertIn("London-Session NQ", text)
        self.assertIn("Ziel 1:1 erreicht", text)

    def test_day_without_market_data_does_not_block_the_next_session(self):
        state = run.new_state()
        missing, following = date(2026, 12, 24), date(2026, 12, 28)
        state["today"] = {"day": str(missing), "final": False, "stats": {}, "history_days": [], "result": None}
        gap = session_bounds(missing)
        nq, es = scenario(following)

        def download(start, end, now):
            if gap[0] <= end <= gap[1]:
                raise run.MarketDataError("no NQ one-minute data")
            return {"nq": nq, "es": es}

        with mock.patch.object(run.market, "download", side_effect=download):
            run.check(state, session_bounds(date(2026, 12, 27))[1])   # Sunday: keep the day for another try
            self.assertEqual(state["today"]["day"], str(missing))
            run.check(state, session_bounds(following)[1] + run.SETTLE)
        self.assertEqual(state["today"]["day"], str(following))
        self.assertTrue(state["today"]["final"])
        self.assertEqual([day["day"] for day in state["days"]], [str(following)])

    def test_retired_variants_do_not_trade_but_stay_in_the_report(self):
        nq, es = scenario()
        state = run.new_state()
        result = engine.evaluate_day(nq, es, DAY, {}, session_bounds(DAY)[1], state["balances"], final=True)
        self.assertEqual(set(result["variants"]), {"ohne-filter", "strenger"})
        with mock.patch.object(run.market, "download", return_value={"nq": [], "es": []}), \
                mock.patch.object(run.market, "download_hourly") as hourly:
            run.check_claude(state, session_bounds(DAY)[1])
        hourly.assert_not_called()          # only the retired variants need the long trend
        text = render(state)
        active, off = text.split("Stillgelegt seit 22.12.2026")
        self.assertIn("**Claude Regel Bot**", active)
        self.assertNotIn("| vorwoche |", active)
        for name in ("vorwoche", "3wochen", "Claude Regel Bot Trend", "Claude Regel Bot Nacht"):
            self.assertIn(f"- {name}:", off)


class KeepTradesTest(unittest.TestCase):
    """A finished trade must survive a later pass without ES candles (bug of 30.12.2026)."""

    def setUp(self):
        self.nq, self.es = scenario()
        self.start, self.end = session_bounds(DAY)
        self.with_es = True
        patch = mock.patch.object(run.market, "download", side_effect=self.download)
        patch.start()
        self.addCleanup(patch.stop)

    def download(self, start, end, now):
        cut = lambda bars: [bar for bar in bars if start <= bar[0] < end and bar[0] + 60 <= now]
        return {"nq": cut(self.nq), "es": cut(self.es) if self.with_es else []}

    def trades(self, state):
        return state["today"]["result"]["variants"]["ohne-filter"]["trades"]

    def test_day_waits_for_es_and_keeps_the_trade(self):
        state = run.new_state()
        run.check(state, ts(DAY, 9, 0))
        before = self.trades(state)
        self.assertEqual(before[0]["exit_reason"], "target")
        self.with_es = False
        run.check(state, self.end + run.SETTLE)
        self.assertFalse(state["today"]["final"])
        self.assertFalse(run.done_for_today(state, self.end + run.SETTLE))
        self.assertEqual(self.trades(state), before)
        render(state)
        self.with_es = True
        run.check(state, self.end + run.SETTLE + 300)
        self.assertTrue(state["today"]["final"])
        self.assertEqual([t["pnl"] for t in state["closed"]], [before[0]["pnl"]])

    def test_next_session_books_the_trade_if_es_never_returns(self):
        state = run.new_state()
        run.check(state, ts(DAY, 9, 0))
        pnl = self.trades(state)[0]["pnl"]
        self.with_es = False
        run.check(state, self.end + run.SETTLE)
        run.check(state, session_bounds(DAY + timedelta(days=1))[0] - 3600)
        self.assertTrue(state["today"]["final"])
        self.assertEqual([t["pnl"] for t in state["closed"]], [pnl])
        self.assertAlmostEqual(state["balances"]["ohne-filter"], engine.START_BALANCE + pnl)

    def test_open_trade_runs_on_with_nq_only(self):
        state = run.new_state()
        run.check(state, ts(DAY, 8, 34))
        self.assertEqual(self.trades(state)[0]["status"], "offen")
        self.with_es = False
        run.check(state, ts(DAY, 9, 0))
        self.assertEqual(self.trades(state)[0]["exit_reason"], "target")

    def test_losing_trade_is_kept_too(self):
        self.nq, self.es = scenario(after=[(31, 21016, 21005), (32, 21005, 20985), (33, 20985, 20985), (34, 20985, 21040)])
        state = run.new_state()
        run.check(state, ts(DAY, 9, 0))
        self.assertEqual(self.trades(state)[0]["exit_reason"], "stop")
        self.with_es = False
        run.check(state, self.end + run.SETTLE)
        self.assertLess(self.trades(state)[0]["pnl"], 0)

    def test_many_passes_equal_one_calculation(self):
        state = run.new_state()
        for now in range(self.start, self.end + run.SETTLE + 1, 300):
            run.check(state, now)
        once = engine.evaluate_day(self.nq, self.es, DAY, {}, self.end, run.new_state()["balances"], final=True)
        drop = lambda t: {k: v for k, v in t.items() if k not in ("variant", "day", "mark")}
        self.assertEqual([drop(t) for t in state["closed"]],
                         [drop(t) for t in once["variants"]["ohne-filter"]["trades"]])

    def test_correction_is_booked_exactly_once(self):
        state = run.new_state()
        run.check(state, ts(DAY, 9, 0))
        trade = self.trades(state)[0] | {"variant": "ohne-filter", "day": str(DAY), "correction": "Nachgetragen: Test"}
        state = run.new_state()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corrections.json"
            run.apply_corrections(state, path)          # no file: nothing to do
            path.write_text(json.dumps([{"trade": trade}]), encoding="utf-8")
            run.apply_corrections(state, path)
            self.assertEqual(state["closed"], [])       # only into a state that already froze the day
            state["days"] = [{"day": str(DAY), "events": 0, "variants": {"ohne-filter": {"trades": 0, "pnl": 0}}}]
            run.apply_corrections(state, path)
            run.apply_corrections(state, path)
        self.assertEqual(len(state["closed"]), 1)
        self.assertAlmostEqual(state["balances"]["ohne-filter"], engine.START_BALANCE + trade["pnl"])
        self.assertEqual(state["days"][0]["variants"]["ohne-filter"], {"trades": 1, "pnl": trade["pnl"]})
        self.assertIn("Nachgetragen", render(state))


class AvoidTest(unittest.TestCase):
    """H-056: the variant "strenger" skips the first hour, Fridays and tight stops."""

    def reason(self, day, hour, minute=0, risk=30.0):
        ts = int(engine.datetime(*day, hour, minute, tzinfo=engine.LONDON).timestamp())
        return engine.avoid_reason({"entry_ts": ts}, {"risk_points": risk})

    def test_rules(self):
        self.assertIsNone(self.reason((2026, 12, 15), 9))
        self.assertIn("Erste Stunde", self.reason((2026, 12, 15), 8, 59))
        self.assertIn("Freitag", self.reason((2026, 12, 18), 10))
        self.assertIn("Stop-Abstand", self.reason((2026, 12, 15), 10, risk=19.99))


if __name__ == "__main__":
    unittest.main()
