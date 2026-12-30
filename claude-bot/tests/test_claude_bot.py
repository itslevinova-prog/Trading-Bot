import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import book  # noqa: E402
import feeds  # noqa: E402
import report  # noqa: E402
import run  # noqa: E402

NOW = 1_798_700_000
TODAY = str(run.day_of(NOW))
PRICES = {"BTC": 50_000.0, "ETH": 1_500.0, "SOL": 60.0, "QQQ": 670.0, "GLD": 350.0}


def snap(now=NOW, tradable=tuple(PRICES), **changes):
    return {"time": now, "prices": PRICES | changes, "tradable": list(tradable)}


class Bot(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir, self.state = Path(folder.name), run.new_state(NOW)

    def decide(self, weights, day=TODAY, reason="Test"):
        (self.dir / f"{day}.json").write_text(json.dumps({"weights": weights, "reason": reason}))

    def test_limits(self):
        for bad in ({"BTC": 0.6}, {"BTC": 0.5, "ETH": 0.5, "SOL": -0.1}, {"DOGE": 0.1}, {"BTC": True}, {"BTC": float("nan")}, []):
            with self.assertRaises(ValueError):
                book.check(bad)
        self.assertEqual(book.check({"BTC": -0.5})["ETH"], 0.0)

    def test_fill_uses_price_of_the_run_and_only_once(self):
        self.decide({"BTC": -0.4})
        run.step(self.state, snap(), self.dir)
        run.step(self.state, snap(NOW + 60, BTC=45_000.0), self.dir)
        self.assertEqual(len(self.state["account"]["trades"]), 1)
        self.assertEqual(self.state["account"]["trades"][0]["price"], 50_000)
        self.assertAlmostEqual(book.equity(self.state["account"]), 25_000 - 10 + 1_000, delta=0.1)

    def test_closed_market_waits(self):
        self.decide({"QQQ": 0.5, "BTC": 0.2})
        run.step(self.state, snap(tradable=("BTC", "ETH", "SOL")), self.dir)
        self.assertEqual([t["asset"] for t in self.state["account"]["trades"]], ["BTC"])
        run.step(self.state, snap(NOW + 3600, QQQ=680.0), self.dir)
        self.assertEqual(self.state["account"]["trades"][-1]["price"], 680)
        self.assertIsNone(self.state["open"])

    def test_old_and_invalid_decisions_do_nothing(self):
        self.decide({"BTC": 0.5}, day="2026-01-01")
        run.step(self.state, snap(), self.dir)
        self.assertEqual(self.state["log"], [])
        self.decide({"BTC": 5})
        run.step(self.state, snap(), self.dir)
        self.assertEqual(self.state["account"]["trades"], [])
        self.assertTrue(self.state["log"][0]["problem"])
        self.assertIn("ungültig", report.render({"frei": self.state}))

    def test_close_everything(self):
        self.decide({"BTC": 0.5}, day=str(run.day_of(NOW - 86_400)))
        run.step(self.state, snap(), self.dir)
        self.decide({})
        run.step(self.state, snap(NOW + 60), self.dir)
        self.assertEqual(self.state["account"]["units"], {})
        self.assertAlmostEqual(book.equity(self.state["account"]), 25_000 - 25, delta=0.1)
        self.assertIn("alles in Cash", report.render({"frei": self.state}))

    def test_eighteen_votes(self):
        up = feeds.votes([100.0 + i for i in range(300)])
        self.assertEqual((len(up), set(up.values())), (18, {1}))
        self.assertEqual(set(feeds.votes([500.0 - i for i in range(300)]).values()), {-1})

    def test_agents_have_separate_accounts(self):
        original, feeds.snapshot = feeds.snapshot, lambda now: snap(now)
        self.addCleanup(setattr, feeds, "snapshot", original)
        for name, weight in (("frei", 0.3), ("regeln", -0.2)):
            (self.dir / name).mkdir()
            (self.dir / name / f"{TODAY}.json").write_text(json.dumps({"weights": {"BTC": weight}, "reason": name}))
        state = run.run(self.dir / "state", self.dir, NOW)
        self.assertGreater(state["agents"]["frei"]["account"]["units"]["BTC"], 0)
        self.assertLess(state["agents"]["regeln"]["account"]["units"]["BTC"], 0)
        self.assertIn("Claude 18 Regeln", (self.dir / "state" / "REPORT.md").read_text())

    def test_reason_is_reported(self):
        self.decide({"GLD": 0.3}, reason="Gold fällt")
        run.step(self.state, snap(), self.dir)
        self.assertIn("Gold fällt", report.render({"frei": self.state}))


if __name__ == "__main__":
    unittest.main()
