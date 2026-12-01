"""Simple, causal RSI signals for the lab smoke test."""

from pandas import DataFrame
from talib.abstract import RSI

from freqtrade.strategy import IStrategy


class SampleStrategy(IStrategy):
    INTERFACE_VERSION = 3
    timeframe = "15m"
    startup_candle_count = 100
    minimal_roi = {"0": 0.04}
    stoploss = -0.03
    process_only_new_candles = True

    def populate_indicators(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe["rsi"] = RSI(dataframe, timeperiod=14)
        return dataframe

    def populate_entry_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            (dataframe["rsi"] < 35) & (dataframe["volume"] > 0),
            ["enter_long", "enter_tag"],
        ] = (1, "smoke_rsi")
        return dataframe

    def populate_exit_trend(self, dataframe: DataFrame, metadata: dict) -> DataFrame:
        dataframe.loc[
            (dataframe["rsi"] > 60) & (dataframe["volume"] > 0), "exit_long"
        ] = 1
        return dataframe
