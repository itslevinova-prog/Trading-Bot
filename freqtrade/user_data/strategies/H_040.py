"""H-040: trade a strong US-session candle in a rising spot market."""

from datetime import UTC, datetime, time, timedelta

import pandas as pd
from freqtrade.persistence import Trade

from lab_common import LabStrategy, fmt, rule
from lab_research import atr

VARIANTS = {
    "v1": {"entry_hour": 14, "exit_hour": 20},
    "v2": {"entry_hour": 15, "exit_hour": 21},
}
BTC_PAIR = "BTC/USDT"
VOLUME_DAYS = 20
BTC_MIN_RETURN = -0.03
ATR_STOP = 2


def daily_return(frame: pd.DataFrame) -> pd.Series:
    """Compare closes exactly 24 hours apart, with no fill across data gaps."""
    previous = (frame["date"] - pd.Timedelta(days=1)).map(frame.set_index("date")["close"])
    return frame["close"] / previous.where(previous > 0) - 1


class H_040(LabStrategy):
    timeframe = "1h"
    stoploss = -0.25
    minimal_roi = {}
    startup_candle_count = VOLUME_DAYS * 24
    process_only_new_candles = True

    def bot_start(self, **kwargs) -> None:
        variant = self.config.get("lab_variant", "v1")
        if variant not in VARIANTS:
            raise ValueError(f"Unknown H-040 variant {variant}")
        self.entry_hour = VARIANTS[variant]["entry_hour"]
        self.exit_hour = VARIANTS[variant]["exit_hour"]
        super().bot_start(**kwargs)
        if not self.use_exit_signal:
            raise ValueError("H-040 requires use_exit_signal for the session exit.")

    def informative_pairs(self):
        return [(BTC_PAIR, self.timeframe)]

    def populate_indicators(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        dataframe["session_candle"] = dataframe["date"].dt.hour == self.entry_hour - 1
        session_volume = dataframe.loc[dataframe["session_candle"]].set_index("date")["volume"]
        # Keep missing days as gaps and exclude the signal candle from its own baseline.
        median = session_volume.asfreq("24h").shift(1).rolling(VOLUME_DAYS).median()
        dataframe["session_median"] = dataframe["date"].map(median)
        dataframe["daily_return"] = daily_return(dataframe)
        dataframe["hour_return"] = dataframe["close"] / dataframe["open"].where(dataframe["open"] > 0) - 1

        if metadata["pair"] == BTC_PAIR:
            dataframe["btc_return"] = dataframe["daily_return"]
        else:
            btc = self.dp.get_pair_dataframe(BTC_PAIR, self.timeframe)
            # The same opening timestamp also means the same closing timestamp.
            dataframe["btc_return"] = (
                float("nan") if btc.empty else dataframe["date"].map(daily_return(btc).set_axis(btc["date"]))
            )

        volatility = atr(dataframe)
        candle_move = dataframe["close"] - dataframe["open"]
        strength = candle_move / volatility.where(volatility > 0)
        dataframe["lab_score"] = strength.clip(0, 3).fillna(0).astype(int)
        dataframe["lab_stop_abs"] = ATR_STOP * volatility
        dataframe["lab_stop_pct"] = dataframe["lab_stop_abs"] / dataframe["close"]
        return dataframe

    def populate_entry_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        ok = (
            dataframe["session_candle"]
            & (dataframe["daily_return"] > 0)
            & (dataframe["hour_return"] > 0)
            & (dataframe["volume"] > dataframe["session_median"])
            & (dataframe["btc_return"] > BTC_MIN_RETURN)
            & (dataframe["lab_stop_pct"] > 0)
            & (dataframe["lab_stop_pct"] <= -self.stoploss)
        )
        dataframe.loc[ok, ["enter_long", "enter_tag"]] = (1, "h040_us_session")
        return dataframe

    def populate_exit_trend(self, dataframe: pd.DataFrame, metadata: dict) -> pd.DataFrame:
        return dataframe

    def _entry_limit(self, pair, current_time, side, min_stake, max_stake, entry_rate):
        now = current_time.astimezone(UTC)
        if now.hour != self.entry_hour:
            return 0.0
        before_today = datetime.combine(now.date(), time.min, UTC) - timedelta(microseconds=1)
        if Trade.get_trades_proxy(pair=pair, open_date=before_today):
            return 0.0
        return super()._entry_limit(pair, now, side, min_stake, max_stake, entry_rate)

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        now = current_time.astimezone(UTC)
        if now.hour >= self.exit_hour or now.date() > trade.open_date_utc.date():
            return f"h040_session_end_{self.exit_hour}"
        return None

    def explain_entry(self, pair, candle) -> dict:
        entry_hour = self.entry_hour
        median = candle["session_median"]
        multiple = fmt(candle["volume"] / median, "x") if median else "Median 0"
        return {
            "strategy": "US-Session-Momentum",
            "rules": [
                rule("Kurs in den letzten 24 Stunden", fmt(candle["daily_return"], "pct"),
                     "über 0 %", candle["daily_return"] > 0),
                rule(f"Kurs von {entry_hour - 1} bis {entry_hour} Uhr UTC", fmt(candle["hour_return"], "pct"),
                     "über 0 %", candle["session_candle"] and candle["hour_return"] > 0),
                rule("Volumen gegenüber derselben Stunde", multiple,
                     f"über dem Median der letzten {VOLUME_DAYS} Tage", candle["volume"] > median),
                rule("Bitcoin in den letzten 24 Stunden", fmt(candle["btc_return"], "pct"),
                     "über −3 %", candle["btc_return"] > BTC_MIN_RETURN),
            ],
            "extras": [],
            "exitPlan": [
                "Start-Stop zwei ATR-Abstände unter dem Kaufkurs (ATR misst die Kursschwankung über 14 Stunden)",
                f"Verkauf um {self.exit_hour} Uhr UTC",
            ],
        }
