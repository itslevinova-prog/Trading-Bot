"""Event-basierter Mehr-Symbol-Backtest.

Signal auf Kerze i-1 -> Ausführung zum Open von Kerze i. Alle Symbole teilen eine Kasse
und ein Risikobudget. Konkurrieren mehrere Signale um das Budget, kommt das mit dem
höchsten ADX (stärkster Trend) zuerst dran.
"""
from dataclasses import dataclass

import pandas as pd

from .config import Config
from .data import trim_to_common
from .indicators import add_indicators, warmup
from .portfolio import Account, check_daily_limit

BOOL_COLS = ("cross_up", "cross_dn", "entry_ok")


@dataclass
class Prepared:
    """Auf einen gemeinsamen Zeitindex ausgerichtete Daten inkl. Indikatoren."""
    symbols: list
    idx: pd.DatetimeIndex
    frames: dict     # symbol -> DataFrame (Spalte 'ok' = Kerze vorhanden)
    recs: dict       # symbol -> Liste von dicts (schnelle Iteration)
    ffclose: dict    # symbol -> letzter bekannter Schlusskurs je Kerze

    @classmethod
    def from_frames(cls, frames: dict):
        symbols = list(frames)
        return cls(symbols, frames[symbols[0]].index, frames,
                   {s: f.to_dict("records") for s, f in frames.items()},
                   {s: f["close"].ffill().tolist() for s, f in frames.items()})

    def slice(self, a, b):
        return Prepared(self.symbols, self.idx[a:b],
                        {s: f.iloc[a:b] for s, f in self.frames.items()},
                        {s: r[a:b] for s, r in self.recs.items()},
                        {s: c[a:b] for s, c in self.ffclose.items()})


@dataclass
class BacktestResult:
    pf: Account
    curve: pd.Series      # Equity je Kerze
    exposure: pd.Series   # investierter Anteil je Kerze
    bench: pd.Series      # Buy & Hold, gleich gewichtet, startet bei start_cash
    prep: Prepared


def prepare(dfs, cfg: Config) -> Prepared:
    if isinstance(dfs, pd.DataFrame):
        dfs = {cfg.symbol_list[0]: dfs}
    dfs = trim_to_common(dfs)
    ind = {s: add_indicators(d, cfg) for s, d in dfs.items()}
    idx = ind[next(iter(ind))].index
    for d in ind.values():
        idx = idx.union(d.index)
    frames = {}
    for s, d in ind.items():
        f = d.reindex(idx)
        f["ok"] = f["close"].notna()
        for c in BOOL_COLS:
            f[c] = f[c].eq(True)       # fehlende Kerzen -> kein Signal
        frames[s] = f
    return Prepared.from_frames(frames)


def simulate(prep: Prepared, cfg: Config, start: int = 1) -> BacktestResult:
    start, n = max(start, 1), len(prep.idx)
    if n <= start + 1:
        raise ValueError(f"Zu wenig Daten: {n} Kerzen, Start bei {start}.")
    syms, R, FF = prep.symbols, prep.recs, prep.ffclose
    pf, ds, curve, expo = Account(cfg), {}, [], []

    for i in range(start, n):
        ts = prep.idx[i]
        rows = {s: R[s][i] for s in syms}
        prevs = {s: R[s][i - 1] for s in syms}
        px_open = {s: rows[s]["open"] if rows[s]["ok"] else FF[s][i - 1] for s in syms}

        # 1) Exit-Signale der Vorkerze (fehlt die aktuelle Kerze, kann nicht gehandelt werden;
        #    der Stop bleibt dann aktiv)
        for s in list(pf.positions):
            if rows[s]["ok"] and prevs[s]["ok"] and prevs[s]["cross_dn"]:
                pf.close_long(s, rows[s]["open"], ts, "signal")

        # 2) Tagesverlust-Limit auf dem Gesamtkonto
        if check_daily_limit(pf, px_open, ds, ts, cfg):
            for s in list(pf.positions):
                if rows[s]["ok"]:
                    pf.close_long(s, rows[s]["open"], ts, "daily_limit")

        # 3) Einstiege: stärkster Trend (ADX) zuerst
        if not ds["halted"]:
            cands = [s for s in syms if s not in pf.positions and rows[s]["ok"]
                     and prevs[s]["ok"] and prevs[s]["entry_ok"]]
            cands.sort(key=lambda s: -(prevs[s]["adx"] if prevs[s]["adx"] == prevs[s]["adx"] else 0.0))
            for s in cands:
                p = prevs[s]
                pf.open_long(s, rows[s]["open"], p["close"] - cfg.atr_mult * p["atr"], px_open, ts)

        # 4) Stops innerhalb der Kerze (bei Gap Ausführung zum Open)
        for s in list(pf.positions):
            r = rows[s]
            if r["ok"] and r["low"] <= pf.positions[s].stop:
                pf.close_long(s, min(r["open"], pf.positions[s].stop), ts, "stop")

        # 5) Trailing-Stop nachziehen (wirkt erst ab der nächsten Kerze) und Equity markieren
        for s in list(pf.positions):
            if rows[s]["ok"]:
                pf.update_trail(s, rows[s]["close"], rows[s]["atr"])
        px_close = {s: FF[s][i] for s in syms}
        eq = pf.equity(px_close)
        curve.append(eq)
        expo.append(pf.invested(px_close) / eq if eq > 0 else 0.0)

    px_last = {s: FF[s][-1] for s in syms}
    for s in list(pf.positions):
        pf.close_long(s, px_last[s], prep.idx[-1], "end_of_test")
    curve[-1] = pf.equity(px_last)

    index = prep.idx[start:]
    closes = pd.concat({s: prep.frames[s]["close"].ffill() for s in syms}, axis=1).loc[index]
    bench = (closes / closes.iloc[0]).mean(axis=1) * cfg.start_cash
    return BacktestResult(pf, pd.Series(curve, index=index), pd.Series(expo, index=index), bench, prep)


def run_backtest(dfs, cfg: Config) -> BacktestResult:
    """dfs: dict Symbol -> DataFrame (oder ein einzelnes DataFrame für das erste Symbol)."""
    prep = prepare(dfs, cfg)
    return simulate(prep, cfg, start=warmup(cfg))
