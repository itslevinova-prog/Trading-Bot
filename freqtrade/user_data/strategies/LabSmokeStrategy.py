"""Smoke test for LabStrategy wiring in CI. Not a research hypothesis."""

import pandas as pd

from lab_common import LabStrategy


class LabSmokeStrategy(LabStrategy):
    timeframe = "15m"
    stoploss = -0.10
    minimal_roi = {"0": 0.02}
    startup_candle_count = 60

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        previous_close = dataframe["close"].shift(1)
        true_range = pd.concat([
            dataframe["high"] - dataframe["low"],
            (dataframe["high"] - previous_close).abs(),
            (dataframe["low"] - previous_close).abs(),
        ], axis=1).max(axis=1)
        atr = true_range.rolling(14).mean()
        dataframe["fast"] = dataframe["close"].ewm(span=12, adjust=False).mean()
        dataframe["slow"] = dataframe["close"].ewm(span=48, adjust=False).mean()
        dataframe["lab_stop_pct"] = (1.5 * atr / dataframe["close"]).clip(0.005, 0.09)
        volume_ratio = dataframe["volume"] / dataframe["volume"].rolling(48).mean()
        dataframe["lab_score"] = (volume_ratio > 2).astype(int) + (volume_ratio > 4).astype(int)
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        cross = (dataframe["fast"] > dataframe["slow"]) & (
            dataframe["fast"].shift(1) <= dataframe["slow"].shift(1)
        )
        dataframe.loc[cross, "enter_long"] = 1
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        dataframe.loc[dataframe["fast"] < dataframe["slow"], "exit_long"] = 1
        return dataframe
