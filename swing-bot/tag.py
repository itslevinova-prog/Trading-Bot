"""Why is the last US session missing from the daily bars? Print what Yahoo returns."""
import pandas as pd
import yfinance as yf

S = ["SPY", "QQQ", "DIA", "IWM"]
for label, opts in {"3y": dict(period="3y"), "5d": dict(period="5d"), "start": dict(start="2026-12-15", end="2026-12-24")}.items():
    for many in (True, False):
        d = yf.download(S if many else "SPY", group_by="ticker", auto_adjust=False, progress=False, threads=False, interval="1d", **opts)
        f = d["SPY"] if "SPY" in d.columns.get_level_values(0) else d
        print("DAILY", label, "many" if many else "one"); print(f.tail(3).to_string())
for s in S:
    m = yf.download(s, group_by="ticker", auto_adjust=False, progress=False, threads=False, interval="1m", prepost=False, start="2026-12-21", end="2026-12-23")[s]
    m.index = m.index.tz_convert("America/New_York")
    for day, g in m.groupby(m.index.date):
        g = g.dropna(subset=["Close"])
        print("MIN", s, day, len(g), g.index[0].time(), g.index[-1].time(), "O", round(float(g.Open.iloc[0]), 2), "H", round(float(g.High.max()), 2), "L", round(float(g.Low.min()), 2), "C", round(float(g.Close.iloc[-1]), 2))
h = yf.Ticker("SPY").history(period="5d", auto_adjust=False); print("HISTORY"); print(h.tail(3).to_string())
print("META", {k: v for k, v in yf.Ticker("SPY").get_history_metadata().items() if k in ("regularMarketPrice", "regularMarketTime", "previousClose", "chartPreviousClose")})
