"""H-032 Kapitulations-Rebound: buy rare panic crashes after a 5m reversal (Issue #56)."""

import numpy as np
import pandas as pd
from freqtrade.strategy import merge_informative_pair

from lab_common import LabStrategy
from lab_research import CrossPairCache, cross_pairs, atr, load_universe, rsi, universe_mask

VARIANTS = {
    "v1": {"atr_mult": 3.0, "rsi_max": 15.0},
    "v2": {"atr_mult": 4.0, "rsi_max": 10.0},
}
UNIVERSE_TOP = 40
ARM_CANDLES_5M = 12  # a 15m crash signal stays armed for one hour of 5m candles


def crash_features(df15: pd.DataFrame, atr_mult: float, rsi_max: float) -> pd.DataFrame:
    out = pd.DataFrame({"date": df15["date"]})
    atr15 = atr(df15)
    base_atr = atr15.shift(4)  # volatility before the crash window
    drops = pd.concat([df15["close"] - df15["close"].shift(k) for k in range(1, 5)], axis=1)
    out["crash_drop"] = drops.min(axis=1)
    median_vol = df15["volume"].shift(1).rolling(96, min_periods=48).median()
    out["vol_ratio"] = df15["volume"] / median_vol
    out["rsi"] = rsi(df15["close"])
    out["ret_24h"] = df15["close"] / df15["close"].shift(96) - 1
    out["crash"] = (
        (out["crash_drop"] <= -atr_mult * base_atr)
        & (out["vol_ratio"] >= 5)
        & (out["rsi"] < rsi_max)
        & (out["ret_24h"] > -0.35)
    )
    out["crash_low"] = df15["low"].rolling(4).min()
    out["pre_high"] = df15["high"].rolling(5).max()
    out["atr15"] = atr15
    out["ret_1h"] = df15["close"] / df15["close"].shift(4) - 1
    return out


class H_032(LabStrategy):
    timeframe = "5m"
    informative_timeframe = "15m"
    stoploss = -0.25
    minimal_roi = {"0": 100.0}
    startup_candle_count = 1200
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        self.config.setdefault("lab_max_hold_minutes", 360)
        super().bot_start(**kwargs)
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-032 variant {variant}")
        self.params = VARIANTS[variant]
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def informative_pairs(self):
        pairs = cross_pairs(self)
        return [(pair, self.informative_timeframe) for pair in set(pairs) | {"BTC/USDT"}]

    def _features(self, pair: str) -> pd.DataFrame:
        df15 = self.dp.get_pair_dataframe(pair, self.informative_timeframe)
        if df15 is None or df15.empty:
            return pd.DataFrame()
        key = (pair, df15["date"].iloc[-1], len(df15))
        return self.cache.get(key, lambda: crash_features(df15, **self.params))

    def _breadth(self) -> pd.Series:
        pairs = tuple(sorted(cross_pairs(self)))

        def build():
            flags = {}
            for other in pairs:
                feats = self._features(other)
                if feats.empty:
                    continue
                recent = feats["crash"].astype(float).rolling(4, min_periods=1).max()
                mask = universe_mask(feats, other, self.ranks, "rank_7d", 1, UNIVERSE_TOP)
                flags[other] = pd.Series(recent.where(mask).values, index=feats["date"])
            if not flags:
                return pd.Series(dtype=float)
            wide = pd.DataFrame(flags)
            return wide.mean(axis=1, skipna=True)

        last = max((self.dp.get_pair_dataframe(p, self.informative_timeframe)["date"].iloc[-1]
                    for p in pairs if not self.dp.get_pair_dataframe(p, self.informative_timeframe).empty),
                   default=None)
        return self.cache.get(("breadth", pairs, last), build)

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        feats = self._features(pair)
        if feats.empty:
            dataframe["enter_ok"] = False
            return dataframe
        feats = feats.copy()
        breadth = self._breadth()
        feats["breadth"] = feats["date"].map(breadth).fillna(0.0)
        btc = self._features("BTC/USDT")
        feats["btc_ret_1h"] = feats["date"].map(btc.set_index("date")["ret_1h"]) if not btc.empty else np.nan
        feats["in_universe"] = universe_mask(feats, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP)
        dataframe = merge_informative_pair(dataframe, feats, self.timeframe,
                                           self.informative_timeframe, ffill=True)
        s = "_" + self.informative_timeframe
        # Arm after a closed 15m crash; carry crash levels for the arm window.
        crash = dataframe[f"crash{s}"].fillna(False).astype(bool) & dataframe[f"in_universe{s}"].fillna(False).astype(bool)
        new_signal = crash & ~crash.shift(1, fill_value=False)
        signal_id = new_signal.cumsum()
        since = dataframe.groupby(signal_id).cumcount()
        armed = (signal_id > 0) & (since < ARM_CANDLES_5M)
        for col in ("crash_low", "pre_high", "atr15", "vol_ratio", "breadth", "btc_ret_1h"):
            dataframe[f"sig_{col}"] = dataframe[f"{col}{s}"].where(new_signal).ffill()
        reversal = dataframe["close"] > dataframe["high"].shift(1)
        first = armed & reversal
        first &= ~(first.groupby(signal_id).cumsum() > 1)  # one entry per crash
        dataframe["enter_ok"] = first & (dataframe["close"] > dataframe["sig_crash_low"])

        stop_price = dataframe["sig_crash_low"] - dataframe["sig_atr15"]
        dataframe["lab_stop_pct"] = 1 - stop_price / dataframe["close"]
        dataframe["lab_target"] = dataframe["sig_crash_low"] + 0.5 * (
            dataframe["sig_pre_high"] - dataframe["sig_crash_low"])
        dataframe["lab_score"] = (
            (dataframe["sig_breadth"] >= 0.30).astype(int)
            + (dataframe["sig_btc_ret_1h"] <= -0.04).astype(int)
            + (dataframe["sig_vol_ratio"] >= 10).astype(int)
        )
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = dataframe["enter_ok"].fillna(False).astype(bool)
        ok &= dataframe["lab_target"] > dataframe["close"] * 1.004  # target must beat costs
        ok &= dataframe["lab_stop_pct"].between(0.002, -self.stoploss)
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h032_rebound")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        return dataframe

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        reason = super().custom_exit(pair, trade, current_time, current_rate, current_profit, **kwargs)
        if reason:
            return reason
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is not None and current_rate >= candle["lab_target"]:
            return "h032_target"
        return None
