"""H-035 Funding-Squeeze: spot long when perp shorts are crowded and price turns (Issue #59).

Futures data is read only (public funding history); nothing is traded on futures.
"""

import numpy as np
import pandas as pd
from freqtrade.strategy import merge_informative_pair

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, cross_pairs, atr, daily_vwap, load_funding, load_universe, universe_mask

VARIANTS = {"v1": {"trigger": "15m"}, "v2": {"trigger": "1h"}}
UNIVERSE_TOP = 40
FUNDING_LOOKBACK = 90  # 30 days of 8h funding prints


def funding_features(rates: pd.DataFrame) -> pd.DataFrame:
    out = rates[["calc_time", "rate"]].copy().sort_values("calc_time")
    history = out["rate"].shift(1).rolling(FUNDING_LOOKBACK, min_periods=FUNDING_LOOKBACK // 2)
    out["p10"] = history.quantile(0.10)
    out["p05"] = history.quantile(0.05)
    out["extreme"] = (out["rate"] < out["p10"]) & (out["rate"] < -0.0001)
    out["very_extreme"] = out["rate"] < out["p05"]
    return out.reset_index(drop=True)


class H_035(LabStrategy):
    timeframe = "15m"
    stoploss = -0.20
    minimal_roi = {"0": 100.0}
    startup_candle_count = 200
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-035 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", 720)
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def informative_pairs(self):
        pairs = cross_pairs(self)
        return [(pair, "1h") for pair in pairs]

    def _funding(self, pair: str) -> pd.DataFrame:
        def build():
            rates = load_funding(self.config, pair)
            return pd.DataFrame() if rates is None or rates.empty else funding_features(rates)
        return self.cache.get(("funding", pair), build)

    def _crowding(self) -> pd.DataFrame:
        pairs = tuple(sorted(cross_pairs(self)))

        def build():
            flags = []
            for pair in pairs:
                f = self._funding(pair)
                if not f.empty:
                    flags.append(f.set_index("calc_time")["extreme"].astype(int).rename(pair))
            if not flags:
                return pd.DataFrame(columns=["calc_time", "crowded_pairs"])
            wide = pd.concat(flags, axis=1).sort_index().ffill()
            return wide.sum(axis=1).rename("crowded_pairs").reset_index().rename(
                columns={"index": "calc_time"})
        return self.cache.get(("crowding", pairs), build)

    def _asof(self, dataframe: pd.DataFrame, table: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
        """Attach the latest published row at each candle's close time."""
        close_time = (dataframe["date"] + pd.Timedelta(minutes=15)).astype("datetime64[ns, UTC]")
        left = pd.DataFrame({"close_time": close_time, "_i": np.arange(len(dataframe))})
        right = table.copy()
        right["calc_time"] = right["calc_time"].astype("datetime64[ns, UTC]")
        merged = pd.merge_asof(left.sort_values("close_time"), right[["calc_time", *columns]],
                               left_on="close_time", right_on="calc_time", direction="backward")
        return merged.sort_values("_i").reset_index(drop=True)

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        funding = self._funding(pair)
        if funding.empty:
            for col in ("extreme", "very_extreme", "trigger"):
                dataframe[col] = False
            for col in ("funding_rate", "funding_p10"):
                dataframe[col] = np.nan
            dataframe["crowded_pairs"] = 0
            dataframe["funding_time"] = pd.NaT
        else:
            attached = self._asof(dataframe, funding, ["rate", "p10", "extreme", "very_extreme"])
            dataframe["funding_rate"] = attached["rate"].values
            dataframe["funding_p10"] = attached["p10"].values
            dataframe["extreme"] = attached["extreme"].fillna(False).astype(bool).values
            dataframe["very_extreme"] = attached["very_extreme"].fillna(False).astype(bool).values
            dataframe["funding_time"] = attached["calc_time"].values
            crowd = self._crowding()
            if crowd.empty:
                dataframe["crowded_pairs"] = 0
            else:
                dataframe["crowded_pairs"] = self._asof(dataframe, crowd, ["crowded_pairs"])[
                    "crowded_pairs"].fillna(0).values

        dataframe["vwap"] = daily_vwap(dataframe)
        dataframe["atr"] = atr(dataframe)
        dataframe["breakout_level"] = dataframe["high"].shift(1).rolling(8).max()
        if self.params["trigger"] == "15m":
            breakout = dataframe["close"] > dataframe["breakout_level"]
            on_close = pd.Series(True, index=dataframe.index)
        else:
            hourly = self.dp.get_pair_dataframe(pair, "1h")
            if hourly is None or hourly.empty:
                breakout = pd.Series(False, index=dataframe.index)
            else:
                h = hourly[["date", "close", "high"]].copy()
                h["breakout"] = h["close"] > h["high"].shift(1).rolling(8).max()
                merged = merge_informative_pair(dataframe[["date"]].copy(), h, self.timeframe, "1h", ffill=True)
                breakout = merged["breakout_1h"].fillna(False).astype(bool)
            on_close = dataframe["date"].dt.minute == 45  # the 15m candle that completes the hour
        dataframe["trigger"] = breakout & on_close & (dataframe["close"] > dataframe["vwap"])
        dataframe["in_universe"] = universe_mask(dataframe, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP)
        dataframe["lab_stop_pct"] = 1.5 * dataframe["atr"] / dataframe["close"]
        dataframe["lab_score"] = (
            dataframe["very_extreme"].astype(int) + (dataframe["crowded_pairs"] >= 3).astype(int)
        )
        return dataframe

    def explain_entry(self, pair, c) -> dict:
        return {
            "strategy": "H-035 Funding-Squeeze",
            "rules": [
                rule("Letzte veröffentlichte Funding-Rate", fmt(c["funding_rate"], "pct", 4),
                     f"unter 10.-Perzentil der letzten 30 Tage ({fmt(c['funding_p10'], 'pct', 4)}) und unter −0,01 %",
                     c["extreme"]),
                rule("Ausbruch", fmt(c["close"], digits=6), f"über dem Hoch der letzten 8 Kerzen ({fmt(c['breakout_level'], digits=6)})",
                     c["trigger"]),
                rule("Über dem Tages-VWAP", fmt(c["close"], digits=6), f"über {fmt(c['vwap'], digits=6)}",
                     c["close"] > c["vwap"]),
            ],
            "extras": [
                rule("Funding sehr extrem", fmt(c["funding_rate"], "pct", 4), "unter 5.-Perzentil", c["very_extreme"]),
                rule("Mehrere Coins gleichzeitig überfüllt", fmt(c["crowded_pairs"], digits=0), "≥ 3 Coins",
                     c["crowded_pairs"] >= 3),
            ],
            "exitPlan": [
                f"Ziel: 2,5 × Risiko ({fmt(2.5 * c['lab_stop_pct'], 'pct')})",
                f"Stop: 1,5 × ATR ({fmt(-c['lab_stop_pct'], 'pct')})",
                "Raus, sobald die nächste Funding-Rate wieder ≥ 0 ist",
                "Zeit-Stop nach 12 Stunden",
            ],
        }

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (dataframe["extreme"] & dataframe["trigger"]
              & dataframe["in_universe"].fillna(False).astype(bool)
              & dataframe["lab_stop_pct"].between(0.002, -self.stoploss))
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h035_squeeze")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        return dataframe

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        reason = super().custom_exit(pair, trade, current_time, current_rate, current_profit, **kwargs)
        if reason:
            return reason
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is None:
            return None
        stop = float(candle["lab_stop_pct"])
        if current_profit >= 2.5 * stop:
            return "h035_target"
        funding = self._funding(pair)
        if not funding.empty:
            published = funding[(funding["calc_time"] > trade.open_date_utc)
                                & (funding["calc_time"] <= current_time)]
            if not published.empty and published["rate"].iloc[-1] >= 0:
                return "h035_funding_normal"
        return None
