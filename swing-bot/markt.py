"""Check which free quote sources a local HTML page may call (CORS), keyless."""
import json
import time
import urllib.request

HL = "https://api.hyperliquid.xyz/info"


def call(url, body=None, headers=None, method=None):
    data = None if body is None else json.dumps(body).encode()
    head = {"Origin": "null", "Content-Type": "application/json", **(headers or {})}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, head, method=method), timeout=20) as r:
            return r.status, dict(r.headers), r.read()
    except Exception as e:
        return getattr(e, "code", str(e)), dict(getattr(e, "headers", {}) or {}), b""


def cors(h):
    return {k: v for k, v in h.items() if k.lower().startswith("access-control")}


pre = {"Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "content-type"}
s, h, _ = call(HL, None, pre, "OPTIONS"); print("HL OPTIONS", s, cors(h))
s, h, b = call(HL, {"type": "metaAndAssetCtxs", "dex": "xyz"}); print("HL xyz", s, cors(h))
meta, ctx = json.loads(b)
rows = [(m["name"], c["markPx"], c["prevDayPx"], round(float(c["dayNtlVlm"]) / 1e6, 1)) for m, c in zip(meta["universe"], ctx) if not m.get("isDelisted")]
print("CTX", json.dumps(ctx[0]))
print("XYZ", json.dumps(sorted(rows, key=lambda r: -r[3])))
s, h, b = call(HL, {"type": "metaAndAssetCtxs"}); print("HL perp", s, len(b))
meta, ctx = json.loads(b)
rows = [(m["name"], c["markPx"], c["prevDayPx"], round(float(c["dayNtlVlm"]) / 1e6, 1)) for m, c in zip(meta["universe"], ctx) if not m.get("isDelisted")]
print("PERP", json.dumps(sorted(rows, key=lambda r: -r[3])[:45]))
now = int(time.time() * 1000)
for coin in ["xyz:XYZ100", "xyz:SP500", "BTC"]:
    for iv, span in [("15m", 24 * 3600), ("5m", 24 * 3600)]:
        s, h, b = call(HL, {"type": "candleSnapshot", "req": {"coin": coin, "interval": iv, "startTime": now - span * 1000, "endTime": now}})
        c = json.loads(b or "[]"); print("CANDLE", coin, iv, s, len(c), len(b), c[-1:] )
for u in ["https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=15m&limit=2",
          "https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=15m&limit=2",
          "https://query1.finance.yahoo.com/v8/finance/chart/NQ=F?interval=5m&range=1d"]:
    s, h, b = call(u, None, {"User-Agent": "Mozilla/5.0"}); print(u.split("/")[2], s, cors(h), b[:120])
