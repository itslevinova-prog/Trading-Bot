"""Daily Binance spot bars for every perpetual in the archive (free, no key)."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re

import pandas as pd

from crypto_data import build, listing, table


def base(perp):
    """1000PEPEUSDT -> (PEPEUSDT, 1000)"""
    m = re.match(r"^(1000000|10000|1000|1M)(?=[A-Z])(.+)$", perp)
    factor = {"1000000": 1e6, "10000": 1e4, "1000": 1e3, "1M": 1e6}
    return (m.group(2), factor[m.group(1)]) if m else (perp, 1.0)


def one(perp):
    symbol, factor = base(perp)
    files = [f for f in listing(f"data/spot/monthly/klines/{symbol}/1d/", "Key") if f.endswith(".zip")]
    files = [f for f in files if f[-11:-4] >= "2019-09"]
    if not files:
        return perp, None
    bars = pd.concat([table(f, ["t", "open", "high", "low", "close", "volume", "end", "quote"]) for f in files])
    unit = bars.t.map(lambda v: 1000 if v > 1e14 else 1)  # microseconds since 2025
    bars.index = pd.to_datetime(bars.t / unit, unit="ms").dt.normalize()
    bars = bars[~bars.index.duplicated()].sort_index()
    return perp, pd.DataFrame({"close": bars.close * factor, "quote": bars.quote})


def spot(folder="crypto"):
    path = Path(folder) / "spot.pkl"
    if path.exists():
        return pd.read_pickle(path)
    with ThreadPoolExecutor(24) as pool:
        out = {k: v for k, v in pool.map(one, list(build(folder))) if v is not None}
    pd.to_pickle(out, path)
    return out
