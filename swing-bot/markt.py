"""Record quotes for building and testing the local overview page (keyless, free)."""
import base64
import gzip
import json
import time
import urllib.request

HL = "https://api.hyperliquid.xyz/info"
COINS = ("xyz:XYZ100 xyz:SP500 xyz:GOLD xyz:CL xyz:NVDA xyz:TSLA xyz:AAPL BTC ETH SOL XRP HYPE xyz:INTC xyz:QCOM xyz:ANT DOT SUI ADA NEAR kPEPE LTC "
         "xyz:AMD xyz:PLTR xyz:COST xyz:MSFT xyz:AMZN xyz:META xyz:GOOGL xyz:SILVER DOGE LINK xyz:JP225 xyz:EUR").split()
SPANS = {"15m": 1, "1h": 7, "4h": 30}


def post(body):
    for i in range(5):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(HL, json.dumps(body).encode(), {"Content-Type": "application/json"}), timeout=20))
        except Exception:
            time.sleep(8)


now = int(time.time() * 1000)
out = {"at": now, "mids": {**post({"type": "allMids"}), **post({"type": "allMids", "dex": "xyz"})}, "c": {}}
for coin in COINS:
    for iv, days in SPANS.items():
        c = post({"type": "candleSnapshot", "req": {"coin": coin, "interval": iv, "startTime": now - days * 86400000, "endTime": now}})
        out["c"][f"{coin}|{iv}"] = [[x["t"], x["o"], x["h"], x["l"], x["c"], x["v"]] for x in c or []]
        time.sleep(1.2)
print("MIDS", len(out["mids"]), "SETS", len(out["c"]), min((len(v), k) for k, v in out["c"].items()))
b = base64.b64encode(gzip.compress(json.dumps(out).encode())).decode()
for i in range(0, len(b), 3000):
    print("DATA", b[i:i + 3000])
