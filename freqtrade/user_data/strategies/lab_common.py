"""Shared spot dry-run risk rules for Daytrading-Lab strategies."""

import logging
from dataclasses import dataclass
from datetime import UTC, datetime, time, timedelta
from math import isfinite
from numbers import Real

from freqtrade.exchange import timeframe_to_prev_date, timeframe_to_seconds
from freqtrade.persistence import Trade
from freqtrade.strategy import IStrategy, stoploss_from_absolute, stoploss_from_open

logger = logging.getLogger(__name__)
SCORE_MULTIPLIERS = (1.0, 1.5, 2.0, 3.0)
FLAT_TIME = time(23, 45)
DAY_STOP_KEY = "lab_day_stop"
STOP_COLUMN = "lab_stop_pct"
ABS_STOP_COLUMN = "lab_stop_abs"


@dataclass(frozen=True)
class LabProfile:
    base_risk: float
    max_risk: float
    max_positions: int
    daily_loss: float
    max_invested: float


PROFILES = {
    "vorsichtig": LabProfile(0.0025, 0.005, 2, 0.01, 0.50),
    "normal": LabProfile(0.005, 0.015, 3, 0.02, 0.80),
    "aggressiv": LabProfile(0.01, 0.03, 4, 0.04, 1.00),
    # Wunsch des Repo-Besitzers (H-036): fix 2 % Risiko pro Trade, max. 3 Positionen, Tagesstopp -4 %.
    "fix2": LabProfile(0.02, 0.02, 3, 0.04, 1.00),
}


def position_size(
    profile: LabProfile,
    score: int,
    sizing: str,
    equity: float,
    invested: float,
    stop_distance: float,
    min_stake: float | None,
    max_stake: float,
) -> float:
    """Calculate the largest stake allowed by all limits, without rounding risk up."""
    factor = SCORE_MULTIPLIERS[score] if sizing == "score" else 1.0
    risk = min(profile.base_risk * factor, profile.max_risk)
    stake = max(0.0, min(equity * risk / stop_distance,
                         equity * profile.max_invested - invested, max_stake))
    return stake if stake >= (min_stake or 0.0) else 0.0


class LabStrategy(IStrategy):
    """Hypotheses provide signals, a lab_score and optionally lab_stop_pct on entry candles.

    lab_stop_pct is the planned stop distance as a fraction of the entry price
    (e.g. 0.03 for 3 %). It sizes the position and becomes the trade's stop via
    custom_stoploss. It must not be wider than the hard ``stoploss``. Without the
    column the hard ``stoploss`` is used for both. Set lab_stop_abs alongside it
    to preserve a price distance when the order rate differs from the signal close.
    Subclasses that override custom_stoploss should fall back to
    ``super().custom_stoploss(...)``.
    """

    INTERFACE_VERSION = 3
    stoploss = -0.02
    can_short = False
    position_adjustment_enable = False
    use_exit_signal = True
    use_custom_stoploss = True
    order_types = {
        "entry": "market",
        "exit": "market",
        "stoploss": "market",
        "stoploss_on_exchange": False,
    }

    def bot_start(self, **kwargs) -> None:
        super().bot_start(**kwargs)
        if self.config.get("dry_run") is not True or self.config.get("trading_mode", "spot") != "spot":
            raise ValueError("Lab strategies require spot dry-run.")
        if self.can_short or self.position_adjustment_enable:
            raise ValueError("Lab strategies require long-only positions without adjustments.")
        self.lab_profile = PROFILES[self.config.get("lab_profile", "normal")]
        self.lab_sizing = self.config.get("lab_sizing", "fixed")
        if self.lab_sizing not in ("fixed", "score"):
            raise ValueError("lab_sizing must be fixed or score.")
        if not -1.0 < self.stoploss < 0.0:
            raise ValueError("The lab stoploss must be between -1 and 0.")

        self.lab_flat_daily = self.config.get("lab_flat_daily", False)
        self.lab_max_hold_minutes = self.config.get("lab_max_hold_minutes")
        if type(self.lab_flat_daily) is not bool:
            raise ValueError("lab_flat_daily must be a boolean.")
        if self.lab_max_hold_minutes is not None and (
            type(self.lab_max_hold_minutes) is not int or self.lab_max_hold_minutes <= 0
        ):
            raise ValueError("lab_max_hold_minutes must be a positive integer.")
        if self.lab_flat_daily and self.timeframe not in ("5m", "15m"):
            raise ValueError("The daily flat window requires a 5m or 15m timeframe.")
        if (self.lab_flat_daily or self.lab_max_hold_minutes) and not self.use_exit_signal:
            raise ValueError("Timed lab exits require use_exit_signal.")
        self._day = None
        self._day_locked = False

    def _closed_candle(self, pair: str, at: datetime):
        frame, _ = self.dp.get_analyzed_dataframe(pair, self.timeframe)
        if frame.empty:
            return None
        close_of = timeframe_to_prev_date(self.timeframe, at)
        candle_date = close_of - timedelta(seconds=timeframe_to_seconds(self.timeframe))
        rows = frame.loc[frame["date"] == candle_date]
        return rows.iloc[-1] if not rows.empty else None

    def _stop_distance(self, candle, entry_rate: float | None = None) -> float | None:
        """Planned stop distance of an entry candle; None blocks the entry."""
        hard = -self.stoploss
        if candle is None or STOP_COLUMN not in candle.index:
            return hard
        value = candle[STOP_COLUMN]
        if ABS_STOP_COLUMN in candle.index:
            if entry_rate is None or not isfinite(entry_rate) or entry_rate <= 0:
                return None
            value = candle[ABS_STOP_COLUMN] / entry_rate
        if (not isinstance(value, Real) or isinstance(value, bool)
                or not isfinite(value) or not 0 < value <= hard):
            return None
        return float(value)

    def _marked_profit(self, trade, at: datetime) -> float | None:
        candle = self._closed_candle(trade.pair, at)
        if candle is None:
            return None
        rate = float(candle["close"])
        if not isfinite(rate) or rate <= 0:
            return None
        return trade.calculate_profit(rate).profit_abs

    def _portfolio(self, now: datetime) -> tuple[float, float] | None:
        midnight = datetime.combine(now.date(), time.min, UTC)
        opened = Trade.get_trades_proxy(is_open=True)
        closed = Trade.get_trades_proxy(
            is_open=False, close_date=midnight - timedelta(microseconds=1)
        )
        if self._day != now.date():
            self._day = now.date()
            self._day_locked = Trade.use_db and any(
                trade.get_custom_data(DAY_STOP_KEY) == self._day.isoformat()
                for trade in opened + closed
            )
        if self._day_locked:
            return None

        # Freqtrade's simulated cash deducts the full stake of each open or pending trade.
        invested = sum(trade.stake_amount for trade in opened)
        cash = self.wallets.get_free(self.config["stake_currency"])
        closed_profit = sum(trade.close_profit_abs or 0.0 for trade in closed)
        open_profit = 0.0
        midnight_profit = 0.0
        active = [trade for trade in opened if trade.amount > 0 and trade.nr_of_successful_entries]
        for trade in active:
            profit = self._marked_profit(trade, now)
            if profit is None:
                return None
            open_profit += profit
        for trade in active + closed:
            entry_time = trade.date_entry_fill_utc or trade.open_date_utc
            if entry_time < midnight:
                profit = self._marked_profit(trade, midnight)
                if profit is None:
                    return None
                midnight_profit += profit

        equity = cash + invested + open_profit
        start_equity = cash + invested - closed_profit + midnight_profit
        if not isfinite(start_equity) or not isfinite(equity) or start_equity <= 0 or equity <= 0:
            return None
        if equity - start_equity <= -self.lab_profile.daily_loss * start_equity:
            self._day_locked = True
            if Trade.use_db:
                # The triggering trade stays either open or in this UTC day's closed trades.
                (opened + closed)[0].set_custom_data(DAY_STOP_KEY, self._day.isoformat())
            return None
        if len(opened) >= self.lab_profile.max_positions:
            return None
        return equity, max(invested, invested + open_profit)

    def _entry_limit(
        self,
        pair: str,
        current_time: datetime,
        side: str,
        min_stake: float | None,
        max_stake: float,
        entry_rate: float,
    ) -> float:
        now = current_time.astimezone(UTC)
        if side != "long" or (self.lab_flat_daily and now.time() >= FLAT_TIME):
            return 0.0

        candle = self._closed_candle(pair, now)
        distance = self._stop_distance(candle, entry_rate)
        if distance is None:
            return 0.0
        score = 0
        if self.lab_sizing == "score":
            value = candle.get("lab_score") if candle is not None else None
            if not isinstance(value, Real) or isinstance(value, bool) or value not in (0, 1, 2, 3):
                return 0.0
            score = int(value)

        portfolio = self._portfolio(now)
        if portfolio is None:
            return 0.0
        equity, invested = portfolio
        return position_size(self.lab_profile, score, self.lab_sizing, equity, invested,
                             distance, min_stake, max_stake)

    def custom_stake_amount(
        self, pair, current_time, current_rate, proposed_stake, min_stake,
        max_stake, leverage, entry_tag, side, **kwargs,
    ) -> float:
        try:
            if leverage != 1.0:
                return 0.0
            return self._entry_limit(pair, current_time, side, min_stake, max_stake, current_rate)
        except Exception:
            logger.exception("Lab risk evaluation failed; entry blocked.")
            return 0.0

    def confirm_trade_entry(
        self, pair, order_type, amount, rate, time_in_force, current_time, entry_tag, side, **kwargs
    ) -> bool:
        try:
            limit = self._entry_limit(pair, current_time, side, None, float("inf"), rate)
            return limit > 0 and 0 < amount * rate <= limit * (1 + 1e-9)
        except Exception:
            logger.exception("Lab entry confirmation failed; entry blocked.")
            return False

    def custom_stoploss(
        self, pair, trade, current_time, current_rate, current_profit, after_fill, **kwargs
    ) -> float | None:
        """Apply the planned stop of the entry candle that sized the trade."""
        try:
            candle = self._closed_candle(pair, trade.open_date_utc)
            absolute_stop = candle is not None and ABS_STOP_COLUMN in candle.index
            distance = self._stop_distance(candle, trade.open_rate if absolute_stop else None)
            if distance is None or distance >= -self.stoploss:
                return None
            if absolute_stop:
                return stoploss_from_absolute(trade.open_rate * (1 - distance), current_rate)
            return stoploss_from_open(-distance, current_profit, is_short=False,
                                      leverage=trade.leverage or 1.0)
        except Exception:
            logger.exception("Lab stop evaluation failed; hard stoploss stays active.")
            return None

    # --- Trade-Journal -----------------------------------------------------
    def explain_entry(self, pair: str, candle) -> dict:
        """Rules of this hypothesis with the actual values of the signal candle.

        Returns {"strategy": str, "rules": [rule(...)], "extras": [rule(...)],
        "exitPlan": [str]}. Hypotheses override this.
        """
        return {"strategy": type(self).__name__, "rules": [], "extras": [], "exitPlan": []}

    def order_filled(self, pair, trade, order, current_time, **kwargs) -> None:
        """Store why the trade was opened, so the report can show it later."""
        try:
            if order.ft_order_side != trade.entry_side or trade.get_custom_data("lab_entry"):
                return
            candle = self._closed_candle(pair, trade.open_date_utc)
            explained = self.explain_entry(pair, candle) if candle is not None else {}
            stop = self._stop_distance(candle, trade.open_rate)
            score = candle.get("lab_score", 0) if candle is not None else 0
            score = int(score) if isinstance(score, Real) and isfinite(score) else 0
            portfolio = self._portfolio(current_time.astimezone(UTC))
            equity = portfolio[0] if portfolio else None
            stake = float(trade.stake_amount or 0.0)
            trade.set_custom_data("lab_entry", {
                **explained,
                "signalCandle": str(candle["date"]) if candle is not None else None,
                "profile": self.config.get("lab_profile", "normal"),
                "sizing": self.lab_sizing,
                "score": score,
                "multiplier": SCORE_MULTIPLIERS[min(score, 3)] if self.lab_sizing == "score" else 1.0,
                "stopPct": stop,
                "stopPrice": trade.open_rate * (1 - stop) if stop else None,
                "stake": stake,
                "riskUsdt": stake * stop if stop else None,
                "equity": equity,
            })
        except Exception:
            logger.exception("Trade-Journal konnte nicht geschrieben werden.")

    def custom_exit(self, pair, trade, current_time, current_rate, current_profit, **kwargs):
        now = current_time.astimezone(UTC)
        if self.lab_flat_daily and now.time() >= FLAT_TIME:
            return "lab_flat_utc"
        if self.lab_max_hold_minutes is not None:
            opened = trade.date_entry_fill_utc or trade.open_date_utc
            if now >= opened + timedelta(minutes=self.lab_max_hold_minutes):
                return "lab_time_stop"
        return None


def rule(text: str, value, requirement: str, ok) -> dict:
    """One documented rule: what was checked, the measured value and the requirement."""
    try:
        passed = bool(ok)
    except Exception:
        passed = False
    return {"rule": text, "value": value, "requirement": requirement, "ok": passed}


def fmt(value, kind: str = "num", digits: int = 2) -> str:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return "–"
    if not isfinite(number):
        return "–"
    if kind == "pct":
        return f"{number * 100:+.{digits}f} %"
    if kind == "x":
        return f"{number:.1f}×"
    return f"{number:.{digits}f}"
