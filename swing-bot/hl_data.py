"""Hyperliquid perpetuals: hourly funding and daily bars from the free public API (no key). Sharded downloads."""

import json
from pathlib import Path
import sys
import time
import urllib.request

import pandas as pd

API = "https://api.hyperliquid.xyz/info"


def ask(body):
    for attempt in range(8):
        try:
            req = urllib.request.Request(API, json.dumps(body).encode(), {"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as error:  # noqa: BLE001
            time.sleep(min(60, 5 * 2 ** attempt) if "429" in str(error) else 3)
    raise RuntimeError(str(body))


def main(shard, shards, folder):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    coins = [a["name"] for a in ask({"type": "meta"})["universe"]]
    print(len(coins), "Coins")
    now = int(time.time() * 1000)
    out = {}
    for name in coins[shard::shards]:
        bars = ask({"type": "candleSnapshot", "req": {"coin": name, "interval": "1d", "startTime": 1_672_531_200_000, "endTime": now}}) or []
        if not bars:
            continue
        frame = pd.DataFrame({"close": [float(b["c"]) for b in bars], "high": [float(b["h"]) for b in bars], "low": [float(b["l"]) for b in bars], "volume": [float(b["v"]) for b in bars]},
                             index=pd.to_datetime([b["t"] for b in bars], unit="ms"))
        start, fund = bars[0]["t"], []
        while True:
            part = ask({"type": "fundingHistory", "coin": name, "startTime": start})
            time.sleep(1.05)
            if not part:
                break
            fund += [(p["time"], float(p["fundingRate"]), float(p["premium"])) for p in part]
            if len(part) < 400:
                break
            start = part[-1]["time"] + 1
        f = pd.DataFrame(fund, columns=["t", "rate", "premium"])
        f.index = pd.to_datetime(f.t, unit="ms").dt.floor("h")
        out[name] = (frame, f[["rate", "premium"]])
        print(name, len(frame), len(f), flush=True)
    pd.to_pickle(out, folder / f"hl{shard}.pkl")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
