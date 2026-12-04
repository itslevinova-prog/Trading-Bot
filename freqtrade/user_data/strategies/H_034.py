"""H-034 Volumen-Explosion: ride fresh volume spikes in mid-cap coins (Issue #58)."""

import numpy as np
import pandas as pd
from freqtrade.strategy import stoploss_from_absolute

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, atr, load_universe, universe_mask

VARIANTS = {
    "v1": {"rank_low": 20, "rank_high": 80, "hold": 240},
    "v2": {"rank_low": 40, "rank_high": 120, "hold": 120},
}
MEDIAN_WINDOW = 672  # 7 days of 15m candles
HIGH_WINDOW = 2880   # 30 days of 15m candles


class H_034(LabStrategy):
    timeframe = "15m"
    stoploss = -0.20
    minimal_roi = {"0": 100.0}
    startup_candle_count = HIGH_WINDOW + 20
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-034 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", self.params["hold"])
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def informative_pairs(self):
        return [("BTC/USDT", "1h")]

    def _btc_1h(self) -> pd.Series:
        df = self.dp.get_pair_dataframe("BTC/USDT", "1h")
        if df is None or df.empty:
            return pd.Series(dtype=float)

        def build():
            ret = df["close"].pct_change()
            # A 1h candle dated H closes at H+1h; index by close time to avoid lookahead.
            return pd.Series(ret.values, index=df["date"] + pd.Timedelta(hours=1))

        return self.cache.get(("btc1h", df["date"].iloc[-1], len(df)), build)

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        median_vol = dataframe["volume"].shift(1).rolling(MEDIAN_WINDOW, min_periods=MEDIAN_WINDOW // 2).median()
        dataframe["vol_ratio"] = dataframe["volume"] / median_vol
        dataframe["ret"] = dataframe["close"] / dataframe["open"] - 1
        span = (dataframe["high"] - dataframe["low"]).replace(0, np.nan)
        dataframe["close_pos"] = (dataframe["close"] - dataframe["low"]) / span
        dataframe["atr"] = atr(dataframe)
        dataframe["high_30d"] = dataframe["high"].shift(1).rolling(HIGH_WINDOW, min_periods=HIGH_WINDOW // 2).max()
        dataframe["in_universe"] = universe_mask(
            dataframe, pair, self.ranks, "rank_24h",
            self.params["rank_low"], self.params["rank_high"], min_quote_volume=1_000_000)
        # BTC 1h return of the last fully closed hour at this candle's close.
        close_time = dataframe["date"] + pd.Timedelta(minutes=15)
        btc = self._btc_1h()
        if btc.empty:
            dataframe["btc_1h"] = np.nan
        else:
            hour_close = close_time.dt.floor("h")
            dataframe["btc_1h"] = hour_close.map(btc)
        dataframe["lab_stop_pct"] = 1 - dataframe["low"] / dataframe["close"]
        dataframe["lab_score"] = (
            (dataframe["vol_ratio"] >= 20).astype(int)
            + (dataframe["close"] > dataframe["high_30d"]).astype(int)
            + (dataframe["btc_1h"] >= 0).astype(int)
        )
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (
            dataframe["in_universe"].fillna(False).astype(bool)
            & (dataframe["vol_ratio"] >= 8)
            & dataframe["ret"].between(0.02, 0.08)
            & (dataframe["close_pos"] >= 0.75)
            & dataframe["lab_stop_pct"].between(0.002, -self.stoploss)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h034_volume_burst")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        distribution = (dataframe["vol_ratio"] >= 5) & (dataframe["close"] < dataframe["open"])
        dataframe.loc[distribution, ["exit_long", "exit_tag"]] = (1, "h034_distribution")
        return dataframe

    def explain_entry(self, pair, c) -> dict:
        return {
            "strategy": "H-034 Volumen-Explosion",
            "rules": [
                rule("Volumen der 15m-Kerze im Vergleich zum 7-Tage-Median", fmt(c["vol_ratio"], "x"),
                     "mindestens 8×", c["vol_ratio"] >= 8),
                rule("Kursanstieg der Kerze (Eröffnung → Schluss)", fmt(c["ret"], "pct"),
                     "+2 % bis +8 %", 0.02 <= c["ret"] <= 0.08),
                rule("Schlusskurs innerhalb der Kerzenspanne", f"{fmt(c['close_pos'] * 100, digits=0)} %",
                     "im obersten Viertel (≥ 75 %)", c["close_pos"] >= 0.75),
                rule("Coin-Auswahl", "von der Pairlist zugelassen",
                     f"Rang {self.params['rank_low']}–{self.params['rank_high']} nach 24h-Volumen, ≥ 1 Mio USDT", True),
            ],
            "extras": [
                rule("Extrem-Volumen", fmt(c["vol_ratio"], "x"), "≥ 20×", c["vol_ratio"] >= 20),
                rule("Bruch des 30-Tage-Hochs", fmt(c["close"], digits=6), f"über {fmt(c['high_30d'], digits=6)}",
                     c["close"] > c["high_30d"]),
                rule("BTC in der letzten Stunde nicht gefallen", fmt(c["btc_1h"], "pct"), "≥ 0 %", c["btc_1h"] >= 0),
            ],
            "exitPlan": [
                f"Stop am Tief der Signalkerze ({fmt(c['low'], digits=6)}, {fmt(-c['lab_stop_pct'], 'pct')})",
                f"Nachziehender Stop: 2 × ATR ({fmt(2 * c['atr'], digits=6)}) unter dem höchsten Kurs seit Einstieg",
                "Sofort raus bei roter 15m-Kerze mit ≥ 5× Volumen (Verkaufsdruck)",
                f"Zeit-Stop nach {self.params['hold']} Minuten",
            ],
        }

    def custom_stoploss(self, pair, trade, current_time, current_rate, current_profit,
                        after_fill, **kwargs) -> float | None:
        planned = super().custom_stoploss(pair, trade, current_time, current_rate,
                                          current_profit, after_fill, **kwargs)
        try:
            candle = self._closed_candle(pair, trade.open_date_utc)
            if candle is None or not np.isfinite(candle["atr"]):
                return planned
            trail_price = (trade.max_rate or trade.open_rate) - 2 * float(candle["atr"])
            trail = stoploss_from_absolute(trail_price, current_rate, is_short=False,
                                           leverage=trade.leverage or 1.0)
            # Smaller value = tighter stop; Freqtrade only ever raises the stop.
            return trail if planned is None else min(planned, trail)
        except Exception:
            return planned
