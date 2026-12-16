from unittest import mock
import tempfile
import unittest
from pathlib import Path

from engine import CHECK_SECONDS, FEE, START_BALANCE, check, new_state, tracked_wallets
from market import DAY
from report import render
from run import load, save


# These tests cover the original rules of a, b and c; their retirement is tested in test_variants.py.
_ACTIVE = mock.patch("engine.RETIRED", set())


def setUpModule():
    _ACTIVE.start()


def tearDownModule():
    _ACTIVE.stop()


NOW = 1_800_000_000
WALLETS = [f"0x{i + 1:040x}" for i in range(6)]
PAIR = {"ETH": "ETHUSDT"}


class Helpers:
    def setUp(self):
        self.state = new_state()
        self.state["traders"] = [
            {"wallet": wallet, "account_value": 100_000, "monthly_roi": 0.1, "volatility": 0.05, "trades": 30}
            for wallet in WALLETS[:3]
        ]
        self.now = NOW

    def tick(self, positions, price=100, mid=None, atr=2, interval=CHECK_SECONDS, pairs=None):
        self.now += interval
        prices = {"BTCUSDT": 100_000}
        if price is not None:
            prices["ETHUSDT"] = price
        check(
            self.state, self.now, positions, prices, PAIR if pairs is None else pairs,
            {"ETH": price if mid is None else mid}, {"ETHUSDT": atr},
        )

    def entries(self):
        return {key: account["open"] for key, account in self.state["accounts"].items()}

    def enter(self, side, wallets):
        flat = dict.fromkeys(WALLETS[:3], {})
        active = {**flat, **{wallet: {"ETH": side} for wallet in wallets}}
        self.tick(flat)
        self.tick(active, price=99)
        self.assertTrue(all(not trades for key, trades in self.entries().items() if key.startswith("a/")))
        self.tick(active, price=100)
        return active


class EngineTests(Helpers, unittest.TestCase):
    def test_single_new_long_enters_at_the_next_price_and_only_in_variants_a_and_c(self):
        self.enter("long", WALLETS[:1])
        self.assertTrue(all(bool(trades) == (key[0] in "ac") for key, trades in self.entries().items()))
        for profile in ("vorsichtig", "normal", "aggressiv"):
            a = self.state["accounts"][f"a/{profile}"]["open"]["ETH:long"]
            c = self.state["accounts"][f"c/{profile}"]["open"]["ETH:long"]
            self.assertEqual(c["stop"], 88)  # 6x ATR instead of 3x
            self.assertAlmostEqual(c["risk"], a["risk"])  # same money at risk, smaller position
            self.assertLess(c["quantity"], a["quantity"])
        for profile, max_loss in (("vorsichtig", 50), ("normal", 100), ("aggressiv", 200)):
            account = self.state["accounts"][f"a/{profile}"]
            trade = account["open"]["ETH:long"]
            self.assertEqual(trade["entry"], 100)
            self.assertEqual(trade["stop"], 94)
            self.assertEqual(trade["wallets"], WALLETS[:1])
            self.assertAlmostEqual(trade["risk"], max_loss)
            self.assertAlmostEqual(account["balance"], START_BALANCE - trade["entry_fee"])

    def test_short_closes_after_all_initial_traders_have_exited_even_after_rotation(self):
        active = self.enter("short", WALLETS[:3])
        trade = self.entries()["a/normal"]["ETH:short"]
        self.assertEqual(trade["stop"], 106)
        self.state["traders"] = []
        self.assertEqual(tracked_wallets(self.state), set(WALLETS[:3]))
        self.tick({**active, WALLETS[0]: {}}, price=90)
        self.assertEqual(trade["remaining"], WALLETS[1:3])
        self.tick({WALLETS[1]: {}}, price=90)
        self.assertTrue(self.entries()["a/normal"])
        self.tick({WALLETS[2]: {"ETH": "long"}}, price=90)
        exit_trade = trade["exit"]
        self.assertEqual(exit_trade["reason"], "sources")
        self.assertAlmostEqual(exit_trade["gross"], 10 * trade["quantity"])
        self.assertAlmostEqual(exit_trade["net"], (10 - (100 + 90) * FEE) * trade["quantity"])
        self.assertAlmostEqual(self.state["accounts"]["a/normal"]["balance"], START_BALANCE + exit_trade["net"])
        self.assertEqual(sum(t["account"].startswith("a/") for t in self.state["closed"]), 3)

    def test_long_stop_executes_at_observed_price_and_charges_exit_fee(self):
        active = self.enter("long", WALLETS[:1])
        self.tick(active, price=93)
        trade = next(trade for trade in self.state["closed"] if trade["account"] == "a/normal")
        self.assertEqual(trade["exit"]["reason"], "stop")
        self.assertEqual(trade["exit"]["price"], 93)
        self.assertAlmostEqual(trade["exit"]["fee"], trade["quantity"] * 93 * FEE)
        self.assertLess(trade["exit"]["net"], -trade["risk"])

    def test_time_exit_waits_for_available_quote(self):
        active = self.enter("long", WALLETS[:1])
        self.tick(active, price=None, interval=3 * DAY)
        self.assertTrue(self.entries()["a/normal"])
        self.tick(active)
        self.assertEqual(self.state["closed"][0]["exit"]["reason"], "time")

    def test_notional_plus_fee_never_exceeds_available_cash_on_entry(self):
        self.tick(dict.fromkeys(WALLETS[:3], {}))
        pairs = {coin: f"{coin}USDT" for coin in ("ETH", "SOL", "XRP")}
        active = {wallet: dict.fromkeys(pairs, "short") for wallet in WALLETS[:3]}
        prices = dict.fromkeys(pairs.values(), 100)
        mids = dict.fromkeys(pairs, 100)
        atrs = dict.fromkeys(pairs.values(), 0.001)
        for offset in (CHECK_SECONDS, 2 * CHECK_SECONDS):
            check(self.state, self.now + offset, active, prices, pairs, mids, atrs)
        for account in self.state["accounts"].values():
            reserved = sum(trade["entry"] * trade["quantity"] for trade in account["open"].values())
            self.assertGreater(reserved, 0)
            self.assertLessEqual(reserved, account["balance"] + 1e-8)

    def test_existing_positions_missing_snapshots_and_long_gaps_do_not_create_signals(self):
        active = {WALLETS[0]: {"ETH": "long"}}
        self.tick(active)  # Existing position at bootstrap.
        self.tick({})
        self.tick(active)  # No previous successful snapshot.
        self.tick({WALLETS[0]: {}})
        self.tick(active, interval=601)
        self.tick(active)
        self.assertFalse(self.state["pending"])
        self.assertFalse(any(self.entries().values()))

    def test_cross_check_and_spot_pair_are_required_and_failed_signals_expire(self):
        flat = {WALLETS[0]: {}}
        active = {WALLETS[0]: {"ETH": "long"}}
        self.tick(flat)
        self.tick(active, pairs={})
        self.tick(active)
        self.assertFalse(any(self.entries().values()))
        self.tick(flat)
        self.tick(active)
        self.tick(active, mid=120)
        self.tick(active)
        self.assertFalse(any(self.entries().values()))

    def test_pending_signal_and_financial_state_survive_restart(self):
        self.tick(dict.fromkeys(WALLETS[:3], {}))
        active = {wallet: {"ETH": "long"} for wallet in WALLETS[:3]}
        self.tick(active)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            save(path, self.state)
            self.state = load(path)
            self.tick(active)
            self.tick(dict.fromkeys(WALLETS[:3], {}), price=101)
            save(path, self.state)
            self.assertEqual(load(path), self.state)
            report = (path / "REPORT.md").read_text()
        self.assertIn("Kopierte Konten ausgestiegen", report)
        self.assertIn("Stop 94,00000000 USDT", report)
        self.assertIn("10’000,00 USDT", report)
        self.assertIn("0x000000…0001", report)
        self.assertNotIn(WALLETS[0], report)
        self.assertIn("auf dem Branch `copy-bot-state`", render(new_state()))


class ConsensusTests(Helpers, unittest.TestCase):
    """Variant b: majority of selected traders holding the same position."""

    def setUp(self):
        super().setUp()
        self.state["traders"] = [
            {"wallet": wallet, "account_value": 100_000, "monthly_roi": 0.1, "volatility": 0.05, "trades": 30}
            for wallet in WALLETS
        ]

    def b_trades(self):
        return {key: trades for key, trades in self.entries().items() if key.startswith("b/")}

    def test_two_holders_are_not_enough(self):
        self.tick({wallet: {"ETH": "long"} for wallet in WALLETS[:2]})
        self.assertFalse(any(self.b_trades().values()))

    def test_three_existing_holders_enter_only_variant_b_immediately(self):
        self.tick({wallet: {"ETH": "long"} for wallet in WALLETS[:3]})
        self.assertTrue(all(trades for trades in self.b_trades().values()))
        self.assertFalse(any(t for k, t in self.entries().items() if k.startswith("a/")))
        trade = self.state["accounts"]["b/normal"]["open"]["ETH:long"]
        self.assertEqual((trade["entry"], trade["stop"], trade["required"]), (100, 94, 3))

    def test_exit_when_majority_breaks_then_cooldown_then_reentry(self):
        holders = {wallet: {"ETH": "long"} for wallet in WALLETS[:3]}
        self.tick(holders)
        self.tick({**holders, WALLETS[0]: {}}, price=102)
        closed = [t for t in self.state["closed"] if t["account"] == "b/normal"]
        self.assertEqual(closed[0]["exit"]["reason"], "sources")
        self.tick(holders)
        self.assertFalse(any(self.b_trades().values()))  # cooldown
        self.tick(holders, interval=DAY)
        self.assertTrue(all(trades for trades in self.b_trades().values()))

    def test_split_majority_does_not_enter(self):
        positions = {wallet: {"ETH": "long"} for wallet in WALLETS[:3]}
        positions.update({wallet: {"ETH": "short"} for wallet in WALLETS[3:]})
        self.tick(positions)
        self.assertFalse(any(self.b_trades().values()))
