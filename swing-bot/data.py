"""Free daily bars from Yahoo Finance for the swing lab (H-048). No key, paper research only."""

from pathlib import Path
import time

import pandas as pd

INDICES = ["^GSPC", "^NDX", "^DJI", "^RUT", "^GDAXI", "^FTSE", "^N225", "^SSMI", "^HSI", "^AXJO", "^GSPTSE", "^FCHI"]
ETFS = ["SPY", "QQQ", "IWM", "DIA", "MDY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IBB", "XBI",
        "EEM", "EFA", "EWJ", "EWG", "EWZ", "FXI", "GLD", "SLV", "TLT", "IEF", "HYG", "USO", "VNQ", "KRE", "ITB"]
LEVERED = ["TQQQ", "UPRO", "SOXL", "TECL", "QLD", "SSO", "SPXL", "UDOW", "TNA", "SQQQ"]
VOL = ["^VIX", "^VIX3M", "^VVIX", "SVXY", "VIXY", "VXX", "SVIX", "UVXY"]
OTHER = ["^IRX", "BTC-USD", "ETH-USD"]
ALL = INDICES + ETFS + LEVERED + VOL + OTHER


def load(folder, names=ALL):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    out = {}
    for name in names:
        path = folder / f"{name.replace('^', '_')}.pkl"
        if not path.exists():
            import yfinance as yf
            for attempt in range(4):
                try:
                    frame = yf.download(name, period="max", interval="1d", auto_adjust=True, progress=False, threads=False)
                except Exception as error:  # yfinance raises many different exception types
                    print(name, error)
                    frame = None
                if frame is not None and len(frame):
                    break
                time.sleep(5 * (attempt + 1))
            if frame is None or not len(frame):
                print("missing", name)
                continue
            if isinstance(frame.columns, pd.MultiIndex):
                frame.columns = frame.columns.get_level_values(0)
            frame = frame[["Open", "High", "Low", "Close", "Volume"]].dropna(subset=["Close"])
            frame.index = pd.to_datetime(frame.index).tz_localize(None)
            frame.to_pickle(path)
        frame = pd.read_pickle(path)
        out[name] = frame[frame.index < pd.Timestamp.now().normalize()]
    return out
