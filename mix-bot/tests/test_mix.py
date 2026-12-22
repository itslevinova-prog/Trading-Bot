from datetime import date, datetime
import json
from pathlib import Path
import sys
import unittest
from unittest import mock

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import book  # noqa: E402
import feeds  # noqa: E402
import report  # noqa: E402
import run  # noqa: E402
import signals  # noqa: E402

DAY = date(2026, 12, 22)


def frame(closes, last=DAY):
    index = pd.bdate_range(end=last, periods=len(closes))
    c = pd.Series(np.asarray(closes, float), index)
    o = c.shift(1).fillna(c.iloc[0])
    return pd.DataFrame({"Open": o, "High": np.maximum(o, c) + .1, "Low": np.minimum(o, c) - .05, "Close": c})


def uptrend(drops=0, n=300):
    up = list(100 * 1.001 ** np.arange(n - drops))
    return up + [up[-1] * .985 ** (i + 1) for i in range(drops)]


def feed(f, dividend=0.0):
    return {"raw": f, "adjusted": f, "yield": pd.Series(0.0, f.index).where(f.index != f.index[-1], dividend)}


class SignalTest(unittest.TestCase):
    def test_ladder_buys_steps_and_sells_all(self):
        close = [100, 98, 97.5, 96, 94, 92, 99, 99]
        entry = [False, True] + [True] * 6
        exit_ = [False] * 6 + [True, False]
        self.assertEqual(signals.ladder(close, entry, exit_), [0, 1, 1, 2, 3, 4, 0, 1])

    def test_ladder_gives_up_after_ten_days(self):
        held = signals.ladder([100.0] * 14, [False, True] + [False] * 12, [False] * 14)
        self.assertEqual(held, [0] + [1] * 10 + [0] * 3)

    def test_dips_are_bought_and_strength_is_not(self):
        self.assertEqual(signals.dip_share(frame(uptrend())).iloc[-1], 0)
        self.assertGreater(signals.dip_share(frame(uptrend(4))).iloc[-1], .3)
        self.assertLessEqual(signals.dip_share(frame(uptrend(9))).max(), 1)

    def test_night_needs_weak_close_and_uptrend(self):
        self.assertEqual(signals.night_share(frame(uptrend(1))).iloc[-1], 1)
        self.assertEqual(signals.night_share(frame(uptrend())).iloc[-1], 0)
        falling = frame(100 * .999 ** np.arange(300))
        self.assertEqual(signals.night_share(falling).iloc[-1], 0)

    def test_signals_ignore_the_future(self):
        f = frame(uptrend(4))
        self.assertAlmostEqual(signals.dip_share(f).iloc[-3], signals.dip_share(f.iloc[:-2]).iloc[-1])


class BookTest(unittest.TestCase):
    def balanced(self, account):
        """Every dollar of the balance belongs to a closed trade or an open position."""
        booked = sum(t["pnl"] for t in account["closed"]) + sum(p["pnl"] for b in ("dips", "night") for p in account[b].values())
        booked += sum(p["received"] - p["fee"] for p in account["funding"].values())
        self.assertAlmostEqual(account["balance"], book.START_BALANCE + booked, 6)

    def test_capital_is_never_used_twice(self):
        for w in book.ACCOUNTS.values():
            self.assertLessEqual((w["dips"] + w["night"] + w["claude"]) / 10 + w["funding"], 1 + 1e-9)

    def test_dip_in_steps(self):
        a, why = book.new_account("treffer"), {"SPY": "x"}
        book.trade_dips(a, 1, {"SPY": 100.0}, {"SPY": .5}, why)
        self.assertAlmostEqual(a["dips"]["SPY"]["cost"], 25_000 * 3 * .5)
        book.trade_dips(a, 2, {"SPY": 98.0}, {"SPY": 1.0}, why)
        self.balanced(a)
        book.trade_dips(a, 3, {"SPY": 101.0}, {"SPY": .25}, why)
        self.assertEqual(a["closed"], [])
        book.trade_dips(a, 4, {"SPY": 101.0}, {"SPY": 0.0}, why)
        self.assertEqual((len(a["closed"]), a["dips"]), (1, {}))
        self.assertGreater(a["closed"][0]["pnl"], 0)
        self.assertAlmostEqual(book.equity(a), a["balance"])
        self.balanced(a)

    def test_unchanged_votes_do_not_trade(self):
        a = book.new_account("treffer")
        book.trade_dips(a, 1, {"SPY": 100.0}, {"SPY": .5}, {"SPY": "x"})
        before = a["balance"]
        book.trade_dips(a, 2, {"SPY": 90.0}, {"SPY": .5}, {"SPY": "x"})
        self.assertEqual(a["balance"], before)
        self.assertAlmostEqual(book.equity(a), before - 375 * 10, 6)

    def test_night_financing_and_dividend(self):
        a = book.new_account("geld")
        book.open_night(a, 1, {"SPY": 100.0}, {"SPY": 1.0}, {"SPY": "x"})
        book.pay_financing(a, 3)
        book.pay_dividends(a, {"SPY": .003})
        book.close_night(a, 2, {"SPY": 99.7})
        size, trade = 50_000, a["closed"][0]
        self.assertAlmostEqual(trade["pnl"], -size * book.ETF_COST * (1 + .997) - size * .05 * 3 / 365, 4)
        self.balanced(a)

    def test_funding_earns_the_fee_not_the_price(self):
        a = book.new_account("treffer")
        book.trade_funding(a, 1, [("AAA", "x")], {}, {"AAA": (10.0, 10.0)})
        size = 25_000 * .7 * .75 / 10
        book.mark_funding(a, {"AAA": (20.0, 20.0)}, {"AAA": .01})
        self.assertAlmostEqual(a["funding"]["AAA"]["received"], size * .01)
        book.trade_funding(a, 2, [], {"AAA": "Schluss"}, {"AAA": (20.0, 20.0)})
        self.assertAlmostEqual(a["closed"][0]["pnl"], size * (.01 - 2 * book.FUNDING_COST))
        self.balanced(a)

    def test_funding_places_and_missing_quotes(self):
        a = book.new_account("treffer")
        quotes = {f"C{i}": (1.0, 1.0) for i in range(15)}
        book.trade_funding(a, 1, [("GONE", "x")] + [(c, "x") for c in quotes], {}, quotes)
        self.assertEqual(len(a["funding"]), book.FUNDING_PLACES)

    def test_claude_trades_only_where_wanted(self):
        t = {"side": "short", "entry": 100.0, "exit": 99.0, "entry_ts": 1, "exit_ts": 2, "reason": "x"}
        a, b = book.new_account("treffer"), book.new_account("geld")
        book.add_claude(a, [t])
        book.add_claude(b, [t])
        self.assertEqual(a["closed"], [])
        self.assertAlmostEqual(b["closed"][0]["pnl"], 75_000 * (.01 - book.FUTURE_FEE))


class RunTest(unittest.TestCase):
    def setUp(self):
        self.now = run.session_end(DAY) + 7200
        self.days = {s: feed(frame(uptrend(4))) for s in signals.ETFS}

    def us(self, state, now=None, bars=None):
        with mock.patch.object(feeds, "daily", return_value=self.days), mock.patch.object(feeds, "minutes", return_value=bars or {s: {} for s in signals.ETFS}), \
                mock.patch.object(run.market, "download", return_value={"nq": []}):
            run.check_us(state, now or self.now)

    def test_session_end(self):
        hour = lambda d: datetime.fromtimestamp(run.session_end(d), run.NEW_YORK).hour  # noqa: E731
        self.assertEqual([hour(d) for d in (DAY, date(2026, 12, 24), date(2026, 11, 26), date(2026, 11, 27), date(2027, 7, 2))], [16, 13, 16, 13, 16])

    def test_session_is_processed_once_and_only_when_finished(self):
        state = run.new_state()
        self.us(state, run.session_end(DAY) + 60)
        self.assertIsNone(state["last_day"])
        self.us(state)
        self.assertEqual(state["last_day"], str(DAY))
        self.assertEqual(set(state["accounts"]["treffer"]["dips"]), set(signals.ETFS))
        copy = json.dumps(state)
        self.us(state)
        self.assertEqual(json.dumps(state), copy)

    def test_fill_is_five_minutes_after_the_close(self):
        state, ts = run.new_state(), run.session_end(DAY)
        self.us(state, bars={s: {ts: 1.0, ts + 300: 77.0, ts + 360: 2.0} for s in signals.ETFS})
        self.assertEqual(state["accounts"]["treffer"]["dips"]["SPY"]["mark"], 77.0)

    def test_stop_file_opens_nothing(self):
        state = run.new_state()
        with mock.patch.object(feeds, "daily", return_value=self.days), mock.patch.object(feeds, "minutes", return_value={s: {} for s in signals.ETFS}), \
                mock.patch.object(run.market, "download", return_value={"nq": []}):
            run.check_us(state, self.now, kill=True)
        self.assertTrue(all(not a["dips"] and not a["night"] for a in state["accounts"].values()))

    def funding(self, state, now, daily, quotes):
        with mock.patch.object(feeds, "crypto", return_value=quotes), mock.patch.object(feeds, "funding", side_effect=lambda c, a, b: (daily[c] * (b - a) / feeds.DAY, 168)):
            run.check_funding(state, now)

    def test_funding_enters_high_rates_and_leaves(self):
        state, quote = run.new_state(), {"spot": 10.0, "perp": 10.0, "volume": 5e6}
        quotes = {"AAA": quote, "LOW": quote, "THIN": quote | {"volume": 10}, "CHEAP": quote | {"perp": 9.85}}
        rates = {"AAA": .002, "LOW": .0004, "THIN": .01, "CHEAP": .01}
        self.funding(state, self.now, rates, quotes)
        a = state["accounts"]["treffer"]
        self.assertEqual(list(a["funding"]), ["AAA"])
        self.funding(state, self.now + 60, rates, quotes)           # same day: nothing happens
        self.assertEqual(a["funding"]["AAA"]["received"], 0)
        self.funding(state, self.now + feeds.DAY, rates | {"AAA": -.001}, quotes)
        self.assertEqual((a["funding"], len(a["closed"])), ({}, 1))

    def test_failed_download_changes_nothing(self):
        with mock.patch.object(run, "save"), mock.patch.object(feeds, "daily", side_effect=feeds.FeedError("x")), mock.patch.object(feeds, "crypto", side_effect=feeds.FeedError("x")):
            state = run.run(Path("unused"), self.now)
        self.assertEqual(state["notes"], ["US-Teil", "Funding"])
        self.assertEqual([book.equity(a) for a in state["accounts"].values()], [book.START_BALANCE] * 2)
        self.assertIn("fehlten Kursdaten", report.render(state))

    def test_report_explains_positions_and_trades(self):
        state = run.new_state()
        self.us(state)
        text = report.render(state)
        self.assertIn("Claude Treffer Bot", text)
        self.assertIn("4 Minustage in Folge", text)
        for a in state["accounts"].values():
            book.close_night(a, self.now, {s: 200.0 for s in signals.ETFS})
        self.assertIn("US-Nacht · **SPY** Long", report.render(state))

    def test_spot_symbol(self):
        self.assertEqual(feeds.spot_symbol("kPEPE"), ("PEPEUSDT", 1000.0))
        self.assertEqual(feeds.spot_symbol("BTC"), ("BTCUSDT", 1.0))


if __name__ == "__main__":
    unittest.main()
