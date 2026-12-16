from unittest import mock
import unittest
from unittest.mock import patch

import market
from engine import FEE, HIP3_FEE, HYPERLIQUID_FEE, CHECK_SECONDS, check, fee_rate, new_state
from market import HL_PREFIX, Market, dex_mids, hourly_atr, hyperliquid_candles
from report import market_kind, render
from run import market_pairs


# These tests cover the original rules of a, b and c; their retirement is tested in test_variants.py.
_ACTIVE = mock.patch("engine.RETIRED", set())


def setUpModule():
    _ACTIVE.start()


def tearDownModule():
    _ACTIVE.stop()


NOW = 1_800_000_000
WALLETS = [f"0x{i + 1:040x}" for i in range(3)]


class HyperliquidMarketTests(unittest.TestCase):
    def test_positions_cover_every_dex_and_keep_dex_prefixes(self):
        replies = {
            "": {"assetPositions": [{"position": {"coin": "BTC", "szi": "0.5"}},
                                    {"position": {"coin": "kPEPE", "szi": "-10"}}]},
            "xyz": {"assetPositions": [{"position": {"coin": "xyz:TSLA", "szi": "-3"}},
                                       {"position": {"coin": "GOLD", "szi": "0"}}]},
        }
        with patch.object(market, "read_json", side_effect=lambda url, payload: replies[payload.get("dex", "")]):
            positions = Market().positions(WALLETS[0], ["", "xyz"])
        self.assertEqual(positions, {"BTC": "long", "kPEPE": "short", "xyz:TSLA": "short"})

    def test_failed_dex_makes_the_whole_snapshot_unavailable(self):
        def reply(url, payload):
            if payload.get("dex"):
                raise market.MarketDataError("HTTP 429")
            return {"assetPositions": []}
        with patch.object(market, "read_json", side_effect=reply):
            with self.assertRaises(market.MarketDataError):
                Market().positions(WALLETS[0], ["", "xyz"])

    def test_dex_list_and_mids_are_prefixed(self):
        data = [None, {"name": "xyz"}, {"name": "flx"}, {"name": "Bad Name"}, {}]
        with patch.object(market, "read_json", return_value=data):
            self.assertEqual(Market().dexes(NOW), ["", "flx", "xyz"])
        self.assertEqual(dex_mids({"TSLA": "250.5", "xyz:NVDA": "180", "BAD": "x"}, "xyz"),
                         {"xyz:TSLA": 250.5, "xyz:NVDA": 180.0})
        self.assertEqual(dex_mids({"BTC": "90000"}, ""), {"BTC": 90000.0})

    def test_hyperliquid_candles_feed_the_same_atr(self):
        hour = 3_600_000
        rows = [{"t": i * hour, "T": (i + 1) * hour - 1, "o": "100", "h": "101", "l": "99", "c": "100", "v": "5"}
                for i in range(16)]
        self.assertEqual(hourly_atr(hyperliquid_candles(rows), 15 * 3600), 2)
        self.assertEqual(hyperliquid_candles([{"t": 1}]), [])


class AllMarketEngineTests(unittest.TestCase):
    def test_fees_follow_the_execution_venue(self):
        self.assertEqual(fee_rate("ETHUSDT"), FEE)
        self.assertEqual(fee_rate(f"{HL_PREFIX}HYPE"), HYPERLIQUID_FEE)
        self.assertEqual(fee_rate(f"{HL_PREFIX}xyz:TSLA"), HIP3_FEE)

    def test_binance_wins_and_missing_spot_list_blocks_new_markets(self):
        mids = {"BTC": 90000, "kPEPE": 0.01, "xyz:GOLD": 4000}
        self.assertEqual(market_pairs({"BTC": "BTCUSDT"}, mids),
                         {"BTC": "BTCUSDT", "kPEPE": "HL:kPEPE", "xyz:GOLD": "HL:xyz:GOLD"})
        self.assertEqual(market_pairs({}, mids), {})

    def run_checks(self, state, coin="xyz:TSLA", price=250.0):
        symbol = f"{HL_PREFIX}{coin}"
        pairs = {coin: symbol}
        state["traders"] = [{"wallet": w, "account_value": 1, "monthly_roi": 0.1, "volatility": 0.1, "trades": 30}
                            for w in WALLETS]
        flat = {w: {} for w in WALLETS}
        now = NOW
        for positions in (flat, {**flat, WALLETS[0]: {coin: "short"}}, {**flat, WALLETS[0]: {coin: "short"}}):
            now += CHECK_SECONDS
            check(state, now, positions, {"BTCUSDT": 90000, symbol: price}, pairs, {coin: price}, {symbol: 5})
        return state

    def test_single_trader_variants_skip_hip3_markets(self):
        state = self.run_checks(new_state())
        for variant in "ac":
            self.assertEqual(state["accounts"][f"{variant}/normal"]["open"], {})
        crypto = self.run_checks(new_state(), coin="HYPE", price=40.0)
        for variant in "ac":
            self.assertIn("HYPE:short", crypto["accounts"][f"{variant}/normal"]["open"])
            self.assertAlmostEqual(crypto["accounts"][f"{variant}/normal"]["open"]["HYPE:short"]["entry_fee"] /
                                   crypto["accounts"][f"{variant}/normal"]["open"]["HYPE:short"]["quantity"] / 40,
                                   HYPERLIQUID_FEE)

    def test_hip3_short_is_copied_with_hyperliquid_fee_and_labelled(self):
        import engine
        saved = set(engine.CRYPTO_ONLY)
        engine.CRYPTO_ONLY.clear()
        try:
            state = self.run_checks(new_state())
        finally:
            engine.CRYPTO_ONLY.update(saved)
        trade = state["accounts"]["a/normal"]["open"]["xyz:TSLA:short"]
        self.assertAlmostEqual(trade["entry_fee"], trade["quantity"] * 250 * HIP3_FEE)
        self.assertEqual(state["accounts"]["b/normal"]["open"], {})
        self.assertEqual(market_kind(trade), "Aktie/Sonstiges, Hyperliquid-Markt xyz")
        self.assertEqual(market_kind({**trade, "symbol": "HL:xyz:GOLD"}), "Rohstoff, Hyperliquid-Markt xyz")
        self.assertEqual(market_kind({**trade, "symbol": "HL:xyz:XYZ100"}), "Index, Hyperliquid-Markt xyz")
        self.assertEqual(market_kind({**trade, "symbol": "HL:HYPE"}), "Krypto, Hyperliquid")
        self.assertEqual(market_kind({**trade, "symbol": "ETHUSDT"}), "Krypto, Binance-Kurs")
        self.assertEqual(market_kind({**trade, "symbol": "HL:cash:BTC"}, ["BTC", "ETH"]), "Krypto, Hyperliquid-Markt cash")
        self.assertIn("xyz:TSLA (Aktie/Sonstiges, Hyperliquid-Markt xyz), fallend", render(state))

    def test_old_state_treats_first_all_market_snapshot_as_baseline(self):
        state = new_state()
        del state["markets"]
        state["traders"] = [{"wallet": w, "account_value": 1, "monthly_roi": 0.1, "volatility": 0.1, "trades": 30}
                            for w in WALLETS]
        state["snapshots"] = {w: {} for w in WALLETS}
        state["last_check"] = NOW
        symbol = "HL:xyz:GOLD"
        held = {**{w: {} for w in WALLETS}, WALLETS[0]: {"xyz:GOLD": "long"}}
        args = ({"BTCUSDT": 90000, symbol: 4000}, {"xyz:GOLD": symbol}, {"xyz:GOLD": 4000}, {symbol: 20})
        check(state, NOW + CHECK_SECONDS, held, *args)
        self.assertEqual(state["pending"], {})
        self.assertEqual(state["markets"], "alle")
        check(state, NOW + 2 * CHECK_SECONDS, held, *args)
        self.assertEqual(state["accounts"]["a/normal"]["open"], {})


class ExitRuleTests(unittest.TestCase):
    def setUp(self):
        self.state = new_state()
        self.state["traders"] = [
            {"wallet": w, "account_value": 1, "monthly_roi": 0.1, "volatility": 0.1, "trades": 30} for w in WALLETS]
        self.now = NOW

    def tick(self, holders, price=100.0):
        self.now += CHECK_SECONDS
        positions = {w: ({"ETH": "long"} if w in holders else {}) for w in WALLETS}
        check(self.state, self.now, positions, {"BTCUSDT": 90000, "ETHUSDT": price},
              {"ETH": "ETHUSDT"}, {"ETH": price}, {"ETHUSDT": 2})

    def test_majority_variants_differ_in_when_they_leave(self):
        self.tick(WALLETS)
        for variant in "bd":
            trade = self.state["accounts"][f"{variant}/normal"]["open"]["ETH:long"]
            self.assertEqual(trade["stop"], 100 - (6 if variant == "b" else 12))
        self.tick(WALLETS[:2])  # one trader leaves: no majority any more
        self.assertEqual(self.state["accounts"]["b/normal"]["open"], {})
        self.assertIn("ETH:long", self.state["accounts"]["d/normal"]["open"])
        self.tick([])  # all out: d follows
        self.assertEqual(self.state["accounts"]["d/normal"]["open"], {})
        self.assertIn("ETH:long", self.state["accounts"]["d/normal"]["cooldown"])

    def test_wide_stop_survives_a_dip_that_stops_the_tight_one(self):
        self.tick(WALLETS)
        self.tick(WALLETS, price=93)  # below 3x ATR (94), above 6x ATR (88)
        self.assertEqual(self.state["accounts"]["b/normal"]["open"], {})
        self.assertIn("ETH:long", self.state["accounts"]["d/normal"]["open"])
        self.assertEqual(self.state["closed"][-1]["exit"]["reason"], "stop")

    def test_old_state_gets_new_accounts_with_their_own_start(self):
        state = new_state()
        for profile in ("vorsichtig", "normal", "aggressiv"):
            del state["accounts"][f"c/{profile}"], state["accounts"][f"d/{profile}"]
        state["accounts"]["a/normal"]["balance"] = 9_900
        check(state, NOW, {}, {"BTCUSDT": 90000}, {}, {}, {})
        self.assertEqual(state["accounts"]["a/normal"]["balance"], 9_900)
        self.assertEqual(state["accounts"]["c/normal"], {"balance": 10_000, "open": {}, "since": NOW, "btc_start": 90000})
        self.assertIn("c (ab ", render(state))


if __name__ == "__main__":
    unittest.main()
