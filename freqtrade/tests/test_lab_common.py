"""Offline tests for the shared Freqtrade strategy hooks."""

import json
import sys
from datetime import UTC, datetime, timedelta
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

USER_DATA = Path(__file__).resolve().parents[1] / "user_data"
sys.path.insert(0, str(USER_DATA / "strategies"))

from lab_common import DAY_STOP_KEY, PROFILES, LabStrategy, Trade, position_size


PAIR = "BTC/USDT"
ENTRY_TIME = datetime(2023, 6, 2, 12, tzinfo=UTC)
MIDNIGHT = ENTRY_TIME.replace(hour=0)


class StubStrategy(LabStrategy):
    timeframe = "15m"

    def populate_indicators(self, dataframe, metadata):
        return dataframe


def strategy(**settings):
    instance = StubStrategy({"dry_run": True, "stake_currency": "USDT", **settings})
    instance.bot_start()
    instance.wallets = SimpleNamespace(get_free=lambda currency: 10000)
    instance.dp = SimpleNamespace(
        get_analyzed_dataframe=lambda pair, timeframe: (pd.DataFrame(), None)
    )
    return instance


def set_trades(monkeypatch, opened=(), closed=(), use_db=False):
    def get_trades(*, is_open, close_date=None):
        return list(opened) if is_open else [
            trade for trade in closed if trade.close_date_utc > close_date
        ]

    monkeypatch.setattr(Trade, "use_db", use_db)
    monkeypatch.setattr(Trade, "get_trades_proxy", get_trades)


def stake(instance, at=ENTRY_TIME, minimum=None, maximum=10000):
    return instance.custom_stake_amount(
        PAIR, at, 100, 500, minimum, maximum, 1.0, "test", "long"
    )


def trade(*, opened_at=ENTRY_TIME, closed_at=None, realized=0.0, mark=0.0, cache=None):
    cache = {} if cache is None else cache
    return SimpleNamespace(
        pair=PAIR,
        amount=10,
        stake_amount=1000,
        nr_of_successful_entries=1,
        open_date_utc=opened_at,
        date_entry_fill_utc=opened_at,
        close_date_utc=closed_at,
        close_profit_abs=realized,
        calculate_profit=lambda rate: SimpleNamespace(profit_abs=mark),
        get_custom_data=cache.get,
        set_custom_data=cache.__setitem__,
    )


def mark_prices(instance, *candles):
    frame = pd.DataFrame(candles, columns=["date", "close", "lab_score"])
    instance.dp.get_analyzed_dataframe = lambda pair, timeframe: (frame, None)


@pytest.mark.parametrize("name,max_positions", [("vorsichtig", 2), ("normal", 3), ("aggressiv", 4)])
def test_profile_overlay(name, max_positions):
    overlay = json.loads((USER_DATA / f"config.profile-{name}.json").read_text())
    instance = strategy(**overlay)
    assert instance.lab_profile is PROFILES[name]
    assert instance.lab_profile.max_positions == overlay["max_open_trades"] == max_positions
    assert instance.lab_sizing == "fixed"


@pytest.mark.parametrize("score,expected", [(0, 2500), (1, 3750), (2, 5000), (3, 7500)])
def test_score_multipliers_and_fixed_mode(score, expected):
    profile = PROFILES["normal"]
    assert position_size(profile, score, "score", 10000, 0, 0.02, None, 10000) == expected
    assert position_size(profile, score, "fixed", 10000, 0, 0.02, None, 10000) == 2500


def test_max_risk_exposure_market_size_and_minimum_order():
    profile = PROFILES["vorsichtig"]
    assert position_size(profile, 3, "score", 10000, 0, 0.02, None, 10000) == 2500
    assert position_size(profile, 3, "score", 10000, 4800, 0.02, 100, 5000) == 200
    assert position_size(profile, 3, "score", 10000, 4800, 0.02, 100, 125) == 125
    assert position_size(profile, 3, "score", 10000, 4800, 0.02, 201, 5000) == 0
    assert position_size(profile, 3, "score", 10000, 5300, 0.02, None, 5000) == 0


def test_scores_only_use_closed_entry_candle_and_reject_invalid_values(monkeypatch):
    set_trades(monkeypatch)
    instance = strategy(lab_sizing="score")
    elapsed = timedelta(minutes=15)
    mark_prices(instance, (ENTRY_TIME - elapsed, 100, 2), (ENTRY_TIME, 101, 3))
    assert stake(instance) == 5000
    mark_prices(instance, (ENTRY_TIME - elapsed, 100, 2.5))
    assert stake(instance) == 0
    mark_prices(instance, (ENTRY_TIME, 101, 3))
    assert stake(instance) == 0


def test_entry_confirmation_and_pending_positions(monkeypatch):
    set_trades(monkeypatch)
    instance = strategy(lab_profile="vorsichtig")
    assert instance.confirm_trade_entry(PAIR, "market", 12.5, 100, "GTC", ENTRY_TIME, None, "long")
    assert not instance.confirm_trade_entry(PAIR, "market", 12.6, 100, "GTC", ENTRY_TIME, None, "long")
    assert not instance.confirm_trade_entry(PAIR, "market", 12, 100, "GTC", ENTRY_TIME, None, "short")
    pending = trade()
    pending.amount = 0
    pending.nr_of_successful_entries = 0
    set_trades(monkeypatch, opened=[pending, pending])
    assert stake(instance) == 0


def test_closed_and_open_loss_trigger_a_latched_utc_day_stop(monkeypatch):
    instance = strategy()
    closed = trade(closed_at=ENTRY_TIME, realized=-120)
    open_trade = trade(mark=-80)
    set_trades(monkeypatch, opened=[open_trade], closed=[closed])
    mark_prices(instance, (ENTRY_TIME - timedelta(minutes=15), 96, 0))
    instance.wallets.get_free = lambda currency: 8880
    assert stake(instance) == 0
    assert instance._day_locked
    set_trades(monkeypatch)
    assert stake(instance, ENTRY_TIME + timedelta(hours=1)) == 0
    assert stake(instance, MIDNIGHT + timedelta(days=1)) == 2220


def test_overnight_position_uses_only_todays_change(monkeypatch):
    instance = strategy()
    overnight = trade(opened_at=MIDNIGHT - timedelta(hours=2))
    overnight.calculate_profit = lambda rate: SimpleNamespace(profit_abs=rate - 1000)
    set_trades(monkeypatch, opened=[overnight])
    instance.wallets.get_free = lambda currency: 9000
    mark_prices(instance, (MIDNIGHT - timedelta(minutes=15), 620, 0),
                (ENTRY_TIME - timedelta(minutes=15), 630, 0))
    assert stake(instance) == pytest.approx(2407.5)
    mark_prices(instance, (MIDNIGHT - timedelta(minutes=15), 620, 0))
    assert stake(instance) == 0
    assert not instance._day_locked


def test_daily_latch_restored_after_restart(monkeypatch):
    day = ENTRY_TIME.date().isoformat()
    closed = trade(closed_at=ENTRY_TIME, realized=-300)
    set_trades(monkeypatch, closed=[closed], use_db=True)
    original = strategy()
    original.wallets.get_free = lambda currency: 9700
    assert stake(original) == 0
    assert closed.get_custom_data(DAY_STOP_KEY) == day
    closed.close_profit_abs = -50
    assert stake(strategy()) == 0


def test_flat_window_and_time_stop_use_utc(monkeypatch):
    set_trades(monkeypatch)
    instance = strategy(lab_flat_daily=True, lab_max_hold_minutes=120)
    opened = trade()
    assert instance.custom_exit(PAIR, opened, ENTRY_TIME + timedelta(minutes=119), 100, 0) is None
    assert instance.custom_exit(PAIR, opened, ENTRY_TIME + timedelta(minutes=120), 100, 0) == "lab_time_stop"

    cutoff = MIDNIGHT + timedelta(hours=23, minutes=45)
    recent = trade(opened_at=cutoff - timedelta(minutes=1))
    assert instance.custom_exit(PAIR, recent, cutoff - timedelta(seconds=1), 100, 0) is None
    assert instance.custom_exit(PAIR, recent, cutoff, 100, 0) == "lab_flat_utc"
    assert stake(instance, cutoff) == 0
    assert stake(instance, MIDNIGHT + timedelta(days=1)) == 2500


def test_refuses_unsafe_profile_configuration():
    with pytest.raises(ValueError, match="spot dry-run"):
        strategy(dry_run=False)
    with pytest.raises(ValueError, match="spot dry-run"):
        strategy(trading_mode="futures")
    with pytest.raises(ValueError, match="lab_sizing"):
        strategy(lab_sizing="other")
    with pytest.raises(ValueError, match="positive integer"):
        strategy(lab_max_hold_minutes=0)


def mark_stops(instance, *candles):
    frame = pd.DataFrame(candles, columns=["date", "close", "lab_score", "lab_stop_pct"])
    instance.dp.get_analyzed_dataframe = lambda pair, timeframe: (frame, None)


def test_planned_stop_distance_sizes_the_position(monkeypatch):
    set_trades(monkeypatch)
    instance = strategy()
    instance.stoploss = -0.10
    signal = ENTRY_TIME - timedelta(minutes=15)
    # 0.5 % risk with a planned 4 % stop: 10000 * 0.005 / 0.04 = 1250.
    mark_stops(instance, (signal, 100, 0, 0.04))
    assert stake(instance) == pytest.approx(1250)
    # Without the column the hard stoploss decides: 10000 * 0.005 / 0.10 = 500.
    mark_prices(instance, (signal, 100, 0))
    assert stake(instance) == pytest.approx(500)


@pytest.mark.parametrize("value", [0, -0.01, 0.11, float("nan"), True])
def test_invalid_planned_stop_blocks_the_entry(monkeypatch, value):
    set_trades(monkeypatch)
    instance = strategy()
    instance.stoploss = -0.10
    mark_stops(instance, (ENTRY_TIME - timedelta(minutes=15), 100, 0, value))
    assert stake(instance) == 0


def test_custom_stoploss_applies_planned_stop_from_open():
    instance = strategy()
    instance.stoploss = -0.10
    signal = ENTRY_TIME - timedelta(minutes=15)
    mark_stops(instance, (signal, 100, 0, 0.04))
    open_trade = SimpleNamespace(open_date_utc=ENTRY_TIME, leverage=1.0)
    # At entry price the stop sits 4 % below the open rate.
    assert instance.custom_stoploss(PAIR, open_trade, ENTRY_TIME, 100, 0.0, False) == pytest.approx(0.04)
    # 10 % in profit: the same absolute stop (96) is 12.7 % below 110.
    assert instance.custom_stoploss(PAIR, open_trade, ENTRY_TIME, 110, 0.10, False) == pytest.approx(
        1 - 96 / 110
    )
    mark_prices(instance, (signal, 100, 0))
    assert instance.custom_stoploss(PAIR, open_trade, ENTRY_TIME, 100, 0.0, False) is None
