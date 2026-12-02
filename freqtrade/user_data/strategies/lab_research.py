"""Shared helpers for Daytrading-Lab hypotheses: point-in-time universe and indicators."""

from pathlib import Path

import numpy as np
import pandas as pd

UNIVERSE_FILE = "research/universe_daily.feather"
FUNDING_DIR = "research/funding"


def load_universe(config: dict) -> pd.DataFrame | None:
    """Daily ranks computed from days before each date; None in live dry-run."""
    path = Path(config["user_data_dir"]) / UNIVERSE_FILE
    if config.get("runmode") is not None and config["runmode"].value in ("dry_run", "live"):
        return None
    if not path.exists():
        return None
    return pd.read_feather(path)


def universe_mask(frame: pd.DataFrame, pair: str, ranks: pd.DataFrame | None,
                  column: str, low: int, high: int, min_quote_volume: float = 0.0) -> pd.Series:
    """True where the pair's previous-day rank is within [low, high]."""
    if ranks is None:
        return pd.Series(True, index=frame.index)
    rows = ranks.loc[ranks["pair"] == pair, ["date", column, "quote_volume_prev"]]
    if rows.empty:
        return pd.Series(False, index=frame.index)
    day = frame["date"].dt.floor("D")
    lookup = rows.set_index("date")
    rank = day.map(lookup[column])
    volume = day.map(lookup["quote_volume_prev"])
    return (rank >= low) & (rank <= high) & (volume >= min_quote_volume)


def atr(frame: pd.DataFrame, period: int = 14) -> pd.Series:
    previous = frame["close"].shift(1)
    true_range = pd.concat([
        frame["high"] - frame["low"],
        (frame["high"] - previous).abs(),
        (frame["low"] - previous).abs(),
    ], axis=1).max(axis=1)
    return true_range.ewm(alpha=1 / period, adjust=False, min_periods=period).mean()


def rsi(close: pd.Series, period: int = 14) -> pd.Series:
    delta = close.diff()
    gain = delta.clip(lower=0).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    loss = (-delta.clip(upper=0)).ewm(alpha=1 / period, adjust=False, min_periods=period).mean()
    rs = gain / loss.replace(0, np.nan)
    return (100 - 100 / (1 + rs)).fillna(100.0).where(loss.notna())


def daily_vwap(frame: pd.DataFrame) -> pd.Series:
    typical = (frame["high"] + frame["low"] + frame["close"]) / 3
    day = frame["date"].dt.floor("D")
    pv = (typical * frame["volume"]).groupby(day).cumsum()
    vol = frame["volume"].groupby(day).cumsum()
    return pv / vol.replace(0, np.nan)


def load_funding(config: dict, pair: str) -> pd.DataFrame | None:
    path = Path(config["user_data_dir"]) / FUNDING_DIR / f"{pair.replace('/', '_')}.feather"
    return pd.read_feather(path) if path.exists() else None


class CrossPairCache:
    """Per-instance cache for features that need every whitelisted pair.

    Keyed by pair and the last candle date so sliced backtests (lookahead
    analysis) never reuse data from a longer range.
    """

    def __init__(self):
        self._store: dict = {}

    def get(self, key, builder):
        if key not in self._store:
            self._store[key] = builder()
        return self._store[key]


def cross_pairs(strategy) -> list[str]:
    """Pairs used for cross-pair features.

    Research runs pin the list via ``lab_cross_pairs`` so that sliced backtests
    (lookahead-analysis runs them per signal pair) see the same peer set. Live
    dry-runs fall back to the current whitelist.
    """
    pinned = strategy.config.get("lab_cross_pairs")
    if pinned:
        return list(pinned)
    return list(strategy.dp.current_whitelist()) if strategy.dp else []
