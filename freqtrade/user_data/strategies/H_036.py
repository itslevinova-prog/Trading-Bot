"""H-036 Trend-Rücksetzer: buy short pullbacks of liquid coins in an intraday uptrend,
only while the whole market (BTC) is healthy. Defined by the repo owner's choices:
minutes-to-hours holding, 2 % risk per trade (profile "fix2")."""

import numpy as np
import pandas as pd
from freqtrade.strategy import merge_informative_pair, stoploss_from_open

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, atr, load_universe, rsi, universe_mask

VARIANTS = {
    "v1": {"reward": 2.0, "hold": 480},   # target 2 x risk, time stop 8 h
    "v2": {"reward": 1.5, "hold": 240},   # target 1.5 x risk, time stop 4 h
}
UNIVERSE_TOP = 20
MIN_STOP, MAX_STOP = 0.006, 0.03
EXCLUDED_BASES = {"WBTC", "WBETH", "BETH", "PAXG", "BTCB", "BTCST"}
BREAKEVEN = 0.002  # stop to entry plus fees once +1R is reached


class H_036(LabStrategy):
    timeframe = "15m"
    stoploss = -0.05
    minimal_roi = {"0": 100.0}
    startup_candle_count = 1200
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-036 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", self.params["hold"])
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def informative_pairs(self):
        pairs = set(self.dp.current_whitelist()) if self.dp else set()
        return [(p, "1h") for p in pairs | {"BTC/USDT"}]

    def _btc_regime(self) -> pd.DataFrame:
        """BTC 4h trend and last-hour change, indexed by the time they become known."""
        h1 = self.dp.get_pair_dataframe("BTC/USDT", "1h")
        if h1 is None or h1.empty:
            return pd.DataFrame()

        def build():
            h4 = h1.set_index("date").resample("4h", label="left", closed="left").agg(
                {"close": "last"}).dropna()
            h4["ema50"] = h4["close"].ewm(span=50, adjust=False, min_periods=50).mean()
            h4["btc_4h_ok"] = h4["close"] > h4["ema50"]
            h4.index = h4.index + pd.Timedelta(hours=4)  # known at the 4h close
            hour = pd.DataFrame({"btc_1h_ret": h1["close"].pct_change().values},
                                index=h1["date"] + pd.Timedelta(hours=1))
            out = hour.join(h4[["close", "ema50", "btc_4h_ok"]].rename(
                columns={"close": "btc_4h_close", "ema50": "btc_4h_ema50"}), how="outer").sort_index().ffill()
            return out

        return self.cache.get(("btc", h1["date"].iloc[-1], len(h1)), build)

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        # Coin trend on closed 1h candles.
        h1 = self.dp.get_pair_dataframe(pair, "1h")
        if h1 is not None and not h1.empty:
            inf = h1[["date", "close"]].copy()
            inf["ema20"] = inf["close"].ewm(span=20, adjust=False, min_periods=20).mean()
            inf["ema50"] = inf["close"].ewm(span=50, adjust=False, min_periods=50).mean()
            dataframe = merge_informative_pair(dataframe, inf, self.timeframe, "1h", ffill=True)
        else:
            for col in ("close_1h", "ema20_1h", "ema50_1h"):
                dataframe[col] = np.nan
        # Market regime known at this 15m candle's close.
        regime = self._btc_regime()
        close_time = dataframe["date"] + pd.Timedelta(minutes=15)
        if regime.empty:
            for col in ("btc_1h_ret", "btc_4h_close", "btc_4h_ema50"):
                dataframe[col] = np.nan
            dataframe["btc_4h_ok"] = False
        else:
            idx = regime.index.searchsorted(close_time, side="right") - 1
            valid = idx >= 0
            for col in ("btc_1h_ret", "btc_4h_close", "btc_4h_ema50", "btc_4h_ok"):
                values = regime[col].to_numpy()
                dataframe[col] = np.where(valid, values[np.clip(idx, 0, None)], np.nan)
            dataframe["btc_4h_ok"] = dataframe["btc_4h_ok"].fillna(False).astype(bool)

        dataframe["ema20"] = dataframe["close"].ewm(span=20, adjust=False, min_periods=20).mean()
        dataframe["rsi"] = rsi(dataframe["close"])
        dataframe["atr"] = atr(dataframe)
        touched = (dataframe["low"] <= dataframe["ema20"]) | (dataframe["rsi"] < 40)
        dataframe["pullback"] = touched.rolling(4, min_periods=1).max().astype(bool)
        dataframe["pullback_low"] = dataframe["low"].rolling(4, min_periods=1).min()
        dataframe["prev_high"] = dataframe["high"].shift(1)
        raw_stop = 1 - (dataframe["pullback_low"] - 0.5 * dataframe["atr"]) / dataframe["close"]
        dataframe["raw_stop"] = raw_stop
        dataframe["lab_stop_pct"] = raw_stop.clip(lower=MIN_STOP).where(raw_stop <= MAX_STOP)
        dataframe["lab_target_pct"] = self.params["reward"] * dataframe["lab_stop_pct"]
        dataframe["in_universe"] = universe_mask(dataframe, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP) \
            & (pair.split("/")[0] not in EXCLUDED_BASES)
        dataframe["lab_score"] = 0
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (
            dataframe["in_universe"].fillna(False).astype(bool)
            & dataframe["btc_4h_ok"]
            & (dataframe["btc_1h_ret"] > -0.01)
            & (dataframe["ema20_1h"] > dataframe["ema50_1h"])
            & (dataframe["close_1h"] > dataframe["ema50_1h"])
            & dataframe["pullback"]
            & (dataframe["close"] > dataframe["prev_high"])
            & dataframe["lab_stop_pct"].notna()
            & (dataframe["lab_target_pct"] >= 0.01)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h036_trend_pullback")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        return dataframe

    def custom_stoploss(self, pair, trade, current_time, current_rate, current_profit,
                        after_fill, **kwargs) -> float | None:
        planned = super().custom_stoploss(pair, trade, current_time, current_rate,
                                          current_profit, after_fill, **kwargs)
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is None:
            return planned
        stop = float(candle["lab_stop_pct"])
        if current_profit >= stop:  # +1R reached: never lose this trade anymore
            breakeven = stoploss_from_open(BREAKEVEN, current_profit, is_short=False,
                                           leverage=trade.leverage or 1.0)
            return breakeven if planned is None else min(planned, breakeven)
        return planned

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        reason = super().custom_exit(pair, trade, current_time, current_rate, current_profit, **kwargs)
        if reason:
            return reason
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is not None and current_profit >= float(candle["lab_target_pct"]):
            return "h036_target"
        return None

    def explain_entry(self, pair, c) -> dict:
        return {
            "strategy": "H-036 Trend-Rücksetzer",
            "rules": [
                rule("Coin-Auswahl", pair.split("/")[0], f"Top {UNIVERSE_TOP} nach Volumen, keine Wrapped-/Gold-Tokens",
                     pair.split("/")[0] not in EXCLUDED_BASES),
                rule("Markt: BTC 4h über EMA 50", f"{fmt(c['btc_4h_close'], digits=0)} vs. {fmt(c['btc_4h_ema50'], digits=0)}",
                     "BTC-Schluss über EMA 50", c["btc_4h_ok"]),
                rule("Markt: BTC letzte Stunde", fmt(c["btc_1h_ret"], "pct"), "nicht mehr als −1 %",
                     c["btc_1h_ret"] > -0.01),
                rule("Coin-Trend 1h: EMA 20 über EMA 50", f"{fmt(c['ema20_1h'], digits=6)} vs. {fmt(c['ema50_1h'], digits=6)}",
                     "EMA 20 > EMA 50", c["ema20_1h"] > c["ema50_1h"]),
                rule("Coin-Kurs 1h über EMA 50", fmt(c["close_1h"], digits=6), f"über {fmt(c['ema50_1h'], digits=6)}",
                     c["close_1h"] > c["ema50_1h"]),
                rule("Rücksetzer in der letzten Stunde (15m)", f"Tief {fmt(c['pullback_low'], digits=6)}, RSI {fmt(c['rsi'], digits=0)}",
                     "Tief an/unter EMA 20 oder RSI < 40", c["pullback"]),
                rule("Umkehr: 15m-Schluss über Hoch der Vorkerze", fmt(c["close"], digits=6),
                     f"über {fmt(c['prev_high'], digits=6)}", c["close"] > c["prev_high"]),
                rule("Kursziel lohnt sich nach Gebühren", fmt(c["lab_target_pct"], "pct"), "mindestens +1 %",
                     c["lab_target_pct"] >= 0.01),
            ],
            "extras": [],
            "exitPlan": [
                f"Stop unter dem Rücksetzer-Tief − 0,5 ATR ({fmt(-c['lab_stop_pct'], 'pct')}, 0,6–3 %)",
                f"Ziel: {self.params['reward']:g} × Risiko ({fmt(c['lab_target_pct'], 'pct')})",
                "Ab +1 × Risiko: Stop auf Einstieg + Gebühren (kein Verlust mehr möglich)",
                f"Zeit-Stop nach {self.params['hold'] // 60} Stunden",
            ],
        }
