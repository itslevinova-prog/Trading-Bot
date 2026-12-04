"""H-033 BTC-Lead-Lag: buy high-beta laggards right after sudden BTC jumps (Issue #57)."""

import numpy as np
import pandas as pd

from lab_common import LabStrategy, fmt, rule
from lab_research import CrossPairCache, cross_pairs, atr, load_universe, universe_mask

VARIANTS = {
    "v1": {"window": 1, "hold": 60},    # event on one 5m candle, 60 min time stop
    "v2": {"window": 3, "hold": 180},   # event over 15 min (3 x 5m), 3 h time stop
}
UNIVERSE_TOP = 40
# 14 days of 5m returns. The issue asked for 30 days, but Freqtrade (and the live
# dry-run) can only warm up 4999 Binance 5m candles; fixed before any backtest.
BETA_WINDOW = 4032


class H_033(LabStrategy):
    timeframe = "5m"
    stoploss = -0.15
    minimal_roi = {"0": 100.0}
    startup_candle_count = BETA_WINDOW + 50
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-033 variant {variant}")
        self.params = VARIANTS[variant]
        self.config.setdefault("lab_max_hold_minutes", self.params["hold"])
        super().bot_start(**kwargs)
        self.ranks = load_universe(self.config)
        self.cache = CrossPairCache()

    def informative_pairs(self):
        pairs = set(cross_pairs(self)) | {"BTC/USDT", "ETH/USDT"}
        return [(pair, self.timeframe) for pair in pairs]

    def _btc(self) -> pd.DataFrame:
        df = self.dp.get_pair_dataframe("BTC/USDT", self.timeframe)
        w = self.params["window"]

        def build():
            out = pd.DataFrame({"date": df["date"]})
            ret_w = df["close"] / df["close"].shift(w) - 1
            ret_1 = df["close"].pct_change()
            out["btc_ret1"] = ret_1
            out["btc_ret_w"] = ret_w
            # ATR of the event window, expressed as a return, measured before the event.
            atr_ret = (atr(df) / df["close"]).shift(w) * np.sqrt(w)
            out["btc_event"] = (ret_w >= 2.5 * atr_ret) & (ret_w >= 0.008)
            vol_med = df["volume"].shift(w).rolling(288, min_periods=144).median()
            out["btc_vol_ratio"] = df["volume"].rolling(w).sum() / (vol_med * w)
            return out

        return self.cache.get(("btc", df["date"].iloc[-1], len(df), w), build)

    def _coin(self, pair: str) -> pd.DataFrame:
        df = self.dp.get_pair_dataframe(pair, self.timeframe)
        w = self.params["window"]
        if df is None or df.empty:
            return pd.DataFrame()

        def build():
            btc = self._btc().set_index("date")
            out = pd.DataFrame({"date": df["date"]})
            ret_1 = df["close"].pct_change()
            b1 = out["date"].map(btc["btc_ret1"])
            # Beta/correlation from data strictly before the event window.
            cov = ret_1.rolling(BETA_WINDOW, min_periods=BETA_WINDOW // 2).cov(b1)
            var = b1.rolling(BETA_WINDOW, min_periods=BETA_WINDOW // 2).var()
            out["beta"] = (cov / var).shift(w)
            out["corr"] = ret_1.rolling(BETA_WINDOW, min_periods=BETA_WINDOW // 2).corr(b1).shift(w)
            out["ret_w"] = df["close"] / df["close"].shift(w) - 1
            out["btc_ret_w"] = out["date"].map(btc["btc_ret_w"])
            out["btc_event"] = out["date"].map(btc["btc_event"]).fillna(False).astype(bool)
            out["btc_vol_ratio"] = out["date"].map(btc["btc_vol_ratio"])
            expected = out["beta"] * out["btc_ret_w"]
            out["gap"] = expected - out["ret_w"]
            out["laggard"] = (
                out["btc_event"] & (out["beta"] >= 1.2) & (out["corr"] >= 0.6)
                & (out["ret_w"] < 0.4 * expected)
                & universe_mask(out, pair, self.ranks, "rank_7d", 1, UNIVERSE_TOP)
            )
            out["atr_pct"] = atr(df) / df["close"]
            return out

        return self.cache.get(("coin", pair, df["date"].iloc[-1], len(df), w), build)

    def _top_laggards(self) -> pd.DataFrame:
        pairs = tuple(sorted(p for p in cross_pairs(self) if p != "BTC/USDT"))

        def build():
            gaps = {}
            for pair in pairs:
                coin = self._coin(pair)
                if coin.empty:
                    continue
                gaps[pair] = pd.Series(coin["gap"].where(coin["laggard"]).values, index=coin["date"])
            wide = pd.DataFrame(gaps)
            return wide.rank(axis=1, ascending=False, method="first")

        last = self._btc()["date"].iloc[-1]
        return self.cache.get(("rank", pairs, last), build)

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        pair = metadata["pair"]
        coin = self._coin(pair) if pair != "BTC/USDT" else pd.DataFrame()
        if coin.empty:
            dataframe["signal"] = False
            dataframe["lab_target"] = np.nan
            dataframe["lab_stop_pct"] = np.nan
            dataframe["lab_score"] = 0
            return dataframe
        ranks = self._top_laggards()
        rank = coin["date"].map(ranks[pair]) if pair in ranks else pd.Series(np.nan, index=coin.index)
        eth = self._coin("ETH/USDT") if pair != "ETH/USDT" else coin
        eth_ret = coin["date"].map(eth.set_index("date")["ret_w"]) if not eth.empty else np.nan

        event = coin["laggard"] & (rank <= 2)
        frame = coin.assign(event=event, eth_ret=eth_ret)
        # Enter at the close of the candle after the event: signal on that next candle.
        shifted = frame.shift(1)
        dataframe = dataframe.merge(frame[["date", "atr_pct"]], on="date", how="left")
        dataframe["signal"] = shifted["event"].fillna(False).astype(bool).values
        for col in ("gap", "beta", "corr", "ret_w", "btc_ret_w", "btc_vol_ratio", "eth_ret"):
            dataframe[f"sig_{col}"] = shifted[col].values
        dataframe["sig_rank"] = pd.Series(rank.values).shift(1).values
        gap = shifted["gap"].values
        dataframe["lab_stop_pct"] = 1.5 * dataframe["atr_pct"]
        # Take profit once 80 % of the event gap is closed, measured from the event close.
        event_close = dataframe["close"].shift(1)
        dataframe["lab_target"] = event_close * (1 + 0.8 * gap)
        dataframe["lab_score"] = (
            (shifted["btc_vol_ratio"].values >= 4).astype(int)
            + (shifted["eth_ret"].values >= 0.5 * shifted["btc_ret_w"].values).astype(int)
            + (gap >= 0.015).astype(int)
        )
        return dataframe

    def explain_entry(self, pair, c) -> dict:
        w = self.params["window"]
        expected = c["sig_beta"] * c["sig_btc_ret_w"]
        return {
            "strategy": "H-033 BTC-Lead-Lag",
            "rules": [
                rule(f"BTC-Sprung in {5 * w} min", fmt(c["sig_btc_ret_w"], "pct"),
                     "≥ +0,8 % und ≥ 2,5 × übliche Schwankung", c["sig_btc_ret_w"] >= 0.008),
                rule("Beta zu BTC (14 Tage)", fmt(c["sig_beta"]), "≥ 1,2", c["sig_beta"] >= 1.2),
                rule("Korrelation zu BTC (14 Tage)", fmt(c["sig_corr"]), "≥ 0,6", c["sig_corr"] >= 0.6),
                rule("Coin hinkt hinterher", f"{fmt(c['sig_ret_w'], 'pct')} statt erwartet {fmt(expected, 'pct')}",
                     "weniger als 40 % der erwarteten Bewegung", c["sig_ret_w"] < 0.4 * expected),
                rule("Rang nach Rückstand unter allen Kandidaten", fmt(c["sig_rank"], digits=0),
                     "einer der 2 grössten Nachzügler", c["sig_rank"] <= 2),
                rule("Einstieg", "Schluss der Folgekerze", "eine 5m-Kerze nach dem BTC-Sprung", True),
            ],
            "extras": [
                rule("BTC-Volumen beim Sprung", fmt(c["sig_btc_vol_ratio"], "x"), "≥ 4×", c["sig_btc_vol_ratio"] >= 4),
                rule("ETH zieht schon mit", fmt(c["sig_eth_ret"], "pct"), "≥ halbe BTC-Bewegung",
                     c["sig_eth_ret"] >= 0.5 * c["sig_btc_ret_w"]),
                rule("Grosser Rückstand", fmt(c["sig_gap"], "pct"), "≥ 1,5 %", c["sig_gap"] >= 0.015),
            ],
            "exitPlan": [
                f"Ziel: 80 % des Rückstands aufgeholt ({fmt(c['lab_target'], digits=6)})",
                f"Stop: 1,5 × ATR ({fmt(-c['lab_stop_pct'], 'pct')})",
                f"Zeit-Stop nach {self.params['hold']} Minuten",
            ],
        }

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = dataframe["signal"].fillna(False).astype(bool)
        ok &= dataframe["lab_target"] > dataframe["close"] * 1.004
        ok &= dataframe["lab_stop_pct"].between(0.001, -self.stoploss)
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h033_laggard")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        return dataframe

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        reason = super().custom_exit(pair, trade, current_time, current_rate, current_profit, **kwargs)
        if reason:
            return reason
        candle = self._closed_candle(pair, trade.open_date_utc)
        if candle is not None and current_rate >= candle["lab_target"]:
            return "h033_target"
        return None
