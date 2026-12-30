from pathlib import Path
import sys
import unittest

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import book  # noqa: E402
import feeds  # noqa: E402
import report  # noqa: E402
import rules  # noqa: E402
import run  # noqa: E402

FIRST = 1_700_006_400 // 86_400 * 86_400      # midnight UTC


def hours(n=6000, drift=0.0, seed=1):
    step = np.random.default_rng(seed).normal(drift, 0.004, n)
    close = pd.Series(50_000 * np.exp(np.cumsum(step)), [FIRST + i * rules.HOUR for i in range(n)])
    return pd.DataFrame({"open": close.shift(1).fillna(50_000), "close": close})


def sessions(n=320, drift=0.001):
    index = pd.bdate_range("2025-01-01", periods=n)
    close = pd.Series(400 * np.exp(np.cumsum(np.random.default_rng(2).normal(drift, 0.008, n))), index)
    return pd.DataFrame({"raw": close, "adjusted": close, "dividend": 0.0})


class Rules(unittest.TestCase):
    def test_no_look_ahead(self):
        close = hours().close
        whole, part = rules.btc_targets(close), rules.btc_targets(close.iloc[:5500])
        pd.testing.assert_frame_equal(whole.loc[part.index], part)

    def test_direction_limits_and_schedule(self):
        up, down = rules.btc_targets(hours(drift=0.001).close), rules.btc_targets(hours(drift=-0.001).close)
        self.assertGreater(up.weight.iloc[-1], 0)
        self.assertLess(down.weight.iloc[-1], 0)
        self.assertLessEqual(up.weight.abs().max(), 1)
        self.assertEqual({(t // rules.HOUR) % 24 for t in up.index}, {0, 8, 16})

    def test_nasdaq_is_never_short(self):
        falling = rules.qqq_targets(sessions(drift=-0.004).adjusted)
        self.assertGreaterEqual(falling.weight.min(), 0)
        self.assertEqual(falling.weight.iloc[-1], 0)
        self.assertLessEqual(rules.qqq_targets(sessions(drift=0.002).adjusted).weight.max(), rules.QQQ_MAX)


class Book(unittest.TestCase):
    def test_short_earns_when_price_falls_and_costs_are_charged(self):
        a = book.new_account()
        book.rebalance(a, "BTC", 1000, 100.0, -1.0, "x")
        self.assertAlmostEqual(book.equity(a), book.START - 12.5)
        book.mark(a, "BTC", 90.0)
        self.assertAlmostEqual(book.equity(a), book.START - 12.5 + 1250)
        self.assertAlmostEqual(a["result"]["BTC"], book.equity(a) - book.START)

    def test_no_trade_without_new_target(self):
        a = book.new_account()
        self.assertTrue(book.rebalance(a, "QQQ", 1, 100.0, 0.5, ""))
        self.assertFalse(book.rebalance(a, "QQQ", 2, 120.0, 0.5, ""))
        self.assertEqual(len(a["trades"]), 1)

    def test_carry_is_not_charged_twice(self):
        a = book.new_account()
        book.rebalance(a, "BTC", 0, 100.0, 1.0, "")
        before = a["cash"]
        book.carry(a, "BTC", 86_400)
        book.carry(a, "BTC", 86_400)
        self.assertAlmostEqual(before - a["cash"], 12_500 * book.CARRY / 365, places=6)

    def test_dividend(self):
        a = book.new_account()
        book.rebalance(a, "QQQ", 0, 100.0, 1.0, "")
        before = book.equity(a)
        book.dividend(a, "QQQ", 0.01)
        self.assertAlmostEqual(book.equity(a) - before, 125)


class Run(unittest.TestCase):
    def play(self, stops, kill=False):
        bars, state = hours(drift=-0.0005), None
        for n in stops:
            now = int(bars.index[n]) + 300
            state = state or run.new_state(now)
            run.btc_step(state, bars.iloc[:n + 1], now, kill)
        return state

    def test_late_runs_give_the_same_trades(self):
        often, rare = self.play(range(5500, 5900)), self.play([5500, 5899])
        self.assertGreater(len(often["account"]["trades"]), 0)
        keys = ("ts", "price", "from", "to")
        self.assertEqual([[t[k] for k in keys] for t in often["account"]["trades"]], [[t[k] for k in keys] for t in rare["account"]["trades"]])

    def test_first_run_does_not_trade_the_past(self):
        state = self.play([5500])
        self.assertEqual(state["account"]["trades"], [])

    def test_fill_is_two_bars_after_the_decision_bar(self):
        for trade in self.play([5500, 5899])["account"]["trades"]:
            self.assertIn(trade["ts"] // rules.HOUR % 24, (2, 10, 18))

    def test_stop_file_blocks_new_positions(self):
        self.assertEqual(self.play([5500, 5899], kill=True)["account"]["trades"], [])
        self.assertEqual(run.limited(0.5, 0.9, True), 0.5)
        self.assertEqual(run.limited(-0.5, 0.9, True), 0.0)
        self.assertEqual(run.limited(-0.5, -0.2, True), -0.2)

    def test_nasdaq_fills_one_session_later(self):
        days, now = sessions(drift=0.002), 0
        state = run.new_state(now)
        run.qqq_step(state, days.iloc[:300], now)
        self.assertEqual(state["account"]["trades"], [])
        run.qqq_step(state, days.iloc[:301], now)
        trade = state["account"]["trades"][0]
        self.assertEqual(trade["price"], float(days.raw.iloc[300]))
        self.assertEqual(trade["to"], float(rules.qqq_targets(days.adjusted).weight.iloc[299 - 199]))

    def test_report(self):
        state = self.play([5500, 5899])
        state["last_check"] = state["since"]
        text = report.render(state)
        self.assertIn("Claude Trend Bot", text)
        self.assertIn("von 18 Trendregeln", text)


class Feeds(unittest.TestCase):
    def test_gaps(self):
        bars = hours(1000)
        now = int(bars.index[-1]) + 60
        self.assertEqual(len(feeds.clean(bars.drop(bars.index[500]), now)), 1000)
        with self.assertRaises(feeds.FeedError):
            feeds.clean(bars.drop(bars.index[400:500]), now)
        with self.assertRaises(feeds.FeedError):
            feeds.clean(bars, now + 3 * rules.HOUR)


if __name__ == "__main__":
    unittest.main()
