"""Panic buying of large coins (H-050), pure logic without network access.

A coin falls at least 10 % within four hours and at least four times as much as usual, mostly because leveraged
positions are liquidated. The bot buys five minutes after the signal bar in two halves and sells one half when 25 %,
the other when 50 % of the fall is recovered, at the latest after twelve hours. Five-minute bars, no stop.
"""

from collections import Counter

import numpy as np
import pandas as pd

COINS = ("BTC", "ETH", "BNB", "XRP", "ADA", "LTC", "LINK", "DOGE", "SOL", "AVAX", "DOT", "BCH", "TRX", "ETC", "NEAR", "SUI",
         "XLM", "ATOM", "UNI", "AAVE", "FIL", "ALGO", "XTZ", "ZEC", "DASH", "SAND", "ICP", "APT", "ARB", "OP", "INJ", "CRV", "POL", "S")
BAR = 300                   # seconds
WINDOW, SIGMAS, FALL = 48, 4.0, 0.10
USUAL, USUAL_MIN = 2016, 1000   # one week of bars for the usual movement
HOLD = 144                  # bars
GOALS = (0.25, 0.5)
NORMAL_FALL, MAX_WEIGHT, LONELY = 0.12, 2.5, 0.5
NEEDED = USUAL + WINDOW + 2


def frame(bars):
    """Gapless five-minute grid; a missing bar repeats the last close."""
    f = bars[~bars.index.duplicated()].sort_index()
    f = f.reindex(range(int(f.index[0]), int(f.index[-1]) + BAR, BAR))
    close = f.Close.ffill()
    for name in ("Open", "High", "Low"):
        f[name] = f[name].fillna(close)
    f["Close"] = close
    return f


def signal(f):
    """Size of the fall (positive) where a bar closes in a panic, otherwise 0."""
    r = f.Close.pct_change()
    usual = r.rolling(USUAL, min_periods=USUAL_MIN).std().shift(1) * WINDOW ** 0.5
    move = f.Close.pct_change(WINDOW)
    return (-move).where((move <= -FALL) & (move < -SIGMAS * usual), 0.0).to_numpy()


def advance(f, falls, leg, start, end):
    """Events of one half of one coin for bars in (start, end], in time order. `leg` keeps {"open", "after"}.

    entry: ("in", ts, price, goal, fall)   exit: ("out", ts, price, reason)
    """
    first, o, h = int(f.index[0]), f.Open.to_numpy(), f.High.to_numpy()
    place = lambda ts: int((ts - first) // BAR)  # noqa: E731
    last = min(place(end), len(f) - 1)
    hits, events = np.flatnonzero(falls), []
    while True:
        if leg["open"]:
            p = leg["open"]
            a = max(place(p["ts"]), place(start) + 1, 0)
            stop = place(p["until"])
            above = np.flatnonzero(h[a:min(stop, last + 1)] > p["goal"])
            if len(above):
                i, price, reason = a + int(above[0]), p["goal"], f"{p['back']:.0%} des Absturzes aufgeholt"
            elif stop <= last:
                i, price, reason = stop, float(o[stop]), "nach 12 Stunden geschlossen"
            else:
                return events
            events.append(("out", first + i * BAR, price, reason))
            leg["open"], leg["after"] = None, first + i * BAR
        begin = max(place(leg["after"]) + 1 if leg["after"] else 0, place(start) - 1, 0)
        k = np.searchsorted(hits, begin)
        if k == len(hits) or hits[k] + 2 > last:
            return events
        i = int(hits[k]) + 2
        ts, price, fall = first + i * BAR, float(o[i]), float(falls[hits[k]])
        leg["open"] = {"ts": ts, "goal": price * (1 + leg["back"] * fall), "until": ts + HOLD * BAR, "back": leg["back"]}
        events.append(("in", ts, price, leg["open"]["goal"], fall))


def weight(fall, many):
    """Position size relative to a normal one: larger after deeper falls, half if only one or two coins fall."""
    return min(MAX_WEIGHT, fall / NORMAL_FALL) * (LONELY if many <= 2 else 1.0)


def new_legs(coins):
    return {f"{coin}|{back}": {"open": None, "after": None, "back": back} for coin in coins for back in GOALS}


def all_events(frames, legs, start, end):
    """Events of all coins in time order, exits before entries of the same bar. Entries also tell how many coins
    were in a panic at the same signal bar."""
    out, falling = [], {coin: signal(f) for coin, f in frames.items()}
    many = Counter()
    for coin, f in frames.items():
        many.update(f.index[np.flatnonzero(falling[coin])].tolist())
    for coin in sorted(frames):
        falls = falling[coin]
        for back in GOALS:
            key = f"{coin}|{back}"
            leg = legs.setdefault(key, {"open": None, "after": None, "back": back})
            out += [(e[1], e[0] == "in", key, *e[2:], *([many[e[1] - 2 * BAR]] if e[0] == "in" else [])) for e in advance(frames[coin], falls, leg, start, end)]
    return sorted(out, key=lambda e: e[:3])


def closes(frames):
    return {coin: float(f.Close.iloc[-1]) for coin, f in frames.items()}


def bars_frame(rows):
    """[(start, open, high, low, close), ...] -> frame"""
    return pd.DataFrame([r[1:5] for r in rows], [int(r[0]) for r in rows], ["Open", "High", "Low", "Close"], dtype=float)
