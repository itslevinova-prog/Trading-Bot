import subprocess
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import wecker

MIX = wecker.PLAN["mix-bot.yml"]
LDN = wecker.PLAN["ldn-nq.yml"]


def at(day, hour, minute=0):
    return datetime(2026, 12, day, hour, minute, tzinfo=timezone.utc)


def run(created, status="completed", conclusion="success", updated=None):
    text = created.isoformat().replace("+00:00", "Z")
    end = (updated or created).isoformat().replace("+00:00", "Z")
    return {"createdAt": text, "updatedAt": end, "status": status, "conclusion": conclusion, "event": "schedule"}


class PlanTest(unittest.TestCase):
    def test_latest_target(self):
        self.assertEqual(wecker.latest_target(MIX, at(22, 22)), at(22, 21, 37))
        self.assertEqual(wecker.latest_target(MIX, at(23, 0, 5)), at(22, 21, 37))
        self.assertEqual(wecker.latest_target(MIX, at(23, 0, 19)), at(23, 0, 19))

    def test_no_us_run_on_weekends(self):
        self.assertEqual(wecker.latest_target(MIX, at(26, 23)), at(26, 17, 19))
        self.assertIsNone(wecker.latest_target(LDN, at(26, 23)))

    def test_missed_evening_run_is_started(self):
        # 22.12.2026: last run 19:26 UTC, the one planned for 21:37 never came
        self.assertTrue(wecker.planned_run_missing(MIX, [run(at(22, 19, 26))], at(22, 22, 40)))

    def test_no_second_start(self):
        self.assertFalse(wecker.planned_run_missing(MIX, [run(at(22, 21, 38))], at(22, 22, 40)))
        going = [run(at(22, 21, 38), "in_progress", "")]
        self.assertFalse(wecker.planned_run_missing(MIX, going, at(22, 21, 45)))

    def test_failed_runs_are_retried_only_a_few_times(self):
        failed = [run(at(22, 21, 38 + i), conclusion="failure") for i in range(3)]
        self.assertTrue(wecker.planned_run_missing(MIX, failed[:2], at(22, 22, 40)))
        self.assertFalse(wecker.planned_run_missing(MIX, failed, at(22, 22, 40)))


class ChainTest(unittest.TestCase):
    def test_running_or_waiting_chain_is_left_alone(self):
        for status in ("in_progress", "queued", "pending"):
            self.assertFalse(wecker.chain_broken([run(at(22, 10), status, "")], at(22, 20)))

    def test_gap_restarts_after_ten_minutes(self):
        runs = [run(at(22, 10), updated=at(22, 15, 30))]
        self.assertFalse(wecker.chain_broken(runs, at(22, 15, 35)))
        self.assertTrue(wecker.chain_broken(runs, at(22, 15, 41)))

    def test_stopped_by_hand_stays_stopped(self):
        self.assertFalse(wecker.chain_broken([run(at(22, 10), conclusion="cancelled")], at(22, 20)))

    def test_no_restart_loop(self):
        runs = [run(at(22, 15, m), conclusion="failure") for m in (5, 20, 35)]
        self.assertFalse(wecker.chain_broken(runs, at(22, 15, 50)))


class CheckTest(unittest.TestCase):
    def test_starts_once_and_survives_errors(self):
        launched, started = [], {}

        def runs_of(_, workflow):
            if workflow == "copy-bot.yml":
                raise subprocess.CalledProcessError(1, "gh", stderr="HTTP 502")
            if workflow in wecker.PLAN:
                return [run(at(22, 16))]
            return [run(at(22, 19), "in_progress", "")]

        for minute in (40, 41):
            wecker.check("o/r", at(22, 21, minute), started, runs_of, lambda _, w: launched.append(w))
        self.assertEqual(launched, ["mix-bot.yml", "trend-bot.yml", "claude-bot.yml", "tiktok-strategy.yml", "ldn-nq.yml"])

    def test_plan_matches_existing_workflows(self):
        folder = Path(__file__).resolve().parents[2] / ".github" / "workflows"
        for workflow in (*wecker.PLAN, *wecker.CHAINS):
            self.assertIn("workflow_dispatch:", (folder / workflow).read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
