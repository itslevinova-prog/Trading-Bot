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
import panic  # noqa: E402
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
        booked = sum(t["pnl"] for t in account["closed"]) + sum(p["pnl"] for b in ("dips", "night", "coins") for p in account[b].values())
        booked += sum(p["received"] - p["fee"] for p in account["funding"].values())
        self.assertAlmostEqual(account["balance"], book.START_BALANCE + booked, 6)

    def test_capital_is_never_used_twice(self):
        for w in book.ACCOUNTS.values():
            self.assertLessEqual((w["dips"] + w["night"] + w["claude"]) / 10 + (w.get("coins", 0) + w.get("panic", 0)) / 3 + w["funding"], 1 + 1e-9)
        self.assertEqual(book.COIN_PLACES, signals.COINS)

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
        with mock.patch.object(run, "save"), mock.patch.object(feeds, "daily", side_effect=feeds.FeedError("x")), mock.patch.object(feeds, "crypto", side_effect=feeds.FeedError("x")), mock.patch.object(feeds, "perps", side_effect=feeds.FeedError("x")):
            state = run.new_state() | {"panic_until": self.now - 86_400}
            with mock.patch.object(run, "load", return_value=state):
                state = run.run(Path("unused"), self.now)
        self.assertEqual(state["notes"], ["US-Teil", "Funding", "Krypto-Rücksetzer", "Panik-Käufe"])
        self.assertEqual([book.equity(a) for a in state["accounts"].values()], [book.START_BALANCE] * 5)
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

    def test_nasdaq_account_only_holds_qqq(self):
        state = run.new_state()
        self.us(state)
        a = state["accounts"]["nasdaq"]
        self.assertEqual((set(a["dips"]), a["night"], a["funding"]), ({"QQQ"}, {}, {}))
        self.assertAlmostEqual(a["dips"]["QQQ"]["cost"], 25_000 * 3 * a["dips"]["QQQ"]["share"], 6)
        self.assertEqual(state["accounts"]["krypto"]["dips"], {})

    def coins(self, state, now, drops, listed=None, **options):
        end = pd.Timestamp(datetime.fromtimestamp(now, run.timezone.utc).date()) - pd.Timedelta(days=1)
        def candles(coin, _):
            f = frame(uptrend(drops if coin == "C1" else 0))
            f.index = pd.date_range(end=end, periods=len(f))
            return f.assign(Volume=1e6)
        listed = listed or {c: {"perp": 100.0, "volume": 1e7} for c in ["BTC", "PAXG"] + [f"C{i}" for i in range(60)]}
        with mock.patch.object(feeds, "perps", return_value=listed), mock.patch.object(feeds, "candles", side_effect=candles), mock.patch.object(feeds, "funding", return_value=(.001, 24)):
            run.check_coins(state, now, **options)
        return listed

    def test_coin_dip_is_bought_held_and_sold(self):
        with mock.patch.object(signals, "COINS", 100):
            state = run.new_state()
            listed = self.coins(state, self.now, 6)
            a = state["accounts"]["krypto"]
            self.assertEqual(list(a["coins"]), ["C1"])
            self.assertIn("Bitcoin", a["coins"]["C1"]["reason"])
            self.assertTrue(all(not state["accounts"][k]["coins"] for k in ("treffer", "geld", "nasdaq")))
            paid, size = a["balance"], a["coins"]["C1"]["cost"]
            self.coins(state, self.now + 60, 0)                       # same day: nothing happens
            self.assertEqual(a["balance"], paid)
            listed["C1"]["perp"] = 110.0
            self.coins(state, self.now + feeds.DAY, 0, listed)
        self.assertEqual((a["coins"], len(a["closed"])), ({}, 1))
        self.assertAlmostEqual(a["closed"][0]["pnl"], size * (.1 - .001 - book.COIN_COST * 2.1), 6)
        self.assertIn("Krypto-Rücksetzer · **C1** Long", report.render(state))

    def test_coin_that_disappears_is_closed_at_the_last_price(self):
        with mock.patch.object(signals, "COINS", 100):
            state = run.new_state()
            listed = self.coins(state, self.now, 6)
            del listed["C1"]
            self.coins(state, self.now + feeds.DAY, 6, listed)
        a = state["accounts"]["krypto"]
        self.assertEqual((a["coins"], a["closed"][0]["exit"]), ({}, 100.0))

    def test_no_coin_entries_while_bitcoin_falls(self):
        f = {c: frame(uptrend(6)) for c in ("AAA", "BBB")}
        volume = pd.DataFrame({c: 1e6 for c in f}, f["AAA"].index)
        up, down = frame(uptrend()).Close, frame(100 * .999 ** np.arange(300)).Close
        self.assertGreater(signals.coin_shares(f, volume, up)["AAA"].iloc[-1], 0)
        self.assertEqual(signals.coin_shares(f, volume, down), {})
        self.assertNotIn("PAXG", signals.coin_shares({"PAXG": f["AAA"]}, volume.rename(columns={"AAA": "PAXG"}), up))

    def test_older_state_gets_the_new_accounts(self):
        import tempfile
        state = run.new_state()
        for name in run.ADDED:
            del state["accounts"][name]
        for a in state["accounts"].values():
            del a["coins"], a["since"], a["panic"]
        del state["coins_day"], state["coins_paid_until"], state["panic_until"], state["panic_legs"]
        state["accounts"]["geld"]["balance"] = 26_000.0
        state["accounts"]["geld"]["weights"] = {"dips": 1.0}
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "state.json").write_text(json.dumps(state), encoding="utf-8")
            loaded = run.load(Path(folder))
        self.assertEqual(list(loaded["accounts"]), list(book.ACCOUNTS))
        self.assertEqual(loaded["accounts"]["geld"]["weights"], book.ACCOUNTS["geld"])
        self.assertEqual((loaded["accounts"]["geld"]["balance"], loaded["accounts"]["nasdaq"]["balance"]), (26_000.0, book.START_BALANCE))
        report.render(loaded | {"last_check": self.now})

    def test_spot_symbol(self):
        self.assertEqual(feeds.spot_symbol("kPEPE"), ("PEPEUSDT", 1000.0))
        self.assertEqual(feeds.spot_symbol("BTC"), ("BTCUSDT", 1.0))


class DailyBarTest(unittest.TestCase):
    """Yahoo returned the session of 22.12.2026 without a close; the bot then skipped the whole day."""

    def bars(self):
        index = pd.bdate_range(end="2026-12-22", periods=300)
        frame = pd.DataFrame({"Open": 100.0, "High": 101.0, "Low": 99.0, "Close": 100.5, "Adj Close": 100.0}, index)
        frame.loc[index[-1], ["Close", "Adj Close"]] = float("nan")
        return pd.concat({"SPY": frame}, axis=1)

    def test_missing_last_close_comes_from_the_quote(self):
        with mock.patch.object(feeds, "yahoo", return_value=self.bars()), mock.patch.object(feeds, "closing_price", return_value=101.5) as quote:
            days = feeds.daily(["SPY"])["SPY"]
        self.assertEqual(quote.call_args.args[1], date(2026, 12, 22))
        last = days["raw"].iloc[-1]
        self.assertEqual((str(days["raw"].index[-1].date()), last.Close, last.High), ("2026-12-22", 101.5, 101.5))
        self.assertAlmostEqual(days["adjusted"].iloc[-1].Close, 101.5)

    def test_unknown_close_is_reported_not_skipped(self):
        with mock.patch.object(feeds, "yahoo", return_value=self.bars()), mock.patch.object(feeds, "closing_price", return_value=None):
            with self.assertRaises(feeds.FeedError):
                feeds.daily(["SPY"])

    def test_complete_bars_need_no_quote(self):
        bars = self.bars().ffill()
        with mock.patch.object(feeds, "yahoo", return_value=bars), mock.patch.object(feeds, "closing_price") as quote:
            feeds.daily(["SPY"])
        quote.assert_not_called()


class PanicTest(unittest.TestCase):
    START = 1_800_000_000

    def bars(self, crash_at=2_200, fall=.15, back=.1, n=2_600):
        """Quiet market, a crash within one hour, then a slow recovery."""
        rng = np.random.default_rng(1)
        steps = rng.normal(0, .0005, n)
        steps[crash_at:crash_at + 12] = np.log(1 - fall) / 12
        steps[crash_at + 12:crash_at + 72] = np.log(1 + back) / 60
        close = 100 * np.exp(np.cumsum(steps))
        start = np.r_[100, close[:-1]]
        return panic.frame(pd.DataFrame({"Open": start, "High": np.maximum(start, close), "Low": np.minimum(start, close), "Close": close},
                                        range(self.START, self.START + n * 300, 300)))

    def events(self, f, legs=None, start=None, end=None):
        return panic.all_events({"AAA": f}, {} if legs is None else legs, start or self.START, end or int(f.index[-1]))

    def test_buys_after_the_fall_and_sells_both_halves_at_their_goal(self):
        f = self.bars()
        events = self.events(f)
        self.assertEqual([e[1] for e in events], [True, True, False, False])
        signal = int(np.flatnonzero(panic.signal(f))[0])
        self.assertEqual(events[0][0], int(f.index[signal + 2]))                 # five minutes after the signal bar has closed
        self.assertGreaterEqual(events[0][5], .10)
        self.assertEqual([e[4] for e in events[2:]], ["25% des Absturzes aufgeholt", "50% des Absturzes aufgeholt"])
        a = book.new_account("tag")
        book.trade_panic(a, events)
        self.assertEqual((a["panic"], len(a["closed"])), ({}, 2))
        self.assertAlmostEqual(a["balance"], book.START_BALANCE + sum(t["pnl"] for t in a["closed"]), 6)
        self.assertGreater(a["balance"], book.START_BALANCE)

    def test_no_recovery_is_closed_after_twelve_hours(self):
        events = self.events(self.bars(back=0.0))
        self.assertEqual({e[4] for e in events if not e[1]}, {"nach 12 Stunden geschlossen"})
        self.assertEqual({e[0] for e in events if not e[1]}.pop() - events[0][0], 12 * 3600)

    def test_small_falls_are_ignored(self):
        self.assertEqual(self.events(self.bars(fall=.08)), [])

    def test_result_does_not_depend_on_the_run_times(self):
        f, legs, got, t = self.bars(), {}, [], self.START
        while t < f.index[-1]:
            end = min(int(f.index[-1]), t + 7 * 300)
            got += self.events(f.loc[:end], legs, t, end)
            t = end
        self.assertEqual(got, self.events(f))

    def test_account_is_never_overfilled(self):
        a = book.new_account("tag")
        book.trade_panic(a, [(1, True, f"C{i}|0.25", 10.0, 11.0, .12, 30) for i in range(100)])
        self.assertLessEqual(sum(p["size"] for p in a["panic"].values()), 2 * book.equity(a) * 1.001)
        self.assertGreater(len(a["panic"]), 75)
        b = book.new_account("krypto")
        book.trade_panic(b, [(1, True, "C|0.25", 10.0, 11.0, .12, 30)])
        self.assertEqual(b["panic"], {})

    def test_deeper_and_broader_falls_get_more_money(self):
        self.assertAlmostEqual(panic.weight(.12, 10), 1.0)
        self.assertAlmostEqual(panic.weight(.18, 10), 1.5)
        self.assertAlmostEqual(panic.weight(.60, 10), 2.5)
        self.assertAlmostEqual(panic.weight(.12, 2), 0.5)
        a, f = book.new_account("tag"), self.bars()
        both = panic.all_events({c: f for c in ("AAA", "BBB", "CCC")}, {}, self.START, int(f.index[-1]))
        self.assertEqual({e[6] for e in both if e[1]}, {3})
        self.assertEqual({e[6] for e in self.events(f) if e[1]}, {1})
        book.trade_panic(a, [e for e in both if e[1]][:1])
        size, fall = next(iter(a["panic"].values()))["size"], both[0][5]
        self.assertAlmostEqual(size, book.START_BALANCE * book.PANIC_HALF * fall / .12)

    def test_live_run_replays_and_reports(self):
        f = self.bars()
        rows = [(int(t), *r) for t, r in zip(f.index, f.to_numpy())]
        now = int(f.index[2_230]) + 300
        state = run.new_state()
        with mock.patch.object(feeds, "perps", return_value=dict.fromkeys(panic.COINS)), \
                mock.patch.object(feeds, "five_minutes", side_effect=lambda c, start, now: [r for r in rows if start <= r[0] <= now - 300]):
            run.check_panic(state, now - 100 * 300)
            self.assertEqual(state["accounts"]["tag"]["panic"], {})               # the first run never looks back
            run.check_panic(state, now)
            held = state["accounts"]["tag"]["panic"]
            self.assertGreater(len(held), 25)
            state = json.loads(json.dumps(state))
            self.assertIn("Panik-Kauf", report.render(state | {"last_check": now}))
            run.check_panic(state, int(f.index[-1]) + 300)
        a = state["accounts"]["tag"]
        self.assertEqual(a["panic"], {})
        self.assertTrue(all(t["pnl"] > 0 for t in a["closed"]))
        self.assertIn("Panik-Käufe (Krypto)", report.render(state | {"last_check": now}))


if __name__ == "__main__":
    unittest.main()
