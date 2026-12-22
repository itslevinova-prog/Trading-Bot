"""All Binance USDT perpetuals incl. delisted ones: daily bars and funding from the free public archive (no key)."""

from concurrent.futures import ThreadPoolExecutor
import io
from pathlib import Path
import re
import sys
import time
import urllib.parse
import urllib.request
import zipfile

import pandas as pd

LIST = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision?delimiter=/&prefix="
FILE = "https://data.binance.vision/"


def get(url):
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.parse.quote(url, safe=":/?=&%"), timeout=60) as r:
                return r.read()
        except Exception as error:  # noqa: BLE001
            if "404" in str(error):
                return None
            time.sleep(2 * attempt + 1)
    raise RuntimeError(url)


def listing(prefix, tag):
    out, marker = [], ""
    while True:
        text = get(f"{LIST}{prefix}" + (f"&marker={marker}" if marker else "")).decode()
        found = re.findall(rf"<{tag}>([^<]+)</{tag}>", text)
        out += [f for f in found if f != prefix]
        if "<IsTruncated>true" not in text:
            return out
        nxt = re.findall(r"<NextMarker>([^<]+)</NextMarker>", text)
        marker = nxt[0] if nxt else found[-1]


def table(path, columns):
    with zipfile.ZipFile(io.BytesIO(get(FILE + path))) as z:
        frame = pd.read_csv(z.open(z.namelist()[0]), header=None, low_memory=False)
    frame = frame[pd.to_numeric(frame[0], errors="coerce").notna()].astype(float)
    return frame.iloc[:, :len(columns)].set_axis(columns, axis=1)


def symbol_data(symbol):
    k = [f for f in listing(f"data/futures/um/monthly/klines/{symbol}/1d/", "Key") if f.endswith(".zip")]
    bars = pd.concat([table(f, ["t", "open", "high", "low", "close", "volume", "end", "quote"]) for f in k]) if k else None
    f = [f for f in listing(f"data/futures/um/monthly/fundingRate/{symbol}/", "Key") if f.endswith(".zip")]
    fund = pd.concat([table(x, ["t", "hours", "rate"]) for x in f]) if f else None
    return symbol, bars, fund


def build(folder):
    path = Path(folder) / "perps.pkl"
    if path.exists():
        return pd.read_pickle(path)
    names = [p.split("/")[-2] for p in listing("data/futures/um/monthly/klines/", "Prefix") if p.count("/") > 5 or p.endswith("USDT/")]
    names = sorted({n for n in names if n.endswith("USDT") and "_" not in n})
    print(len(names), "Kontrakte", flush=True)
    out = {}
    with ThreadPoolExecutor(24) as pool:
        for i, (s, bars, fund) in enumerate(pool.map(symbol_data, names)):
            if bars is None or not len(bars):
                continue
            bars.index = pd.to_datetime(bars.t, unit="ms").dt.normalize()
            bars = bars[~bars.index.duplicated()].sort_index()[["open", "high", "low", "close", "quote"]]
            bars["funding"] = 0.0
            if fund is not None:
                day = pd.to_datetime(fund.t, unit="ms").dt.normalize()
                bars["funding"] = fund.rate.groupby(day.to_numpy()).sum().reindex(bars.index).fillna(0)
            out[s] = bars
            if i % 100 == 0:
                print(i, s, flush=True)
    Path(folder).mkdir(parents=True, exist_ok=True)
    pd.to_pickle(out, path)
    return out


if __name__ == "__main__":
    d = build("crypto")
    live = max(v.index[-1] for v in d.values())
    print(len(d), "Perps,", sum(v.index[-1] < live - pd.Timedelta(days=5) for v in d.values()), "davon inzwischen geloescht, Stand", live.date())
    print({y: sum(v.index[0].year == y for v in d.values()) for y in range(2019, 2027)}, "neue je Jahr")
