"""Free prices without a key: Binance spot for coins, Yahoo for ETFs."""

import importlib.util
from pathlib import Path

import pandas as pd

spec = importlib.util.spec_from_file_location("mix_feeds", Path(__file__).resolve().parents[1] / "mix-bot" / "feeds.py")
mix = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mix)
FeedError = mix.FeedError
COINS, ETFS = ("BTC", "ETH", "SOL"), ("QQQ", "GLD")
COMPARE = ("SPY",)          # only shown, to see whether the S&P 500 confirms a move of the Nasdaq
KLINES = "https://data-api.binance.vision/api/v3/klines?symbol={}USDT&interval={}&limit={}"
FRESH = 30 * 60
DAYS = (10, 20, 30, 50, 100, 200)
SHOWN = 120                 # daily closes written to the snapshot


def votes(closes):
    """The 18 trend rules of the trend bot (H-052) on daily closes: +1 up, -1 down, 0 undecided."""
    now, out = closes[-1], {}
    sign = lambda x: (x > 0) - (x < 0)  # noqa: E731
    for n in DAYS:
        if len(closes) <= n + 1:
            continue
        out[f"Schnitt {n} T"] = sign(now - sum(closes[-n:]) / n)
        out[f"Momentum {n} T"] = sign(now - closes[-1 - n])
        state = 0
        for i in range(n, len(closes)):
            window = closes[i - n:i]
            state = 1 if closes[i] >= max(window) else -1 if closes[i] <= min(window) else state
        out[f"Ausbruch {n} T"] = state
    return out


def snapshot(now):
    """Current prices plus history. An ETF is tradable only while its last minute bar is fresh (market open)."""
    prices, tradable, daily, hourly = {}, [], {}, {}
    for coin in COINS:
        bars = mix.fetch(KLINES.format(coin, "1d", 420))
        hours = mix.fetch(KLINES.format(coin, "1h", 72))
        daily[coin] = [[pd.Timestamp(r[0], unit="ms").strftime("%Y-%m-%d"), float(r[4])] for r in bars]
        hourly[coin] = [[pd.Timestamp(r[0], unit="ms").strftime("%m-%d %H:%M"), *(float(v) for v in r[1:5])] for r in hours]
        if hours[-1][0] / 1000 < now - 2 * 3600:
            raise FeedError(f"Binance: old bars for {coin}")
        prices[coin] = float(hours[-1][4])
        tradable.append(coin)
    days = mix.yahoo(ETFS + COMPARE, period="2y", interval="1d")
    hours = mix.yahoo(ETFS + COMPARE, period="10d", interval="60m")
    minutes = mix.yahoo(ETFS, period="5d", interval="1m")
    for etf in ETFS + COMPARE:
        close = days[etf]["Close"].dropna()
        daily[etf] = [[pd.Timestamp(t).strftime("%Y-%m-%d"), round(float(v), 2)] for t, v in close.items()]
        bars = hours[etf][["Open", "High", "Low", "Close"]].dropna()
        hourly[etf] = [[pd.Timestamp(i).tz_convert("UTC").strftime("%m-%d %H:%M"), *(round(float(v), 2) for v in row)] for i, row in zip(bars.index, bars.to_numpy())]
        if etf in COMPARE:
            continue
        last = minutes[etf]["Close"].dropna()
        prices[etf] = float(last.iloc[-1])
        if now - pd.Timestamp(last.index[-1]).timestamp() < FRESH:
            tradable.append(etf)
    rules = {a: votes([v for _, v in daily[a]]) for a in COINS + ETFS}
    daily = {a: rows[-SHOWN:] for a, rows in daily.items()}
    return {"time": now, "prices": prices, "tradable": tradable, "trend_rules": rules, "daily_close": daily, "hourly_utc_open_high_low_close": hourly}
