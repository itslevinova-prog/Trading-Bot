"""Download public one-hour candles of all HIP-3 perps on Hyperliquid (no key, market data only)."""
import gzip, json, sys, time, urllib.request

URL = "https://api.hyperliquid.xyz/info"


def ask(body):
    for attempt in range(6):
        try:
            request = urllib.request.Request(URL, json.dumps(body).encode(), {"Content-Type": "application/json"})
            with urllib.request.urlopen(request, timeout=30) as reply:
                return json.load(reply)
        except Exception as error:
            print("retry", type(error).__name__, flush=True)
            time.sleep(5 * (attempt + 1))
    return None


now = int(time.time() * 1000)
out = {"fetched": now, "coins": {}}
for dex in [d["name"] for d in ask({"type": "perpDexs"}) if d]:
    for asset in (ask({"type": "meta", "dex": dex}) or {}).get("universe", []):
        name = asset["name"] if ":" in asset["name"] else f"{dex}:{asset['name']}"
        rows = ask({"type": "candleSnapshot", "req": {"coin": name, "interval": "1h",
                                                     "startTime": now - 5000 * 3_600_000, "endTime": now}}) or []
        out["coins"][name] = [[r["t"] // 1000, *(float(r[k]) for k in "ohlcv")] for r in rows]
        print(name, len(rows), flush=True)
        time.sleep(1.2)
with gzip.open(sys.argv[1], "wt") as handle:
    json.dump(out, handle, separators=(",", ":"))
