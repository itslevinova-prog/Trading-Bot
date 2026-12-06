"""H-039 Retest: improved short-term trend (successor of H-038). The 1h breakout
above the 24h high is only the setup; the entry waits for the pullback to the old
high and buys only if that level holds (retest). Wider 3 x ATR stops and longer
holding address H-038's weaknesses (buying the local top, noise stop-outs)."""

import numpy as np
import pandas as pd
from freqtrade.strategy import stoploss_from_absolute

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, atr, load_universe, universe_mask

VARIANTS = {
    "v1": {"window": 12},   # retest must come within 12 h after the breakout
    "v2": {"window": 24},   # ... within 24 h
}
BREAKOUT = 24
UNIVERSE_TOP = 20
EXCLUDED_BASES = {"WBTC", "WBETH", "BETH", "PAXG", "BTCB", "BTCST"}
ATR_STOP = 3.0
ATR_TRAIL = 3.0
TOUCH = 0.003  # low within 0.3 % of the old breakout level counts as retest
MAX_HOLD_MINUTES = 5 * 24 * 60


class H_039(LabStrategy):
    timeframe = "1h"
    stoploss = -0.25
    minimal_roi = {"0": 100.0}
    startup_candle_count = 400
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-039 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", MAX_HOLD_MINUTES)
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        w = self.params["window"]
        dataframe["ema200"] = dataframe["close"].ewm(span=200, adjust=False, min_periods=200).mean()
        dataframe["ema50"] = dataframe["close"].ewm(span=50, adjust=False, min_periods=50).mean()
        dataframe["atr"] = atr(dataframe)
        prior_high = dataframe["high"].shift(1).rolling(BREAKOUT).max()
        breakout = dataframe["close"] > prior_high
        # Remember the level of the most recent breakout and when it happened.
        dataframe["bo_level"] = prior_high.where(breakout).ffill()
        bo_id = breakout.cumsum()
        dataframe["bo_age"] = dataframe.groupby(bo_id).cumcount()  # candles since the breakout candle
        dataframe["bo_id"] = bo_id
        touched = dataframe["low"] <= dataframe["bo_level"] * (1 + TOUCH)
        holds = (dataframe["close"] > dataframe["bo_level"]) & (dataframe["close"] > dataframe["open"])
        retest = (bo_id > 0) & dataframe["bo_age"].between(1, w) & touched & holds
        # Only the first retest per breakout.
        dataframe["retest"] = retest & (retest.groupby(bo_id).cumsum() == 1)
        dataframe["lab_stop_pct"] = (ATR_STOP * dataframe["atr"] / dataframe["close"]).clip(lower=0.015)
        dataframe["in_universe"] = universe_mask(dataframe, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP) \
            & (pair.split("/")[0] not in EXCLUDED_BASES)
        dataframe["lab_score"] = 0
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (
            dataframe["in_universe"].fillna(False).astype(bool)
            & dataframe["retest"]
            & (dataframe["close"] > dataframe["ema200"])
            & (dataframe["ema50"] > dataframe["ema200"])
            & dataframe["lab_stop_pct"].between(0.015, 0.12)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h039_retest")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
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
        return {
            "strategy": "H-039 Retest",
            "rules": [
                rule("Coin-Auswahl", pair.split("/")[0], f"Top {UNIVERSE_TOP} nach Volumen, keine Wrapped-/Gold-Tokens",
                     pair.split("/")[0] not in EXCLUDED_BASES),
                rule("Kurz-Trend: 1h-Schluss über EMA 200 (~8 Tage)", fmt(c["close"], digits=6),
                     f"über {fmt(c['ema200'], digits=6)}", c["close"] > c["ema200"]),
                rule("EMA 50 über EMA 200 (1h)", f"{fmt(c['ema50'], digits=6)} vs. {fmt(c['ema200'], digits=6)}",
                     "kurzer Durchschnitt über langem", c["ema50"] > c["ema200"]),
                rule("Vorher Ausbruch über das 24h-Hoch", f"Ausbruchsniveau {fmt(c['bo_level'], digits=6)}",
                     f"vor {fmt(c['bo_age'], digits=0)} Stunden (höchstens {self.params['window']})",
                     1 <= c["bo_age"] <= self.params["window"]),
                rule("Retest: Tief zurück am alten Hoch und grüner Schluss darüber",
                     f"Tief {fmt(c['low'], digits=6)}, Schluss {fmt(c['close'], digits=6)}",
                     "Tief ≤ Niveau + 0,3 %, Schluss > Niveau", c["retest"]),
            ],
            "extras": [],
            "exitPlan": [
                f"Start-Stop: 3 × ATR(1h) ({fmt(-c['lab_stop_pct'], 'pct')}, mindestens 1,5 %)",
                "Nachziehender Stop: 3 × ATR unter dem höchsten Kurs seit Einstieg",
                "Zeit-Stop nach 5 Tagen",
            ],
        }
