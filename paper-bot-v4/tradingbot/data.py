"""Kursdaten von Binance (öffentlich) mit CSV-Cache und Lückenprüfung."""
import os

import ccxt
import pandas as pd

from .config import Config

EPOCH = pd.Timestamp("1970-01-01", tz="UTC")


def make_exchange():
    return ccxt.binance({"enableRateLimit": True})


def rows_to_df(rows) -> pd.DataFrame:
    df = pd.DataFrame(rows, columns=["ts", "open", "high", "low", "close", "volume"])
    df["ts"] = pd.to_datetime(df["ts"], unit="ms", utc=True).astype("datetime64[ns, UTC]")
    return df.drop_duplicates("ts").set_index("ts").sort_index()


def fetch_history(cfg: Config, days: int, symbol: str) -> pd.DataFrame:
    """Lädt Kerzen eines Symbols, cached sie in data/*.csv und lädt später nur Neues nach."""
    ex = make_exchange()
    tf_ms = ex.parse_timeframe(cfg.timeframe) * 1000
    now = ex.milliseconds()
    want_from = now - days * 86_400_000
    os.makedirs("data", exist_ok=True)
    path = os.path.join("data", f"{symbol.replace('/', '_')}_{cfg.timeframe}.csv")

    cached, since = None, want_from
    if os.path.exists(path):
        cached = pd.read_csv(path, index_col="ts")
        cached.index = pd.to_datetime(cached.index, utc=True).astype("datetime64[ns, UTC]")
        if len(cached) and int(cached.index[0].timestamp() * 1000) <= want_from + tf_ms:
            since = int(cached.index[-1].timestamp() * 1000) + tf_ms
        else:
            cached = None  # Cache deckt den gewünschten Zeitraum nicht ab

    rows = []
    while True:
        batch = ex.fetch_ohlcv(symbol, cfg.timeframe, since=since, limit=1000)
        if not batch:
            break
        rows += batch
        since = batch[-1][0] + tf_ms
        if len(batch) < 1000:
            break

    parts = [p for p in (cached, rows_to_df(rows) if rows else None) if p is not None]
    if not parts:
        raise RuntimeError(f"Keine Kursdaten für {symbol} erhalten.")
    df = pd.concat(parts)
    df = df[~df.index.duplicated(keep="last")].sort_index()
    df = df[(df.index - EPOCH) // pd.Timedelta(milliseconds=1) + tf_ms <= now]  # laufende Kerze raus
    df.to_csv(path)
    return df[df.index >= pd.to_datetime(want_from, unit="ms", utc=True)]


def find_gaps(df: pd.DataFrame, tf_s: int) -> pd.Series:
    """Fehlende Kerzen: Index = Zeitpunkt nach der Lücke, Wert = Länge der Lücke."""
    d = df.index.to_series().diff().dropna()
    return d[d > pd.Timedelta(seconds=tf_s * 1.5)]


def fetch_all(cfg: Config, days: int) -> dict:
    return {s: fetch_history(cfg, days, s) for s in cfg.symbol_list}


def trim_to_common(dfs: dict) -> dict:
    """Alle Symbole auf den gemeinsamen Zeitraum beschneiden (kein Symbol 'fehlt' am Anfang/Ende)."""
    if len(dfs) == 1:
        return dict(dfs)
    start = max(d.index[0] for d in dfs.values())
    end = min(d.index[-1] for d in dfs.values())
    if start >= end:
        raise ValueError("Die Symbole haben keinen gemeinsamen Zeitraum.")
    return {s: d.loc[start:end] for s, d in dfs.items()}


def drop_unclosed(df: pd.DataFrame, tf_s: int, now) -> pd.DataFrame:
    """Nur Kerzen behalten, die zum Zeitpunkt 'now' bereits abgeschlossen sind."""
    return df[(df.index + pd.Timedelta(seconds=tf_s)) <= pd.Timestamp(now)]
