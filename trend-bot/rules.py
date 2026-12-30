"""Fixed rules of the trend bot (H-052): 18 trend votes on Bitcoin, 4 trend votes on the Nasdaq 100."""

import numpy as np
import pandas as pd

HOUR = 3600
DAYS = (10, 20, 30, 50, 100, 200)
QQQ_DAYS = (50, 100, 150, 200)
BTC_RISK, QQQ_RISK = 0.40, 0.20     # yearly volatility at which a unanimous vote gives a full position
BTC_MAX, QQQ_MAX = 1.0, 1.5
EVERY = 8                           # hours between two Bitcoin decisions
WARMUP = 200 * 24 + 1               # hourly bars every vote needs


def btc_votes(close):
    """Eighteen columns with -1, 0 or +1 for each hourly bar; only closes up to that bar are used."""
    votes = {}
    for days in DAYS:
        n = days * 24
        votes[f"Schnitt {days} T"] = np.sign(close - close.rolling(n).mean())
        votes[f"Momentum {days} T"] = np.sign(close - close.shift(n))
        before = close.shift(1).rolling(n)
        state = pd.Series(np.nan, close.index)
        state[close >= before.max()] = 1.0
        state[close <= before.min()] = -1.0
        votes[f"Ausbruch {days} T"] = state.ffill()
    return pd.DataFrame(votes)


def btc_targets(close):
    """Weight of the Bitcoin half (-1 to +1, steps of 0.1) and the votes for every decision bar."""
    votes = btc_votes(close)
    volatility = close.pct_change().rolling(24 * 30).std() * (24 * 365) ** 0.5
    size = (BTC_RISK / volatility).clip(upper=BTC_MAX)
    out = pd.DataFrame({"weight": (votes.mean(axis=1, skipna=False) * size * 10).round() / 10, "up": (votes > 0).sum(axis=1),
                        "down": (votes < 0).sum(axis=1), "volatility": volatility})
    hours = close.index // HOUR
    return out[hours % EVERY == 0].dropna()


def qqq_targets(close):
    """Weight of the Nasdaq half (0 to 1.5, steps of 0.1) for every session."""
    up = sum((close > close.rolling(n).mean()).astype(int) for n in QQQ_DAYS)
    volatility = close.pct_change().rolling(20).std() * 252 ** 0.5
    size = (QQQ_RISK / volatility).clip(upper=QQQ_MAX)
    out = pd.DataFrame({"weight": (up / len(QQQ_DAYS) * size * 10).round() / 10, "up": up, "down": len(QQQ_DAYS) - up, "volatility": volatility})
    return out[close.rolling(max(QQQ_DAYS)).mean().notna()].dropna()
