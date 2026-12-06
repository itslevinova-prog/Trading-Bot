"""Virtuelles Mehr-Symbol-Konto: gemeinsame Kasse, gemeinsames Risikobudget.

Genau diese Klasse nutzen Backtest UND Paper-Trading (ein Code-Pfad, keine Abweichungen).
"""
import logging
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Callable, Optional

from .config import Config

log = logging.getLogger("bot")

TRADE_FIELDS = ["symbol", "opened_at", "closed_at", "reason", "qty", "entry", "exit",
                "pnl", "pnl_pct", "ret_on_equity"]


def _identity(q):
    return q


@dataclass
class Position:
    symbol: str
    qty: float
    entry_price: float
    entry_cost: float        # inkl. Gebühr
    stop: float
    hw: float                # Hochpunkt seit Einstieg (für Trailing)
    equity_at_entry: float
    opened_at: Optional[str] = None


@dataclass
class Rules:
    """Börsenregeln je Symbol (im Paper-Modus von Binance geladen)."""
    min_notional: float
    min_qty: float = 0.0
    round_qty: Callable = field(default=_identity)


class Account:
    def __init__(self, cfg: Config, on_event=None):
        self.cfg = cfg
        self.cash = cfg.start_cash
        self.positions = {}          # symbol -> Position
        self.trades = []
        self.skipped = Counter()     # Signale, die nicht umgesetzt wurden (und warum)
        self.max_open_seen = 0
        self.rules = {}              # symbol -> Rules
        self.on_event = on_event

    def _emit(self, msg):
        (self.on_event or log.debug)(msg)

    def rules_for(self, symbol) -> Rules:
        return self.rules.get(symbol) or Rules(self.cfg.min_notional)

    # ---- Kennzahlen -------------------------------------------------------
    def equity(self, prices: dict) -> float:
        return self.cash + sum(p.qty * prices[s] for s, p in self.positions.items())

    def invested(self, prices: dict) -> float:
        return sum(p.qty * prices[s] for s, p in self.positions.items())

    def open_risk(self, prices: dict) -> float:
        """Was bei Auslösung ALLER Stops ab jetzt verloren ginge ('Portfolio-Heat')."""
        return sum(max(0.0, p.qty * (prices[s] - p.stop)) for s, p in self.positions.items())

    # ---- Orders -----------------------------------------------------------
    def open_long(self, symbol, ref_price, stop_price, prices: dict, ts=None) -> bool:
        c = self.cfg
        if symbol in self.positions:
            return False
        if len(self.positions) >= c.max_open_positions:
            self.skipped["max_positions"] += 1
            return False
        fill = ref_price * (1 + c.slippage)
        risk_per_unit = fill - stop_price
        if risk_per_unit <= 0:
            self.skipped["bad_stop"] += 1
            return False
        eq = self.equity(prices)
        budget = min(eq * c.risk_per_trade,                              # Risiko dieses Trades
                     eq * c.max_portfolio_risk - self.open_risk(prices))  # Rest-Budget des Portfolios
        if budget <= 0:
            self.skipped["risk_budget"] += 1
            return False
        qty = min(budget / risk_per_unit,
                  self.cash / (fill * (1 + c.fee)),                      # kein Hebel
                  eq * c.max_position_pct / fill)                        # Klumpenrisiko je Symbol
        r = self.rules_for(symbol)
        qty = r.round_qty(qty)
        if qty <= 0 or qty < r.min_qty or qty * fill < r.min_notional:
            self.skipped["too_small"] += 1
            return False
        cost = qty * fill
        self.cash -= cost * (1 + c.fee)
        self.positions[symbol] = Position(symbol, qty, fill, cost * (1 + c.fee), stop_price,
                                          ref_price, eq, str(ts) if ts is not None else None)
        self.max_open_seen = max(self.max_open_seen, len(self.positions))
        self._emit(f"BUY {qty:.6f} {symbol} @ {fill:.2f} (Stop {stop_price:.2f})")
        return True

    def close_long(self, symbol, ref_price, ts, reason):
        c, pos = self.cfg, self.positions.get(symbol)
        if pos is None:
            return None
        fill = ref_price * (1 - c.slippage)
        net = pos.qty * fill * (1 - c.fee)
        pnl = net - pos.entry_cost
        trade = {
            "symbol": symbol, "opened_at": pos.opened_at, "closed_at": str(ts), "reason": reason,
            "qty": pos.qty, "entry": pos.entry_price, "exit": fill, "pnl": pnl,
            "pnl_pct": pnl / pos.entry_cost * 100,
            "ret_on_equity": pnl / pos.equity_at_entry if pos.equity_at_entry else 0.0,
        }
        self.cash += net
        self.trades.append(trade)
        del self.positions[symbol]
        self._emit(f"SELL {pos.qty:.6f} {symbol} @ {fill:.2f} ({reason}) PnL {pnl:+.2f} USDT")
        return trade

    def update_trail(self, symbol, close, atr):
        """Stop nachziehen (nur nach oben), basierend auf einer abgeschlossenen Kerze."""
        pos = self.positions.get(symbol)
        if self.cfg.trailing and pos is not None and atr == atr:  # atr == atr: kein NaN
            pos.hw = max(pos.hw, close)
            pos.stop = max(pos.stop, pos.hw - self.cfg.atr_mult * atr)

    # ---- Persistenz -------------------------------------------------------
    def to_dict(self):
        return {"cash": self.cash, "positions": {s: asdict(p) for s, p in self.positions.items()}}

    def load_dict(self, d, legacy_symbol=None):
        self.cash = d.get("cash", self.cash)
        self.positions = {}
        if "positions" in d:
            for s, p in d["positions"].items():
                self.positions[s] = Position(**p)
        elif d.get("qty", 0) > 0 and legacy_symbol:     # State-Datei aus Version 2/3 (ein Symbol)
            self.positions[legacy_symbol] = Position(
                legacy_symbol, d["qty"], d["entry_price"], d["entry_cost"], d["stop"],
                d.get("hw", d["entry_price"]), d.get("equity_at_entry", 0.0), d.get("opened_at"))


def check_daily_limit(acct: Account, prices: dict, ds: dict, now: datetime, cfg: Config) -> bool:
    """True, wenn das Tagesverlust-Limit (Gesamtkonto) in diesem Moment ausgelöst wurde."""
    day = now.strftime("%Y-%m-%d")
    eq = acct.equity(prices)
    if ds.get("day") != day:
        ds.update(day=day, start_equity=eq, halted=False)
    if not ds["halted"] and eq < ds["start_equity"] * (1 - cfg.max_daily_loss):
        ds["halted"] = True
        return True
    return False
