"""H-038 Kurzfrist-Trend: 1h breakout of liquid coins in a short (about 8-day)
uptrend. Looks as short-term as the v4 paper bot, with its own rules: no
long-term BTC filter, so it can also trade recoveries inside a bear market."""

import numpy as np
import pandas as pd
from freqtrade.strategy import stoploss_from_absolute

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, atr, load_universe, universe_mask

VARIANTS = {
    "v1": {"breakout": 24, "exit": 12},   # 1-day high breakout, exit below 12h low
    "v2": {"breakout": 48, "exit": 24},   # 2-day high breakout, exit below 1-day low
}
UNIVERSE_TOP = 20
EXCLUDED_BASES = {"WBTC", "WBETH", "BETH", "PAXG", "BTCB", "BTCST"}
ATR_STOP = 2.0
ATR_TRAIL = 2.5
MAX_HOLD_MINUTES = 3 * 24 * 60


class H_038(LabStrategy):
    timeframe = "1h"
    stoploss = -0.20
    minimal_roi = {"0": 100.0}
    startup_candle_count = 400
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-038 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", MAX_HOLD_MINUTES)
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        p = self.params
        dataframe["ema200"] = dataframe["close"].ewm(span=200, adjust=False, min_periods=200).mean()
        dataframe["ema50"] = dataframe["close"].ewm(span=50, adjust=False, min_periods=50).mean()
        dataframe["atr"] = atr(dataframe)
        dataframe["breakout_high"] = dataframe["high"].shift(1).rolling(p["breakout"]).max()
        dataframe["exit_low"] = dataframe["low"].shift(1).rolling(p["exit"]).min()
        median_vol = dataframe["volume"].shift(1).rolling(48, min_periods=24).median()
        dataframe["vol_ratio"] = dataframe["volume"] / median_vol
        dataframe["lab_stop_pct"] = (ATR_STOP * dataframe["atr"] / dataframe["close"]).clip(lower=0.008)
        dataframe["in_universe"] = universe_mask(dataframe, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP) \
            & (pair.split("/")[0] not in EXCLUDED_BASES)
        dataframe["lab_score"] = 0
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (
            dataframe["in_universe"].fillna(False).astype(bool)
            & (dataframe["close"] > dataframe["ema200"])
            & (dataframe["ema50"] > dataframe["ema200"])
            & (dataframe["close"] > dataframe["breakout_high"])
            & (dataframe["vol_ratio"] >= 1.5)
            & dataframe["lab_stop_pct"].between(0.008, 0.08)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h038_short_trend")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        dataframe.loc[dataframe["close"] < dataframe["exit_low"], ["exit_long", "exit_tag"]] = (1, "h038_channel_exit")
        return dataframe

    def custom_stoploss(self, pair, trade, current_time, current_rate, current_profit,
                        after_fill, **kwargs) -> float | None:
        planned = super().custom_stoploss(pair, trade, current_time, current_rate,
                                          current_profit, after_fill, **kwargs)
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is None or not np.isfinite(candle["atr"]):
            return planned
        trail = stoploss_from_absolute((trade.max_rate or trade.open_rate) - ATR_TRAIL * float(candle["atr"]),
                                       current_rate, is_short=False, leverage=trade.leverage or 1.0)
        return trail if planned is None else min(planned, trail)

    def explain_entry(self, pair, c) -> dict:
        p = self.params
        return {
            "strategy": "H-038 Kurzfrist-Trend",
            "rules": [
                rule("Coin-Auswahl", pair.split("/")[0], f"Top {UNIVERSE_TOP} nach Volumen, keine Wrapped-/Gold-Tokens",
                     pair.split("/")[0] not in EXCLUDED_BASES),
                rule("Kurz-Trend: 1h-Schluss über EMA 200 (~8 Tage)", fmt(c["close"], digits=6),
                     f"über {fmt(c['ema200'], digits=6)}", c["close"] > c["ema200"]),
                rule("EMA 50 über EMA 200 (1h)", f"{fmt(c['ema50'], digits=6)} vs. {fmt(c['ema200'], digits=6)}",
                     "kurzer Durchschnitt über langem", c["ema50"] > c["ema200"]),
                rule(f"Ausbruch über das Hoch der letzten {p['breakout']} Stunden", fmt(c["close"], digits=6),
                     f"über {fmt(c['breakout_high'], digits=6)}", c["close"] > c["breakout_high"]),
                rule("Volumen der Ausbruchskerze", fmt(c["vol_ratio"], "x"), "mindestens 1,5× Median (48 h)",
                     c["vol_ratio"] >= 1.5),
            ],
            "extras": [],
            "exitPlan": [
                f"Start-Stop: 2 × ATR(1h) ({fmt(-c['lab_stop_pct'], 'pct')})",
                "Nachziehender Stop: 2,5 × ATR unter dem höchsten Kurs seit Einstieg",
                f"Kanal-Ausstieg: 1h-Schluss unter dem Tief der letzten {p['exit']} Stunden",
                "Zeit-Stop nach 3 Tagen",
            ],
        }
