"""Free one-minute futures data from Yahoo Finance (yfinance, no key).

NQ=F and ES=F are the continuous E-mini contracts; MNQ/MES have the same prices
(micro contracts), the bot sizes positions in MNQ. Yahoo serves one-minute bars
for the last 30 days, at most about a week per request, so longer ranges are
downloaded in chunks. Futures quotes on Yahoo can be delayed by several minutes.
"""

from datetime import datetime, timezone
import logging
import math

import pandas as pd
import yfinance as yf

SYMBOLS = {"nq": "NQ=F", "es": "ES=F"}
CHUNK = 6 * 86_400
MAX_AGE = 29 * 86_400


class MarketDataError(RuntimeError):
    pass


def _bars(frame):
    bars = []
    for ts, row in frame.iterrows():
        values = [row.get(key) for key in ("Open", "High", "Low", "Close", "Volume")]
        if any(value is None or (isinstance(value, float) and math.isnan(value)) for value in values[:4]):
            continue
        volume = 0.0 if values[4] is None or (isinstance(values[4], float) and math.isnan(values[4])) else float(values[4])
        bars.append((int(pd.Timestamp(ts).timestamp()), *map(float, values[:4]), volume))
    return bars


def recent_days(start, end):
    """Fallback: since 30.12.2026 Yahoo returns no futures bars for date ranges, but still for the last eight days."""
    try:
        data = yf.download(list(SYMBOLS.values()), interval="1m", period="8d", group_by="ticker", auto_adjust=False,
                           prepost=True, progress=False, threads=False)
    except Exception as error:  # yfinance raises many different exception types
        raise MarketDataError(str(error)) from error
    if data is None or data.empty or not isinstance(data.columns, pd.MultiIndex):
        return {}
    available = set(data.columns.get_level_values(0))
    return {key: [bar for bar in _bars(data[symbol]) if start <= bar[0] < end]
            for key, symbol in SYMBOLS.items() if symbol in available}


def download(start, end, now):
    """Return {"nq": bars, "es": bars} for start <= bar start < end (epoch seconds)."""
    start = max(start, now - MAX_AGE)
    if end <= start:
        raise MarketDataError("requested range is older than 30 days")
    result = {key: {} for key in SYMBOLS}
    chunk_start = start
    while chunk_start < end:
        chunk_end = min(end, chunk_start + CHUNK)
        try:
            data = yf.download(
                list(SYMBOLS.values()), interval="1m", group_by="ticker", auto_adjust=False, prepost=True,
                progress=False, threads=False,
                start=datetime.fromtimestamp(chunk_start, timezone.utc),
                end=datetime.fromtimestamp(chunk_end + 60, timezone.utc),
            )
        except Exception as error:  # yfinance raises many different exception types
            raise MarketDataError(str(error)) from error
        if data is not None and not data.empty and isinstance(data.columns, pd.MultiIndex):
            available = set(data.columns.get_level_values(0))
            for key, symbol in SYMBOLS.items():
                if symbol in available:
                    for bar in _bars(data[symbol]):
                        if start <= bar[0] < end:
                            result[key][bar[0]] = bar
        chunk_start = chunk_end
    if not result["nq"] or not result["es"]:
        for key, bars in recent_days(start, end).items():
            result[key] = {bar[0]: bar for bar in bars} | result[key]
    if not result["nq"]:
        raise MarketDataError("no NQ one-minute data")
    if not result["es"]:
        logging.warning("No ES one-minute data: SMT cannot be checked")
    return {key: [bars[ts] for ts in sorted(bars)] for key, bars in result.items()}


def download_hourly():
    """Hourly NQ bars of the last two years (all that Yahoo keeps), for the 50- and 200-session trends."""
    try:
        data = yf.download(SYMBOLS["nq"], interval="60m", period="729d", group_by="ticker", auto_adjust=False,
                           prepost=True, progress=False, threads=False)
    except Exception as error:  # yfinance raises many different exception types
        raise MarketDataError(str(error)) from error
    if data is None or data.empty:
        raise MarketDataError("no hourly data")
    if isinstance(data.columns, pd.MultiIndex):
        data = data[SYMBOLS["nq"]]
    return _bars(data)
