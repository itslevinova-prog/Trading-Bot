import unittest

from exit_lab import FIVE_MINUTES, RULES, entries, render, simulate, summary, table, trader_exit
from engine import FEE

T0 = 1_800_000_000
A, B = "0xaa", "0xbb"


def fill(t, start, size, side, coin="ETH"):
    return {"time": t * 1000, "coin": coin, "startPosition": str(start), "sz": str(size), "side": side}


def path(prices, start=T0):
    """Candles (t, o, h, l, c) from (open, high, low, close) tuples."""
    return [(start + i * FIVE_MINUTES, *ohlc) for i, ohlc in enumerate(prices)]


def entry(side="long", wallets=(A,), symbol="ETHUSDT"):
    return {"side": side, "entry": 100.0, "atr": 1.0, "at": T0, "wallets": list(wallets), "symbol": symbol}


class TraderExit(unittest.TestCase):
    def test_closed_in_two_parts(self):
        rows = [fill(T0 + 100, 2, 1, "A"), fill(T0 + 200, 1, 1, "A")]
        self.assertEqual(trader_exit(rows, "ETH", "long", T0), T0 + 200)

    def test_fill_before_entry_is_ignored(self):
        rows = [fill(T0 - 100, 1, 1, "A")]
        self.assertIsNone(trader_exit(rows, "ETH", "long", T0))

    def test_short_flipped_to_long_counts(self):
        rows = [fill(T0 + 60, -1, 3, "B")]
        self.assertEqual(trader_exit(rows, "ETH", "short", T0), T0 + 60)

    def test_other_coin_and_adding_do_not_count(self):
        rows = [fill(T0 + 60, 1, 1, "B"), fill(T0 + 90, 1, 1, "A", coin="BTC")]
        self.assertIsNone(trader_exit(rows, "ETH", "long", T0))


class Simulate(unittest.TestCase):
    def run_rule(self, rule, candles, exits=None, side="long", wallets=(A,)):
        return simulate(entry(side, wallets), path(candles), exits or {}, rule, T0)

    def test_stop_wins_over_target_in_same_candle(self):
        result = self.run_rule({"stop": 3, "target": 3}, [(100, 104, 96, 100)])
        self.assertEqual(result["reason"], "stop")
        self.assertAlmostEqual(result["net"], -0.03 - 2 * FEE)

    def test_gap_through_stop_exits_at_open(self):
        result = self.run_rule({"stop": 3}, [(100, 101, 99, 100), (90, 91, 89, 90)])
        self.assertEqual(result["reason"], "stop")
        self.assertAlmostEqual(result["net"], -0.10 - 2 * FEE)

    def test_trailing_stop_locks_in_profit(self):
        candles = [(100 + i, 101 + i, 99.5 + i, 101 + i) for i in range(10)] + [(110, 110, 100, 100)]
        result = self.run_rule({"trail": 6}, candles)
        self.assertEqual(result["reason"], "stop")
        self.assertAlmostEqual(result["net"], (110 - 6 - 100) / 100 - 2 * FEE)

    def test_all_traders_must_be_out(self):
        candles = [(100, 100, 100, 100 + i) for i in range(6)]
        rule = {"trader": "alle"}
        one_out = self.run_rule(rule, candles, {A: T0 + 60, B: None}, wallets=(A, B))
        self.assertTrue(one_out["open"])
        both_out = self.run_rule(rule, candles, {A: T0 + 60, B: T0 + 3 * FIVE_MINUTES + 10}, wallets=(A, B))
        self.assertEqual(both_out["reason"], "trader")
        self.assertAlmostEqual(both_out["net"], 0.03 - 2 * FEE)

    def test_first_trader_out(self):
        candles = [(100, 100, 100, 100 + i) for i in range(6)]
        result = self.run_rule({"trader": "erster"}, candles, {A: T0 + 60, B: T0 + 4 * FIVE_MINUTES}, wallets=(A, B))
        self.assertAlmostEqual(result["net"], 0.0 - 2 * FEE)

    def test_half_of_three_traders_means_two(self):
        candles = [(100, 100, 100, 100 + i) for i in range(8)]
        C = "0xcc"
        exits = {A: T0 + 60, B: T0 + 3 * FIVE_MINUTES + 10, C: None}
        result = simulate(entry(wallets=(A, B, C)), path(candles), exits, {"trader": 0.5}, T0)
        self.assertEqual(result["reason"], "trader")
        self.assertAlmostEqual(result["net"], 0.03 - 2 * FEE)
        one_out = simulate(entry(wallets=(A, B, C)), path(candles), {A: T0 + 60, B: None, C: None}, {"trader": 0.5}, T0)
        self.assertTrue(one_out["open"])

    def test_time_limit(self):
        candles = [(100 + i, 100 + i, 100 + i, 100 + i) for i in range(20)]
        result = self.run_rule({"hold": 4 * FIVE_MINUTES}, candles)
        self.assertEqual(result["reason"], "zeit")
        self.assertAlmostEqual(result["net"], 0.04 - 2 * FEE)

    def test_short_is_mirrored(self):
        stopped = self.run_rule({"stop": 3}, [(100, 104, 99, 100)], side="short")
        self.assertEqual(stopped["reason"], "stop")
        self.assertAlmostEqual(stopped["net"], -0.03 - 2 * FEE)
        target = self.run_rule({"target": 3}, [(100, 101, 96, 100)], side="short")
        self.assertEqual(target["reason"], "ziel")
        self.assertAlmostEqual(target["net"], 0.03 - 2 * FEE)

    def test_no_path_gives_none(self):
        self.assertIsNone(simulate(entry(), [], {}, {"stop": 3}, T0))


class Entries(unittest.TestCase):
    def trade(self, account, coin="ETH"):
        return {"account": account, "coin": coin, "side": "long", "entered_at": T0, "symbol": "ETHUSDT",
                "entry": 100, "atr": 1, "wallets": [A, B]}

    def test_profiles_count_once_and_rules_are_separate(self):
        state = {"closed": [self.trade("d/vorsichtig"), self.trade("d/normal"), self.trade("a/normal")],
                 "accounts": {"d/aggressiv": {"open": {"ETH:long": self.trade("d/aggressiv")}}}}
        found = entries(state)
        self.assertEqual(sorted(e["rule"] for e in found), ["einzeln", "mehrheit"])

    def test_render_and_table_survive_sparse_results(self):
        results = {"einzeln": {name: [] for name in RULES}, "mehrheit": {name: [] for name in RULES}}
        results["mehrheit"]["Nur Zeit: 1 Tag halten"] = [{"net": 0.02, "open": False}]
        text = render(results, {"einzeln": 0, "mehrheit": 1}, T0)
        self.assertIn("Nur Zeit: 1 Tag halten", text)
        data = table(results)
        row = data["mehrheit"]["Nur Zeit: 1 Tag halten"]
        self.assertIsNone(row["half1"])
        self.assertAlmostEqual(row["half2"], 0.001)
        self.assertIsNone(summary([{"net": 0.02, "open": False}])["pf"])


if __name__ == "__main__":
    unittest.main()
