import random
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import engine  # noqa: E402
from features import FEATURES, features  # noqa: E402
from test_engine import DAY, scenario  # noqa: E402


class FeatureTest(unittest.TestCase):
    def test_features_ignore_candles_after_the_entry_decision(self):
        nq, es = scenario()
        start = engine.session_bounds(DAY)[0]
        event = engine.find_setups(nq, es, DAY)[0][0]
        base = features(event, start, False)
        self.assertEqual(list(base), FEATURES)
        changed = dict(event, bars=[b if b[0] < event["entry_ts"] else (b[0], 1.0, 99999.0, 0.5, 2.0, 1e9)
                                    for b in event["bars"]])
        self.assertEqual(features(changed, start, False), base)
        self.assertEqual(base["side"], -1)
        self.assertEqual(base["smt"], 1)
        self.assertGreater(base["smt_gap_bp"], 0)


class WalkForwardTest(unittest.TestCase):
    def test_model_never_sees_the_test_year(self):
        import ml
        rng = random.Random(1)
        rows = []
        for year in ("2021", "2022", "2023", "2024"):
            for i in range(120):
                x = [rng.random() for _ in FEATURES]
                target = int(x[0] > 0.5)
                rows.append({"day": f"{year}-03-{i % 28 + 1:02d}", "x": x, "r": 0.9 if target else -1.0,
                             "target": target, "exit": "target" if target else "stop", "session_us": i % 2, "smt": 1})
        years, results = ml.walk_forward(rows)
        self.assertEqual(years, ["2023", "2024"])
        best = [r for y in years for r in results["KI Gradient Boosting, beste 30%"][y]]
        self.assertTrue(best)
        self.assertGreater(sum(r["target"] for r in best) / len(best), 0.9)   # learnable signal is found
        self.assertNotIn("2021", results["KI Gradient Boosting, beste 30%"])
        report = ml.render(rows, years, results)
        self.assertIn("Zufall gleich gut oder besser", report)


if __name__ == "__main__":
    unittest.main()
