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
PAUSE = 1.4              # seconds between Hyperliquid requests, stays below the free limit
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


def closing_price(symbol, day):
    """Last regular price of `day` from the quote data; None if Yahoo already shows another day."""
    import yfinance as yf
    try:
        ticker = yf.Ticker(symbol)
        ticker.history(period="5d")
        quote = ticker.get_history_metadata()
        moment = quote["regularMarketTime"]
        moment = pd.Timestamp(moment, unit="s", tz="UTC") if isinstance(moment, (int, float)) else pd.Timestamp(moment)
        if moment.tz_convert("America/New_York").date() != day:
            return None
        return number(quote["regularMarketPrice"])
    except Exception:  # yfinance raises many different exception types
        return None


def fill_last_close(symbol, frame):
    """Yahoo leaves the close of the last session empty for hours after the bell (seen on 22.12.2026)."""
    known = frame.dropna(subset=["Open", "High", "Low"])
    if known.empty or not pd.isna(known["Close"].iloc[-1]):
        return frame
    last = known.index[-1]
    price = closing_price(symbol, pd.Timestamp(last).date())
    if price is None:
        raise FeedError(f"Yahoo: no close of {pd.Timestamp(last).date()} for {symbol} yet")
    frame = frame.copy()
    frame.loc[last, ["Close", "Adj Close"]] = price      # the newest bar is never adjusted
    frame.loc[last, "High"] = max(frame.loc[last, "High"], price)
    frame.loc[last, "Low"] = min(frame.loc[last, "Low"], price)
    return frame


def daily(symbols):
    """symbol -> frame with raw prices, prices adjusted for dividends (for the signals) and the dividend yield of the day."""
    data, out = yahoo(symbols, period="3y", interval="1d"), {}
    for symbol in symbols:
        f = fill_last_close(symbol, data[symbol]).dropna(subset=["Open", "High", "Low", "Close", "Adj Close"])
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


def perps():
    """coin -> middle price and dollar volume of the last 24 hours of every listed Hyperliquid perpetual."""
    meta, contexts = fetch(HYPERLIQUID, {"type": "metaAndAssetCtxs"})
    out = {}
    for asset, context in zip(meta["universe"], contexts):
        price = number(context.get("midPx"))
        if price and not asset.get("isDelisted"):
            out[asset["name"]] = {"perp": price, "volume": number(context.get("dayNtlVlm")) or 0.0}
    if len(out) < 80:
        raise FeedError(f"only {len(out)} perpetuals with prices")
    return out


def crypto(listed=None):
    """coin -> spot, perp, daily volume of the smaller market; only coins that are the same on both venues."""
    spot, out = {row["symbol"]: row for row in fetch(BINANCE_SPOT)}, {}
    for coin, market in (listed or perps()).items():
        symbol, factor = spot_symbol(coin)
        row = spot.get(symbol)
        if not row:
            continue
        bid, ask = number(row.get("bidPrice")), number(row.get("askPrice"))
        if not bid or not ask or ask / bid > 1.02:
            continue
        price = (bid + ask) / 2 * factor
        if abs(market["perp"] / price - 1) <= MAX_GAP:
            out[coin] = {"spot": price, "perp": market["perp"], "volume": min(market["volume"], number(row.get("quoteVolume")) or 0.0)}
    if len(out) < 50:
        raise FeedError(f"only {len(out)} coins with prices")
    return out


def candles(coin, now, days=330, pause=PAUSE):
    """Finished daily bars (UTC) of a perpetual with the dollar volume."""
    time.sleep(pause)
    request = {"coin": coin, "interval": "1d", "startTime": int((now - days * DAY) * 1000), "endTime": int(now * 1000)}
    rows = [r for r in fetch(HYPERLIQUID, {"type": "candleSnapshot", "req": request}) if r["t"] / 1000 + DAY <= now]
    index = pd.to_datetime([r["t"] for r in rows], unit="ms").normalize()
    frame = pd.DataFrame({name: [float(r[key]) for r in rows] for name, key in (("Open", "o"), ("High", "h"), ("Low", "l"), ("Close", "c"), ("Volume", "v"))}, index)
    frame["Volume"] *= frame["Close"]
    return frame[~frame.index.duplicated()]


def five_minutes(coin, start, now, pause=3.0):
    """Finished five-minute bars as (start, open, high, low, close); Hyperliquid keeps about 17 days."""
    time.sleep(pause)
    request = {"coin": coin, "interval": "5m", "startTime": int(start * 1000), "endTime": int(now * 1000)}
    rows = fetch(HYPERLIQUID, {"type": "candleSnapshot", "req": request})
    return [(int(r["t"] // 1000), *(float(r[k]) for k in "ohlc")) for r in rows if r["t"] / 1000 + 300 <= now]


def funding(coin, start, end, pause=PAUSE):
    """Sum of the hourly funding rates in [start, end) and their number."""
    time.sleep(pause)
    rows = fetch(HYPERLIQUID, {"type": "fundingHistory", "coin": coin, "startTime": int(start * 1000), "endTime": int(end * 1000) - 1})
    rates = [float(row["fundingRate"]) for row in rows]
    return sum(rates), len(rates)
