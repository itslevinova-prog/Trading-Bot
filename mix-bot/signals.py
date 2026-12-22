"""Signals of the mix bot (H-048), pure logic without network access.

Dips: 30 neighbouring rules (5 entries x 2 regimes x 3 exits) vote per index ETF; each rule buys up to four equal
steps when an index falls further and sells into strength. Night: 6 rules hold an ETF from the close to the next
open after a weak close inside an uptrend. The share of votes is the position size, so no single setting decides.
"""

import itertools

import numpy as np
import pandas as pd

ETFS = ("SPY", "QQQ", "DIA", "IWM")
ENTRIES = ("RSI2<10", "RSI2<20", "RSI3<20", "RSI4<25", "RSI2<10+IBS<0.3")
REGIMES = ("immer", ">SMA200")
EXITS = ("ueber Vortageshoch", "ueber SMA5", "RSI2>70")
STEPS, GAP, MAX_DAYS = 4, 0.01, 10
NIGHT_LIMITS, NIGHT_TRENDS = (0.2, 0.3, 0.4), (100, 200)
MIN_BARS = 260
COINS, COIN_GAP, COIN_TREND = 30, 0.03, (">SMA200",)   # crypto dips: most traded coins, coin and Bitcoin in an uptrend
NOT_CRYPTO = ("PAXG", "XAUT", "USDC", "FDUSD", "TUSD", "BUSD", "USDP", "USDE", "USD1", "EUR")


def rsi(close, n):
    change = close.diff()
    up = change.clip(lower=0).ewm(alpha=1 / n, adjust=False).mean()
    down = (-change.clip(upper=0)).ewm(alpha=1 / n, adjust=False).mean()
    return (100 * up / (up + down)).fillna(50)


def closing_place(frame):
    """0 = closed at the low of the day, 1 = closed at the high."""
    return ((frame.Close - frame.Low) / (frame.High - frame.Low).replace(0, np.nan)).fillna(0.5)


def conditions(frame):
    c, ibs = frame.Close, closing_place(frame)
    r2, r3, r4 = rsi(c, 2), rsi(c, 3), rsi(c, 4)
    entry = {"RSI2<10": r2 < 10, "RSI2<20": r2 < 20, "RSI3<20": r3 < 20, "RSI4<25": r4 < 25, "RSI2<10+IBS<0.3": (r2 < 10) & (ibs < 0.3)}
    regime = {"immer": c > 0, ">SMA200": c > c.rolling(200).mean()}
    exits = {"ueber Vortageshoch": c > frame.High.shift(1), "ueber SMA5": c > c.rolling(5).mean(), "RSI2>70": r2 > 70}
    return entry, regime, exits


def ladder(close, entry, exit_, gap=GAP):
    """Steps held after every close (0..STEPS) of one rule."""
    held, last, start, out = 0, 0.0, 0, []
    for t, price in enumerate(close):
        if held:
            if exit_[t] or t - start >= MAX_DAYS:
                held = 0
            elif held < STEPS and price < last * (1 - gap):
                held, last = held + 1, price
        elif t and entry[t]:
            held, last, start = 1, price, t
        out.append(held)
    return out


def dip_share(frame, gap=GAP, regimes=REGIMES, allowed=None):
    """Position after every close as a share of the full size of this market (0..1).
    `allowed`: days on which a new position may start (open ones are finished by their own rules)."""
    entry, regime, exits = conditions(frame)
    close = frame.Close.tolist()
    total, fine = np.zeros(len(close)), True if allowed is None else allowed
    for e, g, x in itertools.product(ENTRIES, regimes, EXITS):
        total += ladder(close, (entry[e] & regime[g] & fine).tolist(), exits[x].tolist(), gap)
    return pd.Series(total / (STEPS * len(ENTRIES) * len(regimes) * len(EXITS)), frame.index)


def coin_shares(frames, volume, bitcoin):
    """coin -> dip share per day. `volume`: daily dollar volume, one column per coin; `bitcoin`: its daily closes."""
    rank = volume.rolling(30, min_periods=20).mean().rank(axis=1, ascending=False)
    calm = bitcoin > bitcoin.rolling(200, min_periods=100).mean()
    top = (rank <= COINS).mul(calm.reindex(rank.index).fillna(False), axis=0).astype(bool)
    return {c: dip_share(f, COIN_GAP, COIN_TREND, top[c].reindex(f.index).fillna(False)) for c, f in frames.items()
            if len(f) >= 200 and top[c].any() and not c.startswith(NOT_CRYPTO)}


def night_share(frame):
    """Share of the night rules that want to hold this ETF from this close to the next open (0..1)."""
    ibs = closing_place(frame)
    votes = [(frame.Close > frame.Close.rolling(n).mean()) & (ibs < limit) for limit, n in itertools.product(NIGHT_LIMITS, NIGHT_TRENDS)]
    return sum(v.astype(float) for v in votes) / len(votes)


def facts(frame):
    """What the report says about the last close."""
    c = frame.Close
    down = 0
    while down + 1 < len(c) and c.iloc[-1 - down] < c.iloc[-2 - down]:
        down += 1
    return {"rsi2": round(float(rsi(c, 2).iloc[-1]), 1), "place": round(float(closing_place(frame).iloc[-1]), 2), "down": down,
            "trend": bool(c.iloc[-1] > c.rolling(200).mean().iloc[-1])}
