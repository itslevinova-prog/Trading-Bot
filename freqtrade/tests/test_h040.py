"""Check that H-040 uses only closed, timestamp-matched candles."""

import sys
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest
from freqtrade.persistence import Trade

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "user_data" / "strategies"))

from H_040 import H_040  # noqa: E402

PAIR = "ETH/USDT"
SIGNAL = pd.Timestamp("2022-01-21 13:00", tz="UTC")
ENTRY = datetime(2022, 1, 21, 14, tzinfo=UTC)


def strategy(variant="v1"):
    instance = H_040({"dry_run": True, "lab_sizing": "score", "lab_variant": variant})
    instance.bot_start()
    return instance


def candles():
    dates = pd.date_range("2022-01-01", "2022-01-23", freq="h", tz="UTC")
    close = pd.Series(range(len(dates))) * 0.1 + 100
    frame = pd.DataFrame({"date": dates, "open": close - 0.1, "high": close + 0.5,
                          "low": close - 0.5, "close": close, "volume": 100.0})
    frame.loc[frame["date"] == SIGNAL, "volume"] = 200
    frame.loc[frame["date"] == SIGNAL + pd.Timedelta(days=1), "volume"] = 900
    return frame


def analyze(instance, market, btc):
    instance.dp = SimpleNamespace(get_pair_dataframe=lambda pair, timeframe: btc)
    metadata = {"pair": PAIR}
    analyzed = instance.populate_indicators(market.copy(), metadata)
    return instance.populate_entry_trend(analyzed, metadata).set_index("date")


def test_session_median_uses_twenty_prior_matching_hours():
    instance = strategy()
    frame = candles()
    full = analyze(instance, frame, frame)
    past = frame.loc[frame["date"] <= SIGNAL]
    truncated = analyze(instance, past, past)
    assert pd.isna(full.loc[SIGNAL - pd.Timedelta(days=1), "session_median"])
    assert full.loc[SIGNAL, "session_median"] == 100
    assert full.loc[SIGNAL, "enter_long"] == 1
    assert pd.isna(full.loc[SIGNAL + pd.Timedelta(hours=1), "enter_long"])
    pd.testing.assert_series_equal(full.loc[SIGNAL], truncated.loc[SIGNAL])

    missing = frame.loc[frame["date"] != SIGNAL - pd.Timedelta(days=3)]
    assert pd.isna(analyze(instance, missing, frame).loc[SIGNAL, "enter_long"])

    flat_volume = frame.copy()
    flat_volume.loc[flat_volume["date"] == SIGNAL, "volume"] = 100
    assert pd.isna(analyze(instance, flat_volume, frame).loc[SIGNAL, "enter_long"])


def test_btc_filter_fails_closed_on_a_crash_or_missing_candle():
    instance = strategy()
    frame = candles()
    btc = frame.copy()
    btc.loc[btc["date"] == SIGNAL, "close"] = 100
    for data in (btc, frame.loc[frame["date"] != SIGNAL], frame.iloc[:0]):
        result = analyze(instance, frame, data)
        assert pd.isna(result.loc[SIGNAL, "enter_long"])


def test_exact_stop_distance_uses_the_fill_rate():
    instance = strategy()
    candle = pd.Series({"lab_stop_pct": 0.02, "lab_stop_abs": 2.0})
    instance._closed_candle = lambda pair, now: candle
    trade = SimpleNamespace(open_date_utc=ENTRY, open_rate=110.0, leverage=1.0)
    assert instance._stop_distance(candle, trade.open_rate) == pytest.approx(2 / 110)
    assert instance.custom_stoploss(PAIR, trade, ENTRY, 120.0, 0.08, False) == pytest.approx(1 - 108 / 120)


def test_session_exit_in_both_variants_and_after_an_outage():
    trade = SimpleNamespace(open_date_utc=ENTRY)
    for variant, hour in (("v1", 20), ("v2", 21)):
        instance = strategy(variant)
        assert instance.custom_exit(PAIR, trade, ENTRY.replace(hour=hour - 1, minute=59), 100, 0) is None
        reason = f"h040_session_end_{hour}"
        assert instance.custom_exit(PAIR, trade, ENTRY.replace(hour=hour), 100, 0) == reason
        next_day = ENTRY.replace(day=22, hour=1)
        assert instance.custom_exit(PAIR, trade, next_day, 100, 0) == reason


def test_duplicate_entry_is_blocked_after_a_trade_has_closed(monkeypatch):
    instance = strategy()

    def same_day_trades(**filters):
        assert filters["pair"] == PAIR
        assert filters["open_date"] < ENTRY.replace(hour=0)
        return [SimpleNamespace(is_open=False)]

    monkeypatch.setattr(Trade, "get_trades_proxy", same_day_trades)
    assert instance._entry_limit(PAIR, ENTRY, "long", None, 1000, 100) == 0
    assert instance._entry_limit(PAIR, ENTRY.replace(hour=15), "long", None, 1000, 100) == 0


def test_trade_journal_records_signal_values_stake_and_exact_stop():
    instance = strategy()
    frame = candles()
    signal = analyze(instance, frame, frame).loc[SIGNAL]
    signal["date"] = SIGNAL
    instance._closed_candle = lambda pair, now: signal
    instance._portfolio = lambda now: (10000, 1250)
    journal = {}
    trade = SimpleNamespace(
        entry_side="buy", open_date_utc=ENTRY, open_rate=150, stake_amount=1250,
        get_custom_data=journal.get, set_custom_data=journal.__setitem__,
    )
    instance.order_filled(PAIR, trade, SimpleNamespace(ft_order_side="buy"), ENTRY)
    entry = journal["lab_entry"]
    assert all(rule["ok"] for rule in entry["rules"])
    assert entry["rules"][2]["value"] == "2.0×"
    assert entry["stopPrice"] == pytest.approx(150 - signal["lab_stop_abs"])
    assert entry["riskUsdt"] == pytest.approx(1250 * signal["lab_stop_abs"] / 150)
    assert entry["stake"] == 1250
    assert entry["sizing"] == "score"
