"""Konfiguration: Defaults < JSON-Datei (--config) < Kommandozeile."""
import json
from dataclasses import dataclass, fields

_UNITS = {"m": 60, "h": 3600, "d": 86400, "w": 604800}


def tf_seconds(timeframe: str) -> int:
    """'1h' -> 3600. Unterstützt m, h, d, w."""
    try:
        return int(timeframe[:-1]) * _UNITS[timeframe[-1]]
    except (KeyError, ValueError):
        raise ValueError(f"Unbekanntes Timeframe-Format: {timeframe!r} (z. B. 15m, 1h, 4h, 1d)")


@dataclass
class Config:
    symbols: str = "BTC/USDT,ETH/USDT,SOL/USDT"   # kommagetrennt, alle mit gleicher Quote-Währung
    timeframe: str = "1h"
    fast: int = 20               # schneller SMA
    slow: int = 50               # langsamer SMA
    atr_period: int = 14
    atr_mult: float = 3.0        # Stop-Abstand in ATR
    trailing: int = 1            # 1 = Stop zieht mit (Chandelier), 0 = fester Stop
    trend_period: int = 200      # Einstieg nur wenn Kurs > SMA(trend); 0 = aus
    adx_period: int = 14
    adx_min: float = 20.0        # Einstieg nur bei ADX >= Wert; 0 = aus
    start_cash: float = 1000.0   # virtuelles Startkapital (gemeinsame Kasse)
    fee: float = 0.001           # 0.1 % pro Order (Binance Spot Standard)
    slippage: float = 0.0005     # 0.05 % zusätzliche Slippage
    risk_per_trade: float = 0.01      # max. Verlust pro Trade bis zum Stop, in % des Kapitals
    max_portfolio_risk: float = 0.03  # Summe des offenen Risikos (bis zu den Stops) aller Positionen
    max_open_positions: int = 3       # gleichzeitig offene Positionen
    max_position_pct: float = 0.5     # max. Anteil des Kapitals in EINER Position
    max_daily_loss: float = 0.03      # 3 % Tagesverlust (Gesamtkonto) -> Handel pausiert
    min_notional: float = 10.0   # Fallback, falls die Börse keinen Wert liefert
    poll_seconds: int = 30
    state_file: str = "paper_state.json"
    trades_file: str = "paper_trades.csv"
    log_file: str = "bot.log"
    stop_file: str = "STOP"

    @property
    def symbol_list(self):
        return [s.strip().upper() for s in self.symbols.split(",") if s.strip()]

    def __post_init__(self):
        if isinstance(self.symbols, (list, tuple)):
            self.symbols = ",".join(self.symbols)
        tf_seconds(self.timeframe)
        syms = self.symbol_list
        if not 1 <= len(syms) <= 10:
            raise ValueError("Es sind 1 bis 10 Symbole erlaubt.")
        if len(set(syms)) != len(syms):
            raise ValueError("Doppelte Symbole in 'symbols'.")
        if any("/" not in s for s in syms) or len({s.split("/")[-1] for s in syms}) != 1:
            raise ValueError("Symbole brauchen das Format BASE/QUOTE mit gleicher Quote-Währung "
                             "(z. B. BTC/USDT,ETH/USDT) - sie teilen sich eine Kasse.")
        if not 1 <= self.fast < self.slow:
            raise ValueError("fast muss kleiner als slow sein (und >= 1).")
        if not 0 < self.risk_per_trade <= 0.1:
            raise ValueError("risk_per_trade muss zwischen 0 und 0.1 (=10 %) liegen.")
        if not self.risk_per_trade <= self.max_portfolio_risk <= 0.2:
            raise ValueError("max_portfolio_risk muss zwischen risk_per_trade und 0.2 liegen.")
        if self.max_open_positions < 1:
            raise ValueError("max_open_positions muss >= 1 sein.")
        if not 0 < self.max_position_pct <= 1:
            raise ValueError("max_position_pct muss zwischen 0 und 1 liegen (kein Hebel).")
        if self.fee < 0 or self.slippage < 0 or self.start_cash <= 0 or self.atr_mult <= 0:
            raise ValueError("fee, slippage >= 0; start_cash, atr_mult > 0 erforderlich.")
        if self.poll_seconds < 5:
            raise ValueError("poll_seconds >= 5, sonst drohen API-Rate-Limits.")


CONFIG_FIELDS = {f.name: f for f in fields(Config)}


def make_config(path, overrides: dict) -> Config:
    values = {}
    if path:
        with open(path) as f:
            values.update(json.load(f))
    values.update(overrides)
    if "symbol" in values:                      # Alias aus Version 3
        values["symbols"] = values.pop("symbol")
    unknown = set(values) - set(CONFIG_FIELDS)
    if unknown:
        raise SystemExit(f"Unbekannte Config-Werte: {', '.join(sorted(unknown))}")
    return Config(**values)
