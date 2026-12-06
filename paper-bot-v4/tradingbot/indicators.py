"""Indikatoren und Einstiegssignale (alle rein kausal: nur Vergangenheit)."""
import pandas as pd

from .config import Config


def warmup(cfg: Config) -> int:
    return max(cfg.slow, cfg.trend_period, cfg.atr_period, cfg.adx_period * 3) + 2


def add_indicators(df: pd.DataFrame, cfg: Config) -> pd.DataFrame:
    df = df.copy()
    c, h, l = df["close"], df["high"], df["low"]
    df["fast"] = c.rolling(cfg.fast).mean()
    df["slow"] = c.rolling(cfg.slow).mean()
    df["trend"] = c.rolling(cfg.trend_period).mean() if cfg.trend_period else float("nan")

    prev_close = c.shift()
    tr = pd.concat([h - l, (h - prev_close).abs(), (l - prev_close).abs()], axis=1).max(axis=1)
    df["atr"] = tr.rolling(cfg.atr_period).mean()

    # ADX (Wilder-Glättung)
    up, dn = h.diff(), -l.diff()
    plus_dm = up.where((up > dn) & (up > 0), 0.0)
    minus_dm = dn.where((dn > up) & (dn > 0), 0.0)
    a = 1 / cfg.adx_period
    atr_w = tr.ewm(alpha=a, adjust=False).mean()
    plus_di = 100 * plus_dm.ewm(alpha=a, adjust=False).mean() / atr_w
    minus_di = 100 * minus_dm.ewm(alpha=a, adjust=False).mean() / atr_w
    dx = 100 * (plus_di - minus_di).abs() / (plus_di + minus_di)
    df["adx"] = dx.ewm(alpha=a, adjust=False).mean()

    df["cross_up"] = (df["fast"].shift() <= df["slow"].shift()) & (df["fast"] > df["slow"])
    df["cross_dn"] = (df["fast"].shift() >= df["slow"].shift()) & (df["fast"] < df["slow"])
    trend_ok = (c > df["trend"]) if cfg.trend_period else True
    adx_ok = (df["adx"] >= cfg.adx_min) if cfg.adx_min > 0 else True
    df["entry_ok"] = df["cross_up"] & trend_ok & adx_ok
    return df
