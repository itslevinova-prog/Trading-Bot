from datetime import date
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import engine  # noqa: E402
import run  # noqa: E402

DAY = date(2026, 12, 29)
START, END = run.session.session_bounds(DAY)
STEPS = {str(i): "geprüft" for i in range(1, 21)}
SHORT = {"side": "short", "sweep": 115.0, "es_level": 60.0, "trigger": 100.0, "why": "Test"}
RUNUP = [110, 119, 112]     # sweeps 115, comes back; the stop is 119.5


def bars(closes, start=START):
    out, before = [], closes[0]
    for i, close in enumerate(closes):
        out.append((start + i * 60, before, max(before, close), min(before, close), close, 1.0))
        before = close
    return out


def spx(n=240, high=50.0):
    return bars([high] * n)


class Engine(unittest.TestCase):
    def test_all_twenty_steps_are_mandatory(self):
        self.assertEqual(len(engine.check({"steps": STEPS, "orders": [SHORT]})), 1)
        for i in ("1", "11", "20"):
            with self.assertRaises(ValueError):
                engine.check({"steps": {k: v for k, v in STEPS.items() if k != i}, "orders": [SHORT]})
        with self.assertRaises(ValueError):
            engine.check({"steps": STEPS, "orders": [SHORT | {"trigger": 130}]})
        self.assertEqual(engine.check({"steps": STEPS, "orders": []}), [])

    def test_target_is_one_to_one(self):
        trade, = engine.play([SHORT], bars(RUNUP + [99, 98, 90, 70, 70]), spx(), START - 60, END, 25_000)
        self.assertEqual(trade["reason"], "Ziel 1:1")
        self.assertAlmostEqual(trade["entry"] - trade["exit"], trade["risk"])
        self.assertGreater(trade["net"], 0)
        self.assertLessEqual(trade["risk"] * 2 * trade["size"], 250)

    def test_stop_and_break_even(self):
        stopped, = engine.play([SHORT], bars(RUNUP + [99, 105, 125, 125]), spx(), START - 60, END, 25_000)
        self.assertEqual(stopped["reason"], "Stop")
        saved, = engine.play([SHORT], bars(RUNUP + [99, 98, 86, 99, 99]), spx(), START - 60, END, 25_000)
        self.assertEqual(saved["reason"], "Break-Even")

    def test_nothing_before_the_plan_was_stored(self):
        self.assertEqual(engine.play([SHORT], bars(RUNUP + [99, 98, 110, 110, 110]), spx(), START + 120, END, 25_000), [])

    def test_open_trade_ends_with_the_session(self):
        trade, = engine.play([SHORT], bars(RUNUP + [99, 98, 97, 96]), spx(), START - 60, END, 25_000)
        self.assertEqual(trade["reason"], "Sessionende")

    def test_no_entry_without_sweep_or_divergence(self):
        self.assertEqual(engine.play([SHORT], bars([110, 99, 90, 80]), spx(), START - 60, END, 25_000), [])
        both, = engine.play([SHORT], bars(RUNUP + [99, 90, 80]), spx(high=61.0), START - 60, END, 25_000)
        self.assertIn("S&P 500 nahm", both["skip"])
        blind, = engine.play([SHORT], bars(RUNUP + [99, 90, 80]), [], START - 60, END, 25_000)
        self.assertIn("nicht prüfbar", blind["skip"])

    def test_breakout_is_not_a_sweep(self):
        trade, = engine.play([SHORT], bars([110, 118, 119, 120, 121, 99, 90]), spx(), START - 60, END, 25_000)
        self.assertIn("Ausbruch", trade["skip"])


class Run(unittest.TestCase):
    def test_replay_books_once_and_reports(self):
        with tempfile.TemporaryDirectory() as folder:
            plans, state = Path(folder), run.new_state(START - 3600)
            (plans / f"{DAY}.json").write_text(json.dumps({"steps": STEPS, "orders": [SHORT], "summary": "Sweep am Hoch"}))
            (plans / f"{DAY}.time").write_text(str(START - 60))
            data = {"nq": bars(RUNUP + [99, 98, 90, 70] + [70] * 233), "es": spx()}
            run.replay(state, data, plans, END)
            self.assertEqual(state["days"], [])
            for _ in range(2):
                run.replay(state, data, plans, END + run.SETTLE)
            self.assertEqual(len(state["days"]), 1)
            self.assertGreater(state["balance"], engine.START)
            state["last_check"] = END
            self.assertIn("Sweep am Hoch", run.report(state))

    def test_missing_step_blocks_the_day(self):
        with tempfile.TemporaryDirectory() as folder:
            plans, state = Path(folder), run.new_state(START - 3600)
            (plans / f"{DAY}.json").write_text(json.dumps({"steps": {}, "orders": [SHORT]}))
            (plans / f"{DAY}.time").write_text(str(START))
            run.replay(state, {"nq": bars([100] * 240), "es": []}, plans, END + run.SETTLE)
            self.assertIn("20 Schritte", state["days"][0]["problem"])
            self.assertEqual(state["balance"], engine.START)

    def test_download_is_repeated(self):
        answers = [run.market.MarketDataError("leer"), {"nq": [1], "es": []}, {"nq": [1], "es": [2]}]

        def fake(*_):
            answer = answers.pop(0)
            if isinstance(answer, Exception):
                raise answer
            return answer

        original, run.market.download = run.market.download, fake
        self.addCleanup(setattr, run.market, "download", original)
        spare, run.by_period = run.by_period, fake
        self.addCleanup(setattr, run, "by_period", spare)
        self.assertEqual(run.load_bars(0, 1, pause=0)["es"], [2])
        answers[:] = [run.market.MarketDataError("leer")] * 4
        with self.assertRaises(run.market.MarketDataError):
            run.load_bars(0, 1, tries=2, pause=0)

    def test_snapshot_has_no_future(self):
        data = {"nq": bars([100 + i % 7 for i in range(240)]), "es": bars([50 + i % 5 for i in range(240)])}
        snap = run.snapshot(data, DAY, START + 600)
        self.assertEqual(len(snap["bars"]["nq"]), 2)
        self.assertLessEqual(max(row[2] for row in snap["bars"]["nq"]), 106)
        json.dumps(snap)


if __name__ == "__main__":
    unittest.main()
