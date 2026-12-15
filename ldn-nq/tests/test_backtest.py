import sys
from datetime import date, timedelta
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import backtest  # noqa: E402
from test_engine import scenario  # noqa: E402


class BacktestTest(unittest.TestCase):
    def test_walk_forward_uses_only_earlier_weeks(self):
        nq, es = [], []
        day = date(2026, 11, 2)  # Monday
        while day <= date(2026, 11, 27):
            if day.weekday() < 5:
                a, b = scenario(day)
                nq += a
                es += b
            day += timedelta(days=1)
        sessions, trades, balances, funnel = backtest.backtest({"nq": nq, "es": es})
        self.assertEqual(len(sessions), 20)
        self.assertEqual(funnel["setups"], 20)
        self.assertEqual(len(trades["ohne-filter"]), 20)
        self.assertEqual(trades.get("vorwoche", []), [])        # never 5 samples in 4 sessions
        three = trades["3wochen"]
        self.assertTrue(three)
        self.assertEqual(min(t["day"] for t in three), "2026-11-16")  # week 3: 8 earlier samples, week 2 had only 4
        m = backtest.metrics(trades["ohne-filter"])
        self.assertEqual(m["exits"]["target"], 20)
        self.assertGreater(balances["ohne-filter"], backtest.START_BALANCE)
        report = backtest.render("Test", sessions, trades, balances, funnel, 1.0)
        self.assertIn("Walk-forward", report)


if __name__ == "__main__":
    unittest.main()
