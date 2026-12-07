"""Public market data and daily trader selection for H-042."""

import json
import logging
import math
import re
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from statistics import pstdev
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

LEADERBOARD = "https://stats-data.hyperliquid.xyz/Mainnet/leaderboard"
HYPERLIQUID_INFO = "https://api.hyperliquid.xyz/info"
BINANCE = "https://data-api.binance.vision/api/v3"
# Markets without a Binance USDT spot pair are priced and executed on Hyperliquid
# itself: native perps not listed on Binance and HIP-3 markets (stocks, indices,
# commodities, FX, e.g. "xyz:TSLA"). Their symbols carry this prefix.
HL_PREFIX = "HL:"
COIN_PATTERN = re.compile(r"(?:[a-z0-9]+:)?[A-Za-z0-9]+")
DAY = 24 * 60 * 60
TRADER_COUNT = 10
FILLS_PER_CHECK = 8
ATR_HOURS = 14


class MarketDataError(Exception):
    """An endpoint failed or its response was unusable."""


def read_json(url, payload=None):
    data = None if payload is None else json.dumps(payload).encode()
    request = Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urlopen(request, timeout=10) as response:
            return json.load(response)
    except HTTPError as error:
        raise MarketDataError(f"HTTP {error.code}") from error
    except (URLError, OSError, ValueError) as error:
        raise MarketDataError(type(error).__name__) from error


def finite(value):
    number = float(value)
    if not math.isfinite(number):
        raise ValueError("Expected a finite number")
    return number


def positive_numbers(values):
    numbers = {}
    for name, raw in values:
        try:
            number = finite(raw)
        except (TypeError, ValueError):
            continue
        if number > 0:
            numbers[name] = number
    return numbers


@dataclass(frozen=True)
class Trader:
    wallet: str
    account_value: float
    monthly_roi: float
    volatility: float

    @property
    def score(self):
        return self.monthly_roi / max(self.volatility, 0.0001)


def ranked_candidates(rows):
    traders = {}
    for row in rows:
        try:
            wallet = row["ethAddress"].lower()
            if not re.fullmatch(r"0x[0-9a-f]{40}", wallet):
                continue
            value = finite(row["accountValue"])
            windows = dict(row["windowPerformances"])
            day, week, month, all_time = (
                finite(windows[name]["roi"]) for name in ("day", "week", "month", "allTime")
            )
        except (AttributeError, KeyError, TypeError, ValueError):
            continue
        if value >= 100_000 and week > 0 and 0 < month <= 2 and all_time > 0:
            trader = Trader(wallet, value, month, pstdev((day, week, month, all_time)))
            if wallet not in traders or trader.score > traders[wallet].score:
                traders[wallet] = trader
    return sorted(traders.values(), key=lambda trader: (-trader.score, trader.wallet))


def recent_orders(fills, now):
    cutoff = (now - 30 * DAY) * 1000
    orders = set()
    for fill in fills:
        try:
            timestamp = int(fill["time"])
            order_id = int(fill["oid"])
        except (KeyError, ValueError, TypeError, OverflowError):
            continue
        if cutoff <= timestamp <= now * 1000:
            orders.add(order_id)
    return len(orders)


def refresh_traders(market, state, now):
    """Check candidates in rank order, resuming across polls and runs."""
    day = datetime.fromtimestamp(now, timezone.utc).date().isoformat()
    if state["selection_day"] == day:
        return
    try:
        progress = state["selection_progress"]
        if progress is None or progress["day"] != day:
            candidates = ranked_candidates(market.leaderboard())
            progress = {
                "day": day,
                "remaining": [{**asdict(trader), "score": trader.score} for trader in candidates],
                "qualified": [],
            }
            state["selection_progress"] = progress
        remaining, qualified = progress["remaining"], progress["qualified"]
        for trader in remaining[:FILLS_PER_CHECK]:
            if len(qualified) == TRADER_COUNT:
                break
            trades = recent_orders(market.fills(trader["wallet"]), now)
            remaining.pop(0)
            if trades >= 30:
                qualified.append({**trader, "trades": trades})
    except MarketDataError as error:
        logging.warning("Trader selection will retry: %s", error)
        return
    if len(qualified) == TRADER_COUNT or not remaining:
        state["traders"] = qualified
        state["selection_day"] = day
        state["selection_progress"] = None


def hourly_atr(rows, now):
    try:
        closed = [row for row in rows if int(row[6]) < now * 1000]
        candles = closed[-(ATR_HOURS + 1):]
        if len(candles) != ATR_HOURS + 1:
            return None
        previous_close = finite(candles[0][4])
        ranges = []
        for previous, row in zip(candles, candles[1:]):
            if int(row[0]) - int(previous[0]) != 3600 * 1000:
                return None
            high, low, close = (finite(row[index]) for index in (2, 3, 4))
            if not 0 < low <= close <= high or previous_close <= 0:
                return None
            ranges.append(max(high - low, abs(high - previous_close), abs(low - previous_close)))
            previous_close = close
        value = sum(ranges) / ATR_HOURS
        return value if value > 0 else None
    except (IndexError, KeyError, ValueError, TypeError):
        return None


def hyperliquid_candles(rows):
    """Convert Hyperliquid candles to the Binance kline layout used by hourly_atr."""
    try:
        return [[row["t"], row["o"], row["h"], row["l"], row["c"], row.get("v", "0"), row["T"]] for row in rows]
    except (KeyError, TypeError):
        return []


def dex_mids(data, dex):
    """Mid prices of one Hyperliquid perp dex, keyed by the full coin name."""
    if not isinstance(data, dict):
        raise MarketDataError("Expected a map of mid prices")
    mids = {}
    for coin, price in positive_numbers(data.items()).items():
        name = coin if not dex or coin.startswith(f"{dex}:") else f"{dex}:{coin}"
        if COIN_PATTERN.fullmatch(name):
            mids[name] = price
    return mids


class Market:
    def __init__(self):
        self.pair_day = None
        self.spot_pairs = {}
        self.dex_day = None
        self.dex_names = [""]

    def dexes(self, now):
        """The native perp dex ("") plus every HIP-3 dex, refreshed daily."""
        today = int(now // DAY)
        if self.dex_day != today:
            data = read_json(HYPERLIQUID_INFO, {"type": "perpDexs"})
            if not isinstance(data, list):
                raise MarketDataError("Expected a list of perp dexes")
            names = [
                item["name"] for item in data
                if isinstance(item, dict) and isinstance(item.get("name"), str)
                and re.fullmatch(r"[a-z0-9]+", item["name"])
            ]
            self.dex_names = ["", *sorted(set(names))]
            self.dex_day = today
        return self.dex_names

    def leaderboard(self):
        data = read_json(LEADERBOARD)
        rows = data.get("leaderboardRows") if isinstance(data, dict) else None
        if not isinstance(rows, list) or not rows:
            raise MarketDataError("Missing leaderboard rows")
        return rows

    def fills(self, wallet):
        data = read_json(HYPERLIQUID_INFO, {"type": "userFills", "user": wallet})
        if not isinstance(data, list):
            raise MarketDataError("Expected a list of fills")
        return data

    def positions(self, wallet, dexes=("",)):
        """Open directions of one account across all given perp dexes."""
        positions = {}
        for dex in dexes:
            payload = {"type": "clearinghouseState", "user": wallet}
            if dex:
                payload["dex"] = dex
            data = read_json(HYPERLIQUID_INFO, payload)
            try:
                rows = data["assetPositions"]
                if not isinstance(rows, list):
                    raise ValueError("Expected a list of positions")
                for item in rows:
                    position = item["position"]
                    coin = position["coin"]
                    if dex and not coin.startswith(f"{dex}:"):
                        coin = f"{dex}:{coin}"
                    size = finite(position["szi"])
                    if size and COIN_PATTERN.fullmatch(coin):
                        positions[coin] = "long" if size > 0 else "short"
            except (KeyError, TypeError, ValueError) as error:
                raise MarketDataError("Invalid account positions") from error
        return positions

    def mids(self, dexes=("",)):
        mids = {}
        for dex in dexes:
            payload = {"type": "allMids"}
            if dex:
                payload["dex"] = dex
            mids.update(dex_mids(read_json(HYPERLIQUID_INFO, payload), dex))
        return mids

    def pairs(self, now):
        today = int(now // DAY)
        if self.pair_day != today:
            data = read_json(f"{BINANCE}/exchangeInfo?symbolStatus=TRADING")
            try:
                pairs = {
                    row["baseAsset"]: row["symbol"] for row in data["symbols"]
                    if row["quoteAsset"] == "USDT" and row["status"] == "TRADING"
                    and row.get("isSpotTradingAllowed") is True
                }
            except (KeyError, TypeError) as error:
                raise MarketDataError("Invalid spot pairs") from error
            if not pairs:
                raise MarketDataError("Missing USDT spot pairs")
            self.spot_pairs = pairs
            self.pair_day = today
        return self.spot_pairs

    def prices(self):
        data = read_json(f"{BINANCE}/ticker/price")
        try:
            prices = positive_numbers((row["symbol"], row["price"]) for row in data)
        except (KeyError, TypeError) as error:
            raise MarketDataError("Invalid spot price list") from error
        if "BTCUSDT" not in prices:
            raise MarketDataError("Missing BTC spot price")
        return prices

    def atr(self, symbol, now):
        if symbol.startswith(HL_PREFIX):
            request = {"coin": symbol[len(HL_PREFIX):], "interval": "1h",
                       "startTime": (now - (ATR_HOURS + 3) * 3600) * 1000, "endTime": now * 1000}
            rows = read_json(HYPERLIQUID_INFO, {"type": "candleSnapshot", "req": request})
            return hourly_atr(hyperliquid_candles(rows if isinstance(rows, list) else []), now)
        params = urlencode({"symbol": symbol, "interval": "1h", "limit": ATR_HOURS + 2})
        return hourly_atr(read_json(f"{BINANCE}/klines?{params}"), now)
