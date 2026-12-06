"""H-041 KI-Bot: FreqAI (LightGBM) predicts each coin's return over the next six
hours from price, volume and BTC/ETH features. The bot buys only when the
prediction clears twice the round-trip costs and FreqAI considers the current
market similar to its training data. Models retrain every few hours on a rolling
window, live, inside the dry-run bot. Everything runs locally in the container:
no cloud models, no keys, spot dry-run only."""

import numpy as np
import pandas as pd

from lab_common import LabStrategy, fmt, rule
from lab_research import atr, rsi

VARIANTS = {
    "v1": {"edge": 0.005},  # predicted 6h return must exceed 0.5 % (~2x round-trip costs)
    "v2": {"edge": 0.008},  # stricter: 0.8 %
}
LABEL = "&-ret"
HORIZON = 6               # candles (1h) the model predicts ahead
ATR_STOP = 2.5
MAX_HOLD_MINUTES = 12 * 60

class H_041(LabStrategy):
    timeframe = "1h"
    stoploss = -0.15
    minimal_roi = {"0": 100.0}
    startup_candle_count = 300
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-041 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", MAX_HOLD_MINUTES)
        super().bot_start(**kwargs)

    # --- FreqAI features (all computed from past candles only) ---------------
    def feature_engineering_expand_all(self, dataframe, period, metadata, **kwargs):
        close = dataframe["close"]
        dataframe["%-ret"] = close.pct_change(period)
        dataframe["%-rsi"] = rsi(close, period)
        dataframe["%-atr_pct"] = atr(dataframe, period) / close
        dataframe["%-vol_ratio"] = dataframe["volume"] / dataframe["volume"].rolling(period).mean()
        dataframe["%-ema_dist"] = close / close.ewm(span=period, adjust=False).mean() - 1
        low, high = dataframe["low"].rolling(period).min(), dataframe["high"].rolling(period).max()
        dataframe["%-donchian_pos"] = (close - low) / (high - low).replace(0, np.nan)
        return dataframe.replace([np.inf, -np.inf], np.nan)

    def feature_engineering_expand_basic(self, dataframe, metadata, **kwargs):
        dataframe["%-ret_1"] = dataframe["close"].pct_change()
        dataframe["%-range"] = (dataframe["high"] - dataframe["low"]) / dataframe["close"]
        dataframe["%-ema200_dist"] = dataframe["close"] / dataframe["close"].ewm(span=200, adjust=False).mean() - 1
        return dataframe

    def feature_engineering_standard(self, dataframe, metadata, **kwargs):
        dataframe["%-hour"] = dataframe["date"].dt.hour
        dataframe["%-weekday"] = dataframe["date"].dt.dayofweek
        return dataframe

    def set_freqai_targets(self, dataframe, metadata, **kwargs):
        # Training label: return over the next HORIZON candles. FreqAI only uses it
        # for training; live predictions never see future candles.
        dataframe[LABEL] = dataframe["close"].shift(-HORIZON) / dataframe["close"] - 1
        return dataframe

    # --- Strategy ---------------------------------------------------------------
    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        dataframe = self.freqai.start(dataframe, metadata, self)
        edge = self.params["edge"]
        dataframe["atr"] = atr(dataframe)
        dataframe["ret24"] = dataframe["close"].pct_change(24)
        dataframe["vol_ratio"] = dataframe["volume"] / dataframe["volume"].rolling(24).mean()
        dataframe["lab_stop_pct"] = (ATR_STOP * dataframe["atr"] / dataframe["close"]).clip(lower=0.015)
        pred = dataframe[LABEL] if LABEL in dataframe else pd.Series(np.nan, index=dataframe.index)
        dataframe["lab_score"] = np.select(
            [pred >= 3 * edge, pred >= 2 * edge, pred >= 1.5 * edge], [3, 2, 1], default=0)
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        if LABEL not in dataframe or "do_predict" not in dataframe:
            return dataframe
        ok = (
            (dataframe["do_predict"] == 1)
            & (dataframe[LABEL] > self.params["edge"])
            & dataframe["lab_stop_pct"].between(0.015, 0.12)
            & (dataframe["volume"] > 0)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h041_ki")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        if LABEL in dataframe:
            dataframe.loc[dataframe[LABEL] < 0, ["exit_long", "exit_tag"]] = (1, "h041_ki_negativ")
        return dataframe

    def explain_entry(self, pair, c) -> dict:
        edge = self.params["edge"]
        pred = c.get(LABEL, np.nan)
        di = c.get("DI_values", np.nan)
        return {
            "strategy": "H-041 KI-Bot",
            "rules": [
                rule("KI-Vorhersage: Rendite in den nächsten 6 Stunden", fmt(pred, "pct"),
                     f"über {fmt(edge, 'pct')} (2 × Gebühren und Spread)", pred > edge),
                rule("KI ist sicher (Markt ähnlich wie Trainingsdaten)",
                     f"do_predict = {fmt(c.get('do_predict'), digits=0)}, DI = {fmt(di)}",
                     "do_predict = 1", c.get("do_predict") == 1),
                rule("Stop sinnvoll", fmt(-c["lab_stop_pct"], "pct"), "zwischen −1,5 % und −12 %",
                     0.015 <= c["lab_stop_pct"] <= 0.12),
            ],
            "extras": [
                rule("24h-Rendite des Coins", fmt(c.get("ret24"), "pct"), "nur Info", True),
                rule("Volumen relativ zum 24h-Schnitt", fmt(c.get("vol_ratio"), "x"), "nur Info", True),
            ],
            "exitPlan": [
                f"Start-Stop: 2,5 × ATR(1h) ({fmt(-c['lab_stop_pct'], 'pct')})",
                "Verkauf, sobald die KI eine negative 6h-Rendite vorhersagt",
                "Zeit-Stop nach 12 Stunden",
            ],
        }
