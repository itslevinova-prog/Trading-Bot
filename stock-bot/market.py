"""Free US stock data from Yahoo Finance (yfinance, no key). Converts to bar tuples."""

import logging
import math

import pandas as pd
import yfinance as yf


class MarketDataError(RuntimeError):
    pass


def _bars(frame):
    bars = []
    for ts, row in frame.iterrows():
        values = [row.get(key) for key in ("Open", "High", "Low", "Close", "Volume")]
        if any(value is None or (isinstance(value, float) and math.isnan(value)) for value in values):
            continue
        bars.append((int(pd.Timestamp(ts).timestamp()), *map(float, values[:4]), float(values[4])))
    return bars


def download(tickers, period, interval):
    """Return {ticker: [bars]} for regular trading hours."""
    try:
        data = yf.download(
            list(tickers), period=period, interval=interval, group_by="ticker", auto_adjust=False,
            prepost=False, progress=False, threads=True,
        )
    except Exception as error:  # yfinance raises many different exception types
        raise MarketDataError(str(error)) from error
    if data is None or data.empty:
        raise MarketDataError(f"no {interval} data")
    result = {}
    available = set(data.columns.get_level_values(0)) if isinstance(data.columns, pd.MultiIndex) else set()
    for ticker in tickers:
        if ticker in available:
            bars = _bars(data[ticker])
            if bars:
                result[ticker] = bars
    missing = sorted(set(tickers) - set(result))
    if missing:
        logging.info("No %s data for %s", interval, ", ".join(missing[:10]))
    return result
