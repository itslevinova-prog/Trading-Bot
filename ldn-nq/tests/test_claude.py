from datetime import date, timedelta
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import claude  # noqa: E402
import engine  # noqa: E402


def session(day, path):
    """390 one-minute bars; path(minute) is the close, each bar opens at the previous close."""
    start, _ = engine.session_bounds(day, claude.CFG)
    bars, last = [], path(0)
    for m in range(390):
        close = path(m)
        bars.append((start + m * 60, last, max(last, close) + 0.25, min(last, close) - 0.25, close, 100.0))
        last = close
    return bars


def calm(sign):
    return lambda m: 20_000 + sign * 100 * m / 389


def weekdays(count, first=date(2026, 11, 30)):
    found, day = [], first
    while len(found) < count:
        if day.weekday() < 5:
            found.append(day)
        day += timedelta(days=1)
    return found


class ClaudeTest(unittest.TestCase):
    def setUp(self):
        self.days = weekdays(15)
        self.past = [bar for i, day in enumerate(self.days[:14]) for bar in session(day, calm(1 if i % 2 else -1))]

    def play(self, path, **options):
        book = claude.new_book(self.days[14])
        claude.update(book, self.past + session(self.days[14], path), **options)
        return book

    def test_strong_trend_is_followed_until_the_close(self):
        book = self.play(lambda m: 20_000 + m)
        self.assertEqual(len(book["closed"]), 1)
        trade = book["closed"][0]
        self.assertEqual((trade["side"], trade["exit_reason"]), ("long", "session_end"))
        start = engine.session_bounds(self.days[14], claude.CFG)[0]
        self.assertGreaterEqual(trade["entry_ts"], start + 30 * 60)     # never before the first half hour is complete
        self.assertEqual((trade["entry_ts"] - start) % 1800, 0)
        self.assertEqual(trade["qty"], 1)                                # 100 points = 201.5 USD risk, 1 % = 250 USD
        self.assertAlmostEqual(trade["pnl"], (trade["exit"] - trade["entry"]) * 2 - 1.5)
        self.assertAlmostEqual(book["balance"], 25_000 + trade["pnl"])

    def test_normal_day_has_no_trade_and_is_processed_once(self):
        book = self.play(lambda m: 20_000 + 20 * m / 389)
        self.assertEqual((book["closed"], book["sessions"]), ([], 1))
        bars = self.past + session(self.days[14], lambda m: 20_000 + 20 * m / 389)
        self.assertEqual(claude.update(book, bars), [])

    def test_safety_stop_limits_the_loss(self):
        trade = self.play(lambda m: 20_000 - m if m < 35 else 20_000 - 35 + 10 * (m - 35))["closed"][0]
        self.assertEqual((trade["side"], trade["exit_reason"]), ("short", "stop"))
        self.assertAlmostEqual(trade["r"], -claude.STOP_SHARE, delta=0.15)

    def test_future_bars_do_not_change_the_entry(self):
        up = self.play(lambda m: 20_000 + m)["closed"][0]
        turn = self.play(lambda m: 20_000 + m if m < 200 else 20_400 - m)["closed"][0]
        self.assertEqual((up["entry"], up["entry_ts"]), (turn["entry"], turn["entry_ts"]))

    def test_kill_switch_short_history_and_large_risk_mean_no_trade(self):
        self.assertEqual(self.play(lambda m: 20_000 + m, kill=True)["closed"], [])
        self.assertEqual(claude.trade_session(0, session(self.days[14], calm(1)), [], 25_000), [])
        self.assertEqual(claude.contracts(25_000, 400), 0)               # 801.50 USD > 3 % of 25'000 USD
        self.assertEqual(claude.contracts(25_000, 300), 1)

    def test_trend_variant_trades_only_with_the_trend_and_waits_for_enough_closes(self):
        up = lambda m: 20_000 + m  # noqa: E731
        days = [str(self.days[0] - timedelta(days=k)) for k in range(1, 51)]
        rising = {day: 20_000 - k for k, day in enumerate(days)}
        falling = {day: 20_000 + k for k, day in enumerate(days)}
        self.assertEqual(self.play(up, closes=rising)["closed"][0]["side"], "long")
        self.assertEqual(self.play(up, closes=falling)["closed"], [])
        few = self.play(up, closes=dict(list(rising.items())[:49]))
        self.assertEqual((few["closed"], few["last_day"]), ([], None))   # stays pending
        future = rising | {str(self.days[14]): 1.0}                       # today's close must not be used
        self.assertEqual(len(self.play(up, closes=future)["closed"]), 1)

    def test_hourly_closes_use_the_last_hour_of_full_sessions(self):
        start, end = engine.session_bounds(self.days[0], claude.CFG)
        hourly = [(end - 3600, 1, 1, 1, 123.0, 0), (end - 7200, 1, 1, 1, 5.0, 0), (end, 1, 1, 1, 9.0, 0)]
        self.assertEqual(claude.session_closes(hourly), {str(self.days[0]): 123.0})

    def test_night_position_above_the_long_average(self):
        self.days = weekdays(15, date(2026, 10, 5))  # no futures roll in this window
        self.past = [bar for i, day in enumerate(self.days[:14]) for bar in session(day, calm(1 if i % 2 else -1))]
        calm_day = lambda m: 20_300 + 20 * m / 389  # noqa: E731
        days = [str(self.days[13] - timedelta(days=k)) for k in range(0, 205)]
        rising = {day: 20_000 - k for k, day in enumerate(days)}
        falling = {day: 20_000 + k for k, day in enumerate(days)}
        book = self.play(calm_day, closes=rising, night=True)
        trade = book["closed"][0]
        self.assertEqual((trade["side"], trade["exit_reason"]), ("long", "night_end"))
        self.assertAlmostEqual(trade["entry"], self.past[-1][4] + claude.SLIP)
        self.assertAlmostEqual(trade["exit"], 20_300 - claude.SLIP)
        self.assertLess(trade["entry_ts"], trade["exit_ts"])
        self.assertAlmostEqual(book["balance"], 25_000 + sum(t["pnl"] for t in book["closed"]))
        self.assertFalse([t for t in self.play(calm_day, closes=falling, night=True)["closed"] if t["exit_reason"] == "night_end"])
        self.assertEqual(self.play(calm_day, closes=rising, night=True, kill=True)["closed"], [])
        few = dict(list(rising.items())[:199])
        self.assertIsNone(self.play(calm_day, closes=few, night=True)["last_day"])  # stays pending

    def test_no_night_position_around_the_futures_roll(self):
        self.assertTrue(claude.is_roll(date(2026, 12, 18)))   # third Friday
        self.assertTrue(claude.is_roll(date(2026, 12, 14)))   # the free data switched on this Monday
        self.assertTrue(claude.is_roll(date(2026, 12, 22)))
        self.assertFalse(claude.is_roll(date(2026, 12, 23)))
        self.assertFalse(claude.is_roll(date(2026, 11, 20)))

    def test_half_day_is_skipped(self):
        half = session(self.days[14], lambda m: 20_000 + m)[:210]
        self.assertEqual(claude.update(claude.new_book(self.days[14]), self.past + half), [])

    def test_old_state_gets_the_book_and_report_shows_it(self):
        import json
        import tempfile
        import run
        state = run.new_state()
        del state["claude"]
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / run.STATE_FILE).write_text(json.dumps(state))
            loaded = run.load(Path(folder))
        self.assertEqual(loaded["claude"]["balance"], 25_000)
        loaded["claude"] = self.play(lambda m: 20_000 + m)
        text = run.render(loaded)
        self.assertIn("**Claude Regel Bot**", text)
        self.assertIn("US-Börsenschluss", text)


if __name__ == "__main__":
    unittest.main()
