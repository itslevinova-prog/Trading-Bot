import json
import unittest
from unittest.mock import Mock

from market import DAY, MarketDataError, hourly_atr, ranked_candidates, recent_orders, refresh_traders
from engine import new_state

NOW = 1_800_000_000


def wallet(number):
    return f"0x{number:040x}"


def row(number, value=100_000, day=0.2, week=0.2, month=0.2, all_time=0.2):
    windows = zip(("day", "week", "month", "allTime"), (day, week, month, all_time))
    return {
        "ethAddress": wallet(number), "accountValue": str(value),
        "windowPerformances": [[name, {"roi": str(roi)}] for name, roi in windows],
    }


def fills(count, time=NOW):
    return [{"oid": order, "time": time * 1000} for order in range(count)]


class SelectionTests(unittest.TestCase):
    def test_leaderboard_filters_boundaries_and_ranks_by_risk_adjusted_roi(self):
        rows = [
            row(1), row(2, value=99_999), row(3, week=0), row(4, month=2.01),
            row(5, month=0), row(6, all_time=-0.01), row(7, day=-0.01, month=2),
            row(8, day=float("nan")), row(1, day=-0.9), {"ethAddress": "invalid"},
        ]
        ranked = ranked_candidates(rows)
        self.assertEqual([trader.wallet for trader in ranked], [wallet(1), wallet(7)])
        self.assertGreater(ranked[0].score, ranked[1].score)

    def test_fills_count_distinct_orders_inside_the_last_30_days(self):
        boundary = (NOW - 30 * DAY) * 1000
        events = fills(29) + [
            {"oid": "28", "time": NOW * 1000},
            {"oid": 29, "time": boundary},
            {"oid": 30, "time": boundary - 1},
            {"oid": 31, "time": NOW * 1000 + 1},
            {"oid": 32, "time": None},
        ]
        self.assertEqual(recent_orders(events, NOW), 30)

    def test_daily_refresh_keeps_prior_selection_until_ten_eligible_accounts_found(self):
        market = Mock()
        market.leaderboard.return_value = [row(i) for i in range(15)]
        market.fills.side_effect = lambda address: fills(29 if address == wallet(1) else 30)
        state = new_state()
        state["traders"] = [{"wallet": wallet(20)}]
        refresh_traders(market, state, NOW)
        self.assertEqual(state["traders"], [{"wallet": wallet(20)}])
        self.assertEqual(market.fills.call_count, 8)
        state = json.loads(json.dumps(state))
        refresh_traders(market, state, NOW + 300)
        expected = [wallet(i) for i in range(11) if i != 1]
        self.assertEqual([trader["wallet"] for trader in state["traders"]], expected)
        self.assertEqual(market.fills.call_count, 11)
        refresh_traders(market, state, NOW + 600)
        market.leaderboard.assert_called_once()
        self.assertEqual(market.fills.call_count, 11)

    def test_failed_account_stays_in_order_and_is_retried(self):
        market = Mock()
        market.leaderboard.return_value = [row(0), row(1)]
        market.fills.side_effect = [MarketDataError("HTTP 429"), fills(30, NOW), fills(30, NOW)]
        state = new_state()
        with self.assertLogs(level="WARNING"):
            refresh_traders(market, state, NOW)
        self.assertIsNone(state["selection_day"])
        refresh_traders(market, state, NOW + 300)
        self.assertEqual([trader["wallet"] for trader in state["traders"]], [wallet(0), wallet(1)])
        self.assertEqual([call.args[0] for call in market.fills.call_args_list],
                         [wallet(0), wallet(0), wallet(1)])

    def test_atr_uses_true_ranges_from_closed_consecutive_hours(self):
        hour = 3_600_000
        candles = [
            [index * hour, "100", "101", "99", "100", "1", (index + 1) * hour - 1]
            for index in range(16)
        ]
        candles[-1][2] = "1000"
        self.assertEqual(hourly_atr(candles, 15 * 3600), 2)
        candles[0][4] = "95"
        self.assertAlmostEqual(hourly_atr(candles, 15 * 3600), (6 + 13 * 2) / 14)
        self.assertIsNone(hourly_atr(candles[:5] + candles[6:], 15 * 3600))
