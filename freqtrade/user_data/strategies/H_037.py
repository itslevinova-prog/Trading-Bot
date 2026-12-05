"""H-037 Swing-Ausbruch: multi-day 4h channel breakout of liquid coins in a healthy
market, held for days with a channel exit. Few trades, so fees matter less than in
the intraday hypotheses H-032..H-036."""

import numpy as np
import pandas as pd
from freqtrade.strategy import stoploss_from_absolute

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, load_universe, universe_mask

VARIANTS = {
    "v1": {"entry": 30, "exit": 10},   # 5-day high breakout, exit below 40h low
    "v2": {"entry": 60, "exit": 20},   # 10-day high breakout, exit below 80h low
}
UNIVERSE_TOP = 20
EXCLUDED_BASES = {"WBTC", "WBETH", "BETH", "PAXG", "BTCB", "BTCST"}
ATR_STOP = 2.0
MAX_HOLD_MINUTES = 14 * 24 * 60


def four_hour(frame: pd.DataFrame) -> pd.DataFrame:
    """Closed 4h candles from 1h data, indexed by the 4h close time."""
    h4 = frame.set_index("date").resample("4h", label="left", closed="left").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"})
    counts = frame.set_index("date")["close"].resample("4h", label="left", closed="left").count()
    h4 = h4[counts == 4].dropna()
    h4.index = h4.index + pd.Timedelta(hours=4)
    return h4


class H_037(LabStrategy):
    timeframe = "1h"
    stoploss = -0.25
    minimal_roi = {"0": 100.0}
    startup_candle_count = 1000
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-037 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", MAX_HOLD_MINUTES)
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def informative_pairs(self):
        return [("BTC/USDT", self.timeframe)]

    def _features(self, frame: pd.DataFrame) -> pd.DataFrame:
        h4 = four_hour(frame)
        p = self.params
        prev = h4["close"].shift(1)
        tr = pd.concat([h4["high"] - h4["low"], (h4["high"] - prev).abs(), (h4["low"] - prev).abs()], axis=1).max(axis=1)
        h4["atr"] = tr.ewm(alpha=1 / 14, adjust=False, min_periods=14).mean()
        h4["ema200"] = h4["close"].ewm(span=200, adjust=False, min_periods=150).mean()
        h4["entry_high"] = h4["high"].shift(1).rolling(p["entry"]).max()
        h4["exit_low"] = h4["low"].rolling(p["exit"]).min()
        h4["breakout"] = h4["close"] > h4["entry_high"]
        return h4

    def _btc(self) -> pd.DataFrame:
        df = self.dp.get_pair_dataframe("BTC/USDT", self.timeframe)
        if df is None or df.empty:
            return pd.DataFrame()
        return self.cache.get(("btc", df["date"].iloc[-1], len(df)), lambda: self._features(df))

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        h4 = self._features(dataframe)
        close_time = dataframe["date"] + pd.Timedelta(hours=1)
        # Values of the last closed 4h candle at each 1h close.
        idx = h4.index.searchsorted(close_time, side="right") - 1
        valid = idx >= 0
        for col in ("close", "atr", "ema200", "entry_high", "exit_low", "breakout"):
            values = h4[col].to_numpy()
            dataframe[f"h4_{col}"] = np.where(valid, values[np.clip(idx, 0, None)], np.nan)
        # Only act on the 1h candle that completes a 4h candle.
        dataframe["h4_new"] = valid & (close_time.isin(h4.index))
        btc = self._btc()
        if btc.empty:
            dataframe["btc_close"] = np.nan
            dataframe["btc_ema200"] = np.nan
        else:
            bidx = btc.index.searchsorted(close_time, side="right") - 1
            bvalid = bidx >= 0
            dataframe["btc_close"] = np.where(bvalid, btc["close"].to_numpy()[np.clip(bidx, 0, None)], np.nan)
            dataframe["btc_ema200"] = np.where(bvalid, btc["ema200"].to_numpy()[np.clip(bidx, 0, None)], np.nan)
        dataframe["btc_ok"] = dataframe["btc_close"] > dataframe["btc_ema200"]
        dataframe["lab_stop_pct"] = (ATR_STOP * dataframe["h4_atr"] / dataframe["close"]).clip(lower=0.01)
        dataframe["in_universe"] = universe_mask(dataframe, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP) \
            & (pair.split("/")[0] not in EXCLUDED_BASES)
        dataframe["lab_score"] = 0
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (
            dataframe["in_universe"].fillna(False).astype(bool)
            & dataframe["h4_new"].astype(bool)
            & (dataframe["h4_breakout"] == 1)
            & (dataframe["h4_close"] > dataframe["h4_ema200"])
            & dataframe["btc_ok"].fillna(False).astype(bool)
            & dataframe["lab_stop_pct"].between(0.01, -self.stoploss)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h037_swing_breakout")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        channel_exit = dataframe["h4_new"].astype(bool) & (dataframe["h4_close"] < dataframe["h4_exit_low"].shift(4))
        dataframe.loc[channel_exit, ["exit_long", "exit_tag"]] = (1, "h037_channel_exit")
        return dataframe

    def custom_stoploss(self, pair, trade, current_time, current_rate, current_profit,
                        after_fill, **kwargs) -> float | None:
        planned = super().custom_stoploss(pair, trade, current_time, current_rate,
                                          current_profit, after_fill, **kwargs)
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is None or not np.isfinite(candle["h4_atr"]):
            return planned
        # Trail 3 x ATR (4h, at entry) below the highest price since entry.
        trail = stoploss_from_absolute((trade.max_rate or trade.open_rate) - 3 * float(candle["h4_atr"]),
                                       current_rate, is_short=False, leverage=trade.leverage or 1.0)
        return trail if planned is None else min(planned, trail)

    def explain_entry(self, pair, c) -> dict:
        p = self.params
        return {
            "strategy": "H-037 Swing-Ausbruch",
            "rules": [
                rule("Coin-Auswahl", pair.split("/")[0], f"Top {UNIVERSE_TOP} nach Volumen, keine Wrapped-/Gold-Tokens",
                     pair.split("/")[0] not in EXCLUDED_BASES),
                rule("Markt: BTC 4h über EMA 200", f"{fmt(c['btc_close'], digits=0)} vs. {fmt(c['btc_ema200'], digits=0)}",
                     "BTC über seinem ~33-Tage-Durchschnitt", c["btc_ok"]),
                rule("Coin 4h über EMA 200", f"{fmt(c['h4_close'], digits=6)} vs. {fmt(c['h4_ema200'], digits=6)}",
                     "langfristiger Aufwärtstrend", c["h4_close"] > c["h4_ema200"]),
                rule(f"Ausbruch: 4h-Schluss über dem Hoch der letzten {p['entry']} 4h-Kerzen",
                     fmt(c["h4_close"], digits=6), f"über {fmt(c['h4_entry_high'], digits=6)} ({p['entry'] * 4 // 24} Tage)",
                     c["h4_breakout"] == 1),
            ],
            "extras": [],
            "exitPlan": [
                f"Start-Stop: 2 × ATR(4h) ({fmt(-c['lab_stop_pct'], 'pct')})",
                "Nachziehender Stop: 3 × ATR(4h) unter dem höchsten Kurs seit Einstieg",
                f"Kanal-Ausstieg: 4h-Schluss unter dem Tief der letzten {p['exit']} 4h-Kerzen",
                "Zeit-Stop nach 14 Tagen",
            ],
        }
