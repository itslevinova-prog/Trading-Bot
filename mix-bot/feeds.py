"""Free market data of the mix bot without any key: Yahoo Finance, Hyperliquid and the public Binance spot data API."""

from datetime import datetime, timezone
import json
import math
import time
import urllib.request

import pandas as pd

HYPERLIQUID = "https://api.hyperliquid.xyz/info"
BINANCE_SPOT = "https://data-api.binance.vision/api/v3/ticker/24hr"
DAY = 86_400
MINUTE_HISTORY = 28 * DAY
MAX_GAP = 0.02           # a larger price difference means that both venues list a different coin


class FeedError(RuntimeError):
    pass


def number(value):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None


def fetch(url, payload=None, tries=4):
    request = urllib.request.Request(url, data=None if payload is None else json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json", "User-Agent": "paper-research"})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except (OSError, ValueError) as error:
            failure = error
            time.sleep(4 * (attempt + 1))
    raise FeedError(f"{url}: {failure}")


def yahoo(symbols, **options):
    import yfinance as yf
    failure = "no data"
    for attempt in range(3):
        try:
            data = yf.download(list(symbols), group_by="ticker", auto_adjust=False, progress=False, threads=False, **options)
        except Exception as error:  # yfinance raises many different exception types
            data, failure = None, str(error)
        if data is not None and not data.empty:
            return data
        time.sleep(5 * (attempt + 1))
    raise FeedError(f"Yahoo: {failure}")


def daily(symbols):
    """symbol -> frame with raw prices, prices adjusted for dividends (for the signals) and the dividend yield of the day."""
    data, out = yahoo(symbols, period="3y", interval="1d"), {}
    for symbol in symbols:
        f = data[symbol].dropna(subset=["Open", "High", "Low", "Close", "Adj Close"])
        if len(f) < 260:
            raise FeedError(f"Yahoo: only {len(f)} days for {symbol}")
        f.index = pd.to_datetime(f.index).tz_localize(None).normalize()
        factor = f["Adj Close"] / f["Close"]
        adjusted = pd.DataFrame({k: f[k] * factor for k in ("Open", "High", "Low", "Close")})
        dividend = (1 - factor.shift(1) / factor).fillna(0)
        out[symbol] = {"raw": f[["Open", "High", "Low", "Close"]], "adjusted": adjusted, "yield": dividend.where(dividend > 1e-5, 0.0)}
    return out


def minutes(symbols, start, end, now):
    """symbol -> {bar start: open price} including trading after the close."""
    start, out = max(start, now - MINUTE_HISTORY), {s: {} for s in symbols}
    while start < end:
        stop = min(end, start + 6 * DAY)
        data = yahoo(symbols, interval="1m", prepost=True, start=datetime.fromtimestamp(start, timezone.utc), end=datetime.fromtimestamp(stop, timezone.utc))
        for symbol in symbols:
            if symbol in data.columns.get_level_values(0):
                for ts, price in data[symbol]["Open"].dropna().items():
                    out[symbol][int(pd.Timestamp(ts).timestamp())] = float(price)
        start = stop
    return out


def spot_symbol(coin):
    """Hyperliquid name -> (Binance spot symbol, factor); kPEPE is 1000 PEPE."""
    return (f"{coin[1:]}USDT", 1000.0) if coin.startswith("k") and coin[1:].isupper() else (f"{coin}USDT", 1.0)


def crypto():
    """coin -> spot, perp, daily volume of the smaller market; only coins that are the same on both venues."""
    meta, contexts = fetch(HYPERLIQUID, {"type": "metaAndAssetCtxs"})
    spot = {row["symbol"]: row for row in fetch(BINANCE_SPOT)}
    out = {}
    for asset, context in zip(meta["universe"], contexts):
        symbol, factor = spot_symbol(asset["name"])
        row = spot.get(symbol)
        if asset.get("isDelisted") or not row:
            continue
        bid, ask, perp = number(row.get("bidPrice")), number(row.get("askPrice")), number(context.get("midPx"))
        if not bid or not ask or not perp or ask / bid > 1.02:
            continue
        price = (bid + ask) / 2 * factor
        if abs(perp / price - 1) <= MAX_GAP:
            out[asset["name"]] = {"spot": price, "perp": perp, "volume": min(number(context.get("dayNtlVlm")) or 0.0, number(row.get("quoteVolume")) or 0.0)}
    if len(out) < 50:
        raise FeedError(f"only {len(out)} coins with prices")
    return out


def funding(coin, start, end, pause=0.6):
    """Sum of the hourly funding rates in [start, end) and their number."""
    time.sleep(pause)   # stays far below the free request limit
    rows = fetch(HYPERLIQUID, {"type": "fundingHistory", "coin": coin, "startTime": int(start * 1000), "endTime": int(end * 1000) - 1})
    rates = [float(row["fundingRate"]) for row in rows]
    return sum(rates), len(rates)
