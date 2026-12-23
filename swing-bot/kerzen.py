"""Candles around every paper trade for the local overview page (free sources, no keys)."""
import base64
import gzip
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import yfinance as yf

HL_IV = {60: "1m", 300: "5m", 900: "15m", 3600: "1h"}
jobs = json.loads((Path(__file__).parent / "kerzen_jobs.json").read_text())


def fetch(url, body=None):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, None if body is None else json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=20))
        except Exception as error:
            fail = error
            time.sleep(5)
    print("FEHLER", url[:80], fail)
    return []


def candles(src, iv, a, b):
    kind, name = src.split(":", 1)
    if kind == "hl":
        time.sleep(1)
        rows = fetch("https://api.hyperliquid.xyz/info", {"type": "candleSnapshot", "req": {"coin": name, "interval": HL_IV[iv], "startTime": a * 1000, "endTime": b * 1000}})
        return [[r["t"] // 1000, *(float(r[k]) for k in "ohlc")] for r in rows]
    if kind == "bn":
        rows = fetch(f"https://data-api.binance.vision/api/v3/klines?symbol={name}&interval={HL_IV[iv]}&startTime={a * 1000}&endTime={b * 1000}&limit=1000")
        return [[r[0] // 1000, *map(float, r[1:5])] for r in rows]
    frame = yf.Ticker(name).history(interval={3600: "60m"}.get(iv, HL_IV[iv]), prepost=False, auto_adjust=False,
                                    start=datetime.fromtimestamp(a, timezone.utc), end=datetime.fromtimestamp(b + iv, timezone.utc)).dropna(subset=["Close"])
    return [[int(pd.Timestamp(t).timestamp()), *(round(float(row[k]), 4) for k in ("Open", "High", "Low", "Close"))] for t, row in frame.iterrows()]


out = {}
for job in jobs:
    try:
        out[job["k"]] = [r for r in candles(job["src"], job["iv"], job["a"], job["b"]) if job["a"] <= r[0] <= job["b"]]
    except Exception as error:
        print("FEHLER", job["k"], str(error)[:120])
print("SETS", len(out), "LEER", [k for k, v in out.items() if len(v) < 5], "MIN", min(len(v) for v in out.values()))
b = base64.b64encode(gzip.compress(json.dumps(out).encode())).decode()
for i in range(0, len(b), 3000):
    print("DATA", b[i:i + 3000])
