import sys
from datetime import date, datetime, time as dtime, timedelta
from pathlib import Path
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import engine  # noqa: E402
from engine import ET, new_state, roll_day, select, set_plan, step  # noqa: E402
from report import render  # noqa: E402

DAY = date(2026, 12, 4)  # a Friday


def ts(day, hh, mm):
    return int(datetime.combine(day, dtime(hh, mm), ET).timestamp())


def sessions(n):
    days, d = [], DAY
    while len(days) < n:
        d -= timedelta(days=1)
        if d.weekday() < 5:
            days.append(d)
    return sorted(days)


def history(first_today, volume=100_000, today=DAY, n=14):
    """5m bars: one 9:30 candle per past session plus today's first candle."""
    bars = [(ts(d, 9, 30), 100, 101, 99, 100.5, volume) for d in sessions(n)]
    return bars + [(ts(today, 9, 30), *first_today)]


def daily(n=20, rng=2.0, volume=5_000_000):
    return [(int(datetime.combine(d, dtime(0, 0), ET).timestamp()), 100, 100 + rng / 2, 100 - rng / 2, 100, volume)
            for d in sessions(n)]


def minute(hh, mm, o, h, l, c, v=1000):
    return (ts(DAY, hh, mm), o, h, l, c, v)


class SelectTests(unittest.TestCase):
    def test_ranks_by_relative_volume_and_takes_direction_of_first_candle(self):
        bars5m = {
            "UP": history((100, 102, 99.5, 101.5, 400_000)),
            "DOWN": history((100, 100.5, 97, 97.5, 250_000)),
            "QUIET": history((100, 101, 99, 100.5, 50_000)),     # below normal volume
            "DOJI": history((100, 101, 99, 100, 900_000)),       # no direction
        }
        plan = select(DAY, bars5m, {t: daily() for t in bars5m})
        self.assertEqual(list(plan), ["UP", "DOWN"])
        up, down = plan["UP"], plan["DOWN"]
        self.assertEqual((up["side"], up["trigger"], up["stop"], up["rank"]), ("long", 102, 99.5, 1))
        self.assertEqual((down["side"], down["trigger"], down["stop"]), ("short", 97, 100.5))
        self.assertAlmostEqual(up["rvol"], 4.0)

    def test_filters_price_liquidity_volatility_and_history(self):
        cheap = [(t, o / 50, h / 50, l / 50, c / 50, v) for t, o, h, l, c, v in history((100, 102, 99, 101, 400_000))]
        bars5m = {"CHEAP": cheap, "THIN": history((100, 102, 99, 101, 400_000)),
                  "CALM": history((100, 102, 99, 101, 400_000)), "NEW": history((100, 102, 99, 101, 400_000), n=5)}
        dailies = {"CHEAP": daily(), "THIN": daily(volume=200_000), "CALM": daily(rng=0.2), "NEW": daily()}
        self.assertEqual(select(DAY, bars5m, dailies), {})

    def test_keeps_only_top_twenty(self):
        bars5m = {f"T{i:02d}": history((100, 102, 99, 101, 100_000 + i * 10_000)) for i in range(30)}
        plan = select(DAY, bars5m, {t: daily() for t in bars5m})
        self.assertEqual(len(plan), engine.TOP_N)
        self.assertEqual(plan["T29"]["rank"], 1)


class StepTests(unittest.TestCase):
    def setUp(self):
        # The rules of vorsichtig and normal stay tested although both are retired since 22.12.2026.
        patch = mock.patch.object(engine, "RETIRED", {"aggressiv": engine.RETIRED["aggressiv"]})
        patch.start()
        self.addCleanup(patch.stop)
        self.state = new_state()
        roll_day(self.state, DAY)
        bars5m = {"UP": history((100, 102, 99.5, 101.5, 400_000)), "DOWN": history((100, 100.5, 97, 97.5, 250_000))}
        set_plan(self.state, select(DAY, bars5m, {t: daily() for t in bars5m}))

    def run_minutes(self, bars, until=(16, 1)):
        for now in range(ts(DAY, 9, 36), ts(DAY, *until) + 1, 60):
            step(self.state, now, bars)

    def test_long_breakout_enters_with_risk_based_size_and_closes_at_end_of_day(self):
        bars = {"UP": [minute(9, 35, 101.5, 101.8, 101.2, 101.6), minute(9, 40, 101.9, 102.5, 101.8, 102.4),
                       minute(15, 54, 104, 104.2, 103.9, 104.0), minute(15, 58, 104, 104.1, 103.9, 104.05)]}
        self.run_minutes(bars)
        trades = {t["account"]: t for t in self.state["closed"]}
        normal = trades["normal"]
        fill = 102 * (1 + engine.SLIPPAGE)
        self.assertAlmostEqual(normal["entry"], fill)
        self.assertEqual(normal["qty"], int(10_000 * 0.01 / (fill - 99.5)))
        self.assertEqual(normal["exit_reason"], "close")
        self.assertAlmostEqual(normal["exit"], 104.0 * (1 - engine.SLIPPAGE))  # last close before 15:55
        self.assertGreater(normal["pnl"], 0)
        self.assertIn("Rang 1/20", normal["reason"])
        self.assertEqual(self.state["plan"]["DOWN"]["status"], "kein Ausbruch")
        self.assertFalse(any(a["open"] for a in self.state["accounts"].values()))

    def test_exposure_cap_limits_quantity(self):
        # Very tight opening range: risk-based size would exceed the exposure cap.
        bars5m = {"TIGHT": history((100, 100.1, 100.0, 100.05, 400_000))}
        set_plan(self.state, select(DAY, bars5m, {"TIGHT": daily()}))
        self.run_minutes({"TIGHT": [minute(9, 40, 100.05, 100.2, 100.05, 100.15)]}, until=(9, 42))
        for name, profile in engine.PROFILES.items():
            if name in engine.RETIRED:
                continue
            trade = self.state["accounts"][name]["open"]["TIGHT"]
            self.assertEqual(trade["qty"], int(10_000 * profile["exposure"] / trade["entry"]))

    def test_atr_profiles_stop_at_ten_percent_atr_from_entry(self):
        # daily() has a true range of 2.0 USD -> ATR 2.0, stop 0.20 USD from the fill.
        bars = {"UP": [minute(9, 40, 101.9, 102.5, 101.95, 102.4)]}
        self.run_minutes(bars, until=(9, 42))
        fill = 102 * (1 + engine.SLIPPAGE)
        atr = self.state["accounts"]["atr"]["open"]["UP"]
        self.assertAlmostEqual(atr["stop"], fill - 0.2)
        self.assertEqual(atr["qty"], min(int(10_000 * 0.01 / 0.2 + 1e-9), int(40_000 / fill)))
        self.assertIn("ATR", atr["reason"])
        self.assertEqual(self.state["accounts"]["normal"]["open"]["UP"]["stop"], 99.5)
        self.assertIn("UP", self.state["accounts"]["atr-fokus"]["open"])  # rvol 4.0 >= 2

    def test_atr_stop_is_hit_close_to_the_entry(self):
        bars = {"DOWN": [minute(9, 45, 97.2, 97.3, 96.5, 96.8), minute(9, 46, 96.8, 97.3, 96.7, 97.2)]}
        self.run_minutes(bars, until=(9, 48))
        trade = next(t for t in self.state["closed"] if t["account"] == "atr")
        self.assertEqual(trade["exit_reason"], "stop")
        self.assertAlmostEqual(trade["stop"], 97 * (1 - engine.SLIPPAGE) + 0.2)
        self.assertIn("DOWN", self.state["accounts"]["normal"]["open"])  # wider stop still open

    def test_fokus_profile_skips_low_relative_volume_and_retired_profile_does_not_trade(self):
        bars5m = {"MILD": history((100, 102, 99.5, 101.5, 150_000))}  # rvol 1.5
        set_plan(self.state, select(DAY, bars5m, {"MILD": daily()}))
        self.run_minutes({"MILD": [minute(9, 40, 101.9, 102.5, 101.95, 102.4)]}, until=(9, 42))
        accounts = self.state["accounts"]
        self.assertIn("MILD", accounts["atr"]["open"])
        self.assertNotIn("MILD", accounts["atr-fokus"]["open"])
        self.assertNotIn("MILD", accounts["aggressiv"]["open"])
        self.assertIn("MILD", accounts["normal"]["open"])

    def test_new_profiles_are_added_to_an_old_state(self):
        state = new_state()
        for name in ("atr", "atr-fokus"):
            del state["accounts"][name]
        state["accounts"]["normal"]["balance"] = 9_000.0
        engine.add_missing_accounts(state, 1_800_000_000)
        self.assertEqual(state["accounts"]["atr"], {"balance": 10_000.0, "open": {}, "since": 1_800_000_000})
        self.assertEqual(state["accounts"]["normal"]["balance"], 9_000.0)
        self.assertIn("seit", render(state))

    def test_short_breakdown_and_stop(self):
        bars = {"DOWN": [minute(9, 45, 97.2, 97.3, 96.5, 96.8), minute(10, 15, 99, 101, 98.8, 100.9)]}
        self.run_minutes(bars, until=(10, 20))
        trade = next(t for t in self.state["closed"] if t["account"] == "normal")
        self.assertEqual((trade["side"], trade["exit_reason"]), ("short", "stop"))
        self.assertAlmostEqual(trade["entry"], 97 * (1 - engine.SLIPPAGE))
        self.assertAlmostEqual(trade["exit"], 100.5 * (1 + engine.SLIPPAGE))
        self.assertLess(trade["pnl"], 0)
        self.assertAlmostEqual(-trade["pnl"], trade["qty"] * (trade["exit"] - trade["entry"]))

    def test_gap_fills_at_open_and_same_candle_stop_is_conservative(self):
        bars = {"UP": [minute(9, 50, 103, 103.5, 99.0, 99.2)]}
        self.run_minutes(bars, until=(9, 52))
        trade = next(t for t in self.state["closed"] if t["account"] == "normal")
        self.assertAlmostEqual(trade["entry"], 103 * (1 + engine.SLIPPAGE))
        self.assertEqual(trade["exit_reason"], "stop")

    def test_no_entries_after_flat_time_and_only_once_per_day(self):
        bars = {"UP": [minute(9, 40, 101.9, 102.5, 101.8, 102.4), minute(9, 41, 102.4, 102.4, 99, 99.1),
                       minute(9, 50, 101, 103, 101, 102.9)],
                "DOWN": [minute(15, 56, 97.1, 97.2, 96, 96.2)]}
        self.run_minutes(bars)
        self.assertEqual(sum(t["account"] == "normal" for t in self.state["closed"]), 1)

    def test_restart_backfills_at_most_fifteen_minutes(self):
        bars = {"UP": [minute(9, 40, 101.9, 102.5, 101.8, 102.4)]}
        step(self.state, ts(DAY, 10, 30), bars)
        self.assertEqual(self.state["plan"]["UP"]["status"], "wartet")

    def test_new_day_closes_leftovers_and_resets_plan(self):
        bars = {"UP": [minute(9, 40, 101.9, 102.5, 101.8, 102.4)]}
        self.run_minutes(bars, until=(9, 45))
        roll_day(self.state, DAY + timedelta(days=3))
        self.assertEqual(self.state["plan"], {})
        # The tight ATR stop (0.20 USD) is already hit inside the 9:40 candle.
        self.assertEqual({t["exit_reason"] for t in self.state["closed"] if t["account"] == "normal"}, {"close"})
        self.assertIn("Aktien im Fokus", render(self.state))


class RetiredTests(unittest.TestCase):
    def test_only_the_atr_profiles_still_trade(self):
        state = new_state()
        roll_day(state, DAY)
        bars5m = {"UP": history((100, 102, 99.5, 101.5, 400_000))}
        set_plan(state, select(DAY, bars5m, {"UP": daily()}))
        for now in range(ts(DAY, 9, 36), ts(DAY, 9, 42) + 1, 60):
            step(state, now, {"UP": [minute(9, 40, 101.9, 102.5, 101.95, 102.4)]})
        self.assertEqual({name for name, a in state["accounts"].items() if a["open"]}, {"atr", "atr-fokus"})
        active, off = render(state).split("### Stillgelegt")
        self.assertNotIn("| normal |", active)
        self.assertIn("| normal |", off)
        self.assertNotIn("(Profil normal)", off)


if __name__ == "__main__":
    unittest.main()
