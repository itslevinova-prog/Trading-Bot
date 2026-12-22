"""Five-minute bars of large Binance perpetuals since 2020 from the free public archive (H-050). No key."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from crypto_data import listing, table

COINS = ["BTC", "ETH", "BNB", "XRP", "ADA", "LTC", "LINK", "DOGE", "SOL", "AVAX", "DOT", "BCH", "TRX", "ETC", "NEAR", "SUI"]
# never looked at before the panic rule was fixed (H-050 holdout)
HOLDOUT = ["XLM", "ATOM", "UNI", "AAVE", "FIL", "EOS", "ALGO", "XTZ", "ZEC", "DASH", "SAND", "MANA", "ICP", "APT", "ARB", "OP", "INJ", "FTM", "MATIC", "CRV"]
COLUMNS = ["t", "open", "high", "low", "close", "volume", "end", "quote"]


def one(coin):
    s = f"{coin}USDT"
    month = [f for f in listing(f"data/futures/um/monthly/klines/{s}/5m/", "Key") if f.endswith(".zip")]
    done = max(f[-11:-4] for f in month)
    if done < "2026-11":        # renamed or delisted: no daily files needed
        done = "2099"
    day = [f for f in listing(f"data/futures/um/daily/klines/{s}/5m/", "Key") if f.endswith(".zip") and f[-14:-7] > done]
    f = pd.concat([table(x, COLUMNS) for x in month + day])
    f.index = pd.to_datetime(f.t, unit="ms")
    f = f[~f.index.duplicated()].sort_index()[["open", "high", "low", "close", "quote"]]
    return coin, f.astype(np.float64)


def load(folder="crypto5m", coins=None, name="bars.pkl"):
    path = Path(folder) / name
    if not path.exists():
        path.parent.mkdir(exist_ok=True)
        with ThreadPoolExecutor(8) as pool:
            pd.to_pickle(dict(pool.map(one, coins or COINS)), path)
    return pd.read_pickle(path)
