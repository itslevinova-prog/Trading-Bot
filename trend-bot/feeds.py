"""Free market data without a key: hourly Binance spot bars and daily QQQ prices of Yahoo (helpers of the mix bot)."""

from datetime import datetime, time as dtime
import importlib.util
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd

import rules

spec = importlib.util.spec_from_file_location("mix_feeds", Path(__file__).resolve().parents[1] / "mix-bot" / "feeds.py")
mix = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mix)
FeedError = mix.FeedError
KLINES = "https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1h&limit=1000&startTime={}"
HISTORY = 500 * 24 * rules.HOUR
NEW_YORK = ZoneInfo("America/New_York")


def btc_hours(now, start=None):
    """Open and close per hourly bar (index: start in unix seconds). The last bar is still running, only its open counts."""
    start, rows = (start or now - HISTORY) // rules.HOUR * rules.HOUR, []
    while start <= now:
        part = mix.fetch(KLINES.format(start * 1000))
        if not part:
            break
        rows += part
        start = part[-1][0] // 1000 + rules.HOUR
    frame = pd.DataFrame({"open": [float(r[1]) for r in rows], "close": [float(r[4]) for r in rows]}, [r[0] // 1000 for r in rows])
    return clean(frame[~frame.index.duplicated()], now)


def clean(frame, now):
    """Fill single missing hours with the last close; refuse old or very incomplete data."""
    if frame.empty or frame.index[-1] < now - 2 * rules.HOUR:
        raise FeedError("Binance: hourly bars are missing or old")
    full = frame.reindex(range(int(frame.index[0]), int(frame.index[-1]) + 1, rules.HOUR))
    if full.close.isna().mean() > 0.01:
        raise FeedError("Binance: too many hourly bars are missing")
    full["close"] = full.close.ffill()
    full["open"] = full.open.fillna(full.close)
    return full


def close_time(day):
    return int(datetime.combine(day, dtime(16, 0), NEW_YORK).timestamp())


def qqq_days(now):
    """Finished sessions only: raw close, close adjusted for dividends, dividend as share of the price."""
    data = mix.daily(["QQQ"])["QQQ"]
    frame = pd.DataFrame({"raw": data["raw"].Close, "adjusted": data["adjusted"].Close, "dividend": data["yield"]})
    return frame[[close_time(d.date()) + 20 * 60 <= now for d in frame.index]]
