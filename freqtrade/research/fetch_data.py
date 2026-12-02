"""Download Binance spot history 2020-2023 from data.binance.vision (free, no key).

Runs inside the pinned Freqtrade image. Writes Freqtrade feather candles to
user_data/data/binance and research tables to user_data/research:

- universe_daily.feather: date, pair, quote_volume, rank_24h, rank_7d. Both ranks
  only use days *before* ``date`` (point in time), over all USDT spot symbols
  including later delisted ones.
- funding/<BASE>_USDT.feather: USDT-M perpetual funding history (calc_time, rate).

Survivorship note: ranks include delisted coins, candles are downloaded for them
too. Freqtrade can still only backtest pairs that Binance lists today.
"""

import argparse
import io
import re
import sys
import time
import zipfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

BUCKET = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
FILES = "https://data.binance.vision/"
FIRST_MONTH, LAST_MONTH = "2019-12", "2023-12"
HISTORY_END = pd.Timestamp("2024-01-01", tz="UTC")
STABLE_OR_FIAT = {
    "USDC", "BUSD", "TUSD", "USDP", "PAX", "DAI", "FDUSD", "UST", "USTC", "SUSD", "USDS",
    "USDSB", "AEUR", "EURI", "EUR", "GBP", "AUD", "TRY", "BRL", "RUB", "UAH", "NGN", "ZAR",
    "BIDR", "IDRT", "BVND", "BKRW", "PAXG", "XUSD", "USD1", "RLUSD", "USDE", "BFUSD",
}
LEVERAGED = re.compile(r"^(?P<base>[A-Z0-9]+?)(UP|DOWN|BULL|BEAR)$")
NS = {"s3": "http://s3.amazonaws.com/doc/2006-03-01/"}
SESSION = requests.Session()
SESSION.mount("https://", requests.adapters.HTTPAdapter(pool_connections=64, pool_maxsize=64))


def get(url: str, params=None) -> requests.Response | None:
    for attempt in range(6):
        try:
            response = SESSION.get(url, params=params, timeout=60)
            if response.status_code == 404:
                return None
            response.raise_for_status()
            return response
        except requests.RequestException:
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Download failed: {url}")


def list_prefix(prefix: str, folders: bool) -> list[str]:
    out, marker = [], ""
    while True:
        params = {"prefix": prefix, "marker": marker}
        if folders:
            params["delimiter"] = "/"
        root = ET.fromstring(get(BUCKET, params).content)
        if folders:
            keys = [p.findtext("s3:Prefix", namespaces=NS) for p in root.findall("s3:CommonPrefixes", NS)]
        else:
            keys = [c.findtext("s3:Key", namespaces=NS) for c in root.findall("s3:Contents", NS)]
        out += keys
        if root.findtext("s3:IsTruncated", namespaces=NS) != "true" or not keys:
            return out
        marker = keys[-1]


def months_in_range(keys: list[str]) -> list[str]:
    pattern = re.compile(r"-(\d{4}-\d{2})\.zip$")
    return [k for k in keys if (m := pattern.search(k)) and FIRST_MONTH <= m.group(1) <= LAST_MONTH]


def read_zip_csv(key: str) -> pd.DataFrame | None:
    response = get(FILES + key)
    if response is None:
        return None
    with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
        with archive.open(archive.namelist()[0]) as handle:
            frame = pd.read_csv(handle, header=None)
    if not str(frame.iloc[0, 0]).lstrip("-").isdigit():  # header row in newer files
        frame = frame.iloc[1:]
    return frame


def klines(symbol: str, interval: str) -> pd.DataFrame:
    keys = months_in_range(list_prefix(f"data/spot/monthly/klines/{symbol}/{interval}/", False))
    with ThreadPoolExecutor(8) as pool:
        parts = [p for p in pool.map(read_zip_csv, keys) if p is not None and len(p)]
    if not parts:
        return pd.DataFrame()
    raw = pd.concat(parts, ignore_index=True)
    stamp = pd.to_numeric(raw[0])
    unit = "us" if stamp.max() > 10**14 else "ms"
    frame = pd.DataFrame({
        "date": pd.to_datetime(stamp, unit=unit, utc=True),
        "open": pd.to_numeric(raw[1]), "high": pd.to_numeric(raw[2]),
        "low": pd.to_numeric(raw[3]), "close": pd.to_numeric(raw[4]),
        "volume": pd.to_numeric(raw[5]), "quote_volume": pd.to_numeric(raw[7]),
    })
    frame = frame[frame["date"] < HISTORY_END]
    return frame.drop_duplicates("date").sort_values("date").reset_index(drop=True)


def symbols() -> list[str]:
    folders = list_prefix("data/spot/monthly/klines/", True)
    names = sorted({f.rstrip("/").rsplit("/", 1)[-1] for f in folders})
    usdt = [s for s in names if s.endswith("USDT") and len(s) > 4]
    bases = {s[:-4] for s in usdt}
    keep = []
    for symbol in usdt:
        base = symbol[:-4]
        match = LEVERAGED.match(base)
        if base in STABLE_OR_FIAT or (match and match.group("base") in bases):
            continue
        keep.append(symbol)
    return keep


def save_candles(frame: pd.DataFrame, base: str, timeframe: str, target: Path) -> None:
    columns = ["date", "open", "high", "low", "close", "volume"]
    frame[columns].reset_index(drop=True).to_feather(target / f"{base}_USDT-{timeframe}.feather")


def resample(frame: pd.DataFrame, rule: str) -> pd.DataFrame:
    grouped = frame.set_index("date").resample(rule, label="left", closed="left")
    out = grouped.agg({"open": "first", "high": "max", "low": "min", "close": "last",
                       "volume": "sum", "quote_volume": "sum"}).dropna(subset=["open"])
    return out.reset_index()


def universe(daily: dict[str, pd.DataFrame]) -> pd.DataFrame:
    rows = []
    for symbol, frame in daily.items():
        if frame.empty:
            continue
        rows.append(pd.DataFrame({"date": frame["date"], "pair": f"{symbol[:-4]}/USDT",
                                  "quote_volume": frame["quote_volume"]}))
    volume = pd.concat(rows).pivot_table(index="date", columns="pair", values="quote_volume")
    volume = volume.sort_index().asfreq("1D")
    # Ranks for day D use only completed days before D.
    prev_24h = volume.shift(1)
    prev_7d = volume.rolling(7, min_periods=5).mean().shift(1)
    rank_24h = prev_24h.rank(axis=1, ascending=False, method="first")
    rank_7d = prev_7d.rank(axis=1, ascending=False, method="first")
    out = pd.DataFrame({
        "quote_volume_prev": prev_24h.stack(),
        "rank_24h": rank_24h.stack(),
    }).join(rank_7d.stack().rename("rank_7d"), how="left").reset_index()
    out.columns = ["date", "pair", "quote_volume_prev", "rank_24h", "rank_7d"]
    return out[(out["date"] >= "2020-01-01") & (out["date"] < HISTORY_END)].reset_index(drop=True)


def funding(symbol: str) -> pd.DataFrame:
    keys = months_in_range(list_prefix(f"data/futures/um/monthly/fundingRate/{symbol}/", False))
    parts = [p for p in map(read_zip_csv, keys) if p is not None and len(p)]
    if not parts:
        return pd.DataFrame()
    raw = pd.concat(parts, ignore_index=True)
    frame = pd.DataFrame({"calc_time": pd.to_datetime(pd.to_numeric(raw[0]), unit="ms", utc=True),
                          "rate": pd.to_numeric(raw[2])})
    frame = frame[frame["calc_time"] < HISTORY_END]
    return frame.drop_duplicates("calc_time").sort_values("calc_time").reset_index(drop=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--userdir", type=Path, default=Path("/freqtrade/user_data"))
    parser.add_argument("--top-15m", type=int, default=130)
    parser.add_argument("--top-5m", type=int, default=45)
    args = parser.parse_args()
    candles = args.userdir / "data" / "binance"
    research = args.userdir / "research"
    (research / "funding").mkdir(parents=True, exist_ok=True)
    candles.mkdir(parents=True, exist_ok=True)

    names = symbols()
    print(f"{len(names)} USDT spot symbols (incl. delisted)", flush=True)
    with ThreadPoolExecutor(12) as pool:
        daily = dict(zip(names, pool.map(lambda s: klines(s, "1d"), names)))
    ranks = universe(daily)
    ranks.to_feather(research / "universe_daily.feather")
    best = ranks.groupby("pair")[["rank_24h", "rank_7d"]].min()
    want_15m = sorted(best[(best["rank_7d"] <= args.top_15m) | (best["rank_24h"] <= args.top_15m)].index)
    want_5m = sorted(set(best[best["rank_7d"] <= args.top_5m].index) | {"BTC/USDT", "ETH/USDT"})
    print(f"15m: {len(want_15m)} pairs, 5m: {len(want_5m)} pairs", flush=True)

    def intraday(pair: str) -> tuple[str, int, int]:
        base = pair.split("/")[0]
        symbol = base + "USDT"
        save_candles(daily[symbol], base, "1d", candles)
        m15 = klines(symbol, "15m")
        if m15.empty:
            return pair, 0, 0
        save_candles(m15, base, "15m", candles)
        save_candles(resample(m15, "1h"), base, "1h", candles)
        n5 = 0
        if pair in want_5m:
            m5 = klines(symbol, "5m")
            if not m5.empty:
                save_candles(m5, base, "5m", candles)
                n5 = len(m5)
        rates = funding(symbol)
        if not rates.empty:
            rates.to_feather(research / "funding" / f"{base}_USDT.feather")
        return pair, len(m15), n5

    with ThreadPoolExecutor(6) as pool:
        for pair, n15, n5 in pool.map(intraday, want_15m):
            print(f"{pair}: 15m={n15} 5m={n5}", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    sys.exit(main())
