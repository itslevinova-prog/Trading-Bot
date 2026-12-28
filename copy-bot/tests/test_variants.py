"""Variants e and f (stake sizing, exits via the copied traders) and the retired accounts."""

import unittest
from unittest import mock

import engine
from engine import CHECK_SECONDS, HYPERLIQUID_FEE, START_BALANCE, check, ensure_accounts, new_state
from market import DAY
from report import render

NOW = 1_800_000_000
WALLETS = [f"0x{i + 1:040x}" for i in range(4)]
PAIR = {"ETH": "ETHUSDT"}
FEE = engine.FEE


class Base(unittest.TestCase):
    def setUp(self):
        self.state = new_state()
        self.state["traders"] = [
            {"wallet": wallet, "account_value": 100_000, "monthly_roi": 0.1, "volatility": 0.05, "trades": 30}
            for wallet in WALLETS
        ]
        self.now = NOW

    def tick(self, holders, price=100, atr=2, interval=CHECK_SECONDS, side="long"):
        self.now += interval
        positions = {wallet: ({"ETH": side} if wallet in holders else {}) for wallet in WALLETS}
        check(self.state, self.now, positions, {"BTCUSDT": 100_000, "ETHUSDT": price},
              PAIR, {"ETH": price}, {"ETHUSDT": atr})

    def trade(self, account_id, key="ETH:long"):
        return self.state["accounts"][account_id]["open"].get(key)


class VariantE(Base):
    def test_accounts_use_stake_profiles(self):
        accounts = set(self.state["accounts"])
        self.assertTrue({"e/3-prozent", "e/5-prozent", "f/3-prozent", "f/5-prozent"} <= accounts)
        self.assertNotIn("e/normal", accounts)
        self.assertNotIn("a/3-prozent", accounts)

    def test_enters_with_fixed_stake_and_no_stop(self):
        self.tick(WALLETS[:3])
        for profile, share in (("3-prozent", 0.03), ("5-prozent", 0.05)):
            trade = self.trade(f"e/{profile}")
            self.assertIsNone(trade["stop"])
            self.assertIsNone(trade["risk"])
            self.assertEqual(trade["stake"], share)
            self.assertAlmostEqual(trade["quantity"] * trade["entry"], START_BALANCE * share)
            self.assertEqual(trade["required"], 1)

    def test_holds_through_crash_and_time_while_one_trader_stays(self):
        self.tick(WALLETS[:3])
        self.tick(WALLETS[:1], price=50)
        self.tick(WALLETS[:1], price=50, interval=10 * DAY)
        self.tick(WALLETS[:1], price=50)
        self.assertIsNotNone(self.trade("e/3-prozent"))
        self.tick([], price=60)
        self.assertIsNone(self.trade("e/3-prozent"))
        closed = [t for t in self.state["closed"] if t["account"] == "e/3-prozent"]
        self.assertEqual(closed[0]["exit"]["reason"], "sources")
        self.assertEqual(closed[0]["exit"]["price"], 60)

    def test_two_of_three_out_keeps_position(self):
        self.tick(WALLETS[:3])
        self.tick(WALLETS[2:3])
        self.assertIsNotNone(self.trade("e/5-prozent"))

    def test_cooldown_after_exit(self):
        self.tick(WALLETS[:3])
        self.tick([])
        self.tick(WALLETS[:3])
        self.assertIsNone(self.trade("e/3-prozent"))
        self.tick(WALLETS[:3], interval=DAY)
        self.assertIsNotNone(self.trade("e/3-prozent"))

    def test_short_works_and_fee_is_charged(self):
        self.tick(WALLETS[:3], side="short")
        trade = self.trade("e/3-prozent", "ETH:short")
        self.assertAlmostEqual(trade["entry_fee"], trade["quantity"] * 100 * FEE)
        self.assertNotEqual(FEE, HYPERLIQUID_FEE)


class Retired(Base):
    def test_a_b_c_open_nothing_new(self):
        self.tick([])
        self.tick(WALLETS[:3])
        self.tick(WALLETS[:3])
        for variant in "abc":
            for account_id, account in self.state["accounts"].items():
                if account_id.startswith(variant + "/"):
                    self.assertFalse(account["open"], account_id)
        self.assertIsNotNone(self.trade("d/aggressiv"))

    def test_f_and_the_smaller_d_profiles_open_nothing_new(self):
        self.tick(WALLETS[:3])
        for account_id in ("f/3-prozent", "f/5-prozent", "d/vorsichtig", "d/normal"):
            self.assertFalse(self.state["accounts"][account_id]["open"], account_id)
        self.assertIsNotNone(self.trade("d/aggressiv"))
        self.assertIsNotNone(self.trade("e/3-prozent"))

    def test_open_trade_of_retired_variant_still_exits(self):
        with mock.patch("engine.RETIRED", set()):
            self.tick(WALLETS[:3])
        self.assertIsNotNone(self.trade("b/normal"))
        self.tick(WALLETS[:3], price=90)  # below b's stop of 3x ATR
        self.assertIsNone(self.trade("b/normal"))
        reasons = {t["account"]: t["exit"]["reason"] for t in self.state["closed"]}
        self.assertEqual(reasons["b/normal"], "stop")


class OldState(Base):
    def test_old_state_gets_only_missing_accounts(self):
        state = new_state()
        for account_id in [k for k in state["accounts"] if k[0] in "ef"]:
            del state["accounts"][account_id]
        state["accounts"]["d/normal"]["balance"] = 12_345
        ensure_accounts(state, NOW, {"BTCUSDT": 90_000})
        new = {k for k in state["accounts"] if k[0] in "ef"}
        self.assertEqual(new, {"e/3-prozent", "e/5-prozent", "f/3-prozent", "f/5-prozent"})
        self.assertEqual(state["accounts"]["e/3-prozent"]["btc_start"], 90_000)
        self.assertEqual(state["accounts"]["e/3-prozent"]["since"], NOW)
        self.assertEqual(state["accounts"]["d/normal"]["balance"], 12_345)


@mock.patch("engine.RETIRED", {"a", "b", "c", "d2"})  # f is retired, its rules stay tested
class VariantF(Base):
    def test_f_follows_its_exit_rule(self):
        self.tick(WALLETS[:3])
        trade = self.trade("f/3-prozent")
        self.assertIsNotNone(trade)
        self.assertEqual(trade["stake"], 0.03)
        rule = engine.F_EXIT
        if rule.get("stop"):
            self.assertAlmostEqual(trade["stop"], 100 - rule["stop"] * 2)
            self.tick(WALLETS[:3], price=100 - rule["stop"] * 2 - 1)
            self.assertIsNone(self.trade("f/3-prozent"))
            self.assertEqual(self.state["closed"][-1]["exit"]["reason"], "stop")
        if rule.get("trader"):
            self.assertEqual(trade["required"], 1)


@mock.patch("engine.RETIRED", {"a", "b", "c", "d2"})  # f is retired, its rules stay tested
class TrailAndTarget(Base):
    def test_trailing_stop_and_target(self):
        with mock.patch.dict("engine.TRAIL_ATR", {"f": 2}), mock.patch.dict("engine.STOP_ATR", {"f": None}), \
                mock.patch.dict("engine.TARGET_ATR", {"f": None}), mock.patch.dict("engine.MAX_HOLD", {"f": None}):
            self.tick(WALLETS[:3])
            self.assertAlmostEqual(self.trade("f/3-prozent")["stop"], 96)
            self.tick(WALLETS[:3], price=110)
            self.assertAlmostEqual(self.trade("f/3-prozent")["stop"], 106)
            self.tick(WALLETS[:3], price=105)
            self.assertIsNone(self.trade("f/3-prozent"))
            self.assertEqual(self.state["closed"][-1]["exit"]["reason"], "trail")
        with mock.patch.dict("engine.TARGET_ATR", {"f": 3}), mock.patch.dict("engine.STOP_ATR", {"f": None}), \
                mock.patch.dict("engine.TRAIL_ATR", {"f": None}):
            self.state = new_state()
            self.state["traders"] = [{"wallet": w} for w in WALLETS]
            self.tick(WALLETS[:3])
            self.tick(WALLETS[:3], price=107)
            self.assertEqual(self.state["closed"][-1]["exit"]["reason"], "target")

    def test_time_only_rule_ignores_traders(self):
        with mock.patch.dict("engine.EXIT_BELOW", {"f": 0}), mock.patch.dict("engine.STOP_ATR", {"f": None}), \
                mock.patch.dict("engine.TRAIL_ATR", {"f": None}), mock.patch.dict("engine.TARGET_ATR", {"f": None}), \
                mock.patch.dict("engine.MAX_HOLD", {"f": DAY}):
            self.tick(WALLETS[:3])
            self.tick([])
            self.assertIsNotNone(self.trade("f/3-prozent"))
            self.tick([], interval=DAY)
            self.assertEqual(self.state["closed"][-1]["exit"]["reason"], "time")


class VariantD2(Base):
    def test_d2_is_retired_and_opens_nothing(self):
        self.tick(WALLETS[:3])
        self.assertIsNone(self.trade("d2/normal"))
        self.assertIsNotNone(self.trade("d/aggressiv"))

    @mock.patch("engine.RETIRED", {"a", "b", "c"})
    def test_d2_leaves_when_half_of_the_traders_are_out(self):
        self.tick(WALLETS[:3])
        trade = self.trade("d2/normal")
        self.assertEqual(trade["required"], 2)
        self.assertIsNotNone(trade["risk"])
        self.tick(WALLETS[1:3])
        self.assertIsNotNone(self.trade("d2/normal"))
        self.assertIsNotNone(self.trade("d/normal"))
        self.tick(WALLETS[2:3])
        self.assertIsNone(self.trade("d2/normal"))
        self.assertIsNotNone(self.trade("d/normal"))
        self.assertEqual(self.state["closed"][-1]["exit"]["reason"], "sources")

    def test_four_traders_need_two_out(self):
        self.assertEqual(engine.required_holders("d2", WALLETS[:4]), 3)
        self.assertEqual(engine.required_holders("d", WALLETS[:4]), 1)


class Report(Base):
    def test_report_with_open_e_trade_and_sections(self):
        self.tick(WALLETS[:3])
        text = render(self.state)
        self.assertIn("### Aktive Varianten", text)
        self.assertIn("### Stillgelegt", text)
        self.assertIn("kein eigener Stop", text)
        self.assertIn("Einsatz 3,00 % des Kontos", text)
        active = text.split("### Aktive Varianten")[1].split("### Stillgelegt")[0]
        self.assertIn("| e ", active)
        self.assertIn("| d ", active)
        self.assertNotIn("| d2 ", active)
        self.assertNotIn("| f ", active)
        self.assertIn("| aggressiv |", active)
        self.assertNotIn("| normal |", active)
        self.assertNotIn("| vorsichtig |", active)
        self.assertNotIn("| a ", active)


if __name__ == "__main__":
    unittest.main()
