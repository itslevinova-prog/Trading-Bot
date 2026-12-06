"""Kennzahlen, Monte-Carlo, Varianten-Vergleich, Walk-Forward, Plot, Export."""
import itertools
from collections import Counter
from dataclasses import replace

import numpy as np
import pandas as pd

from .backtest import BacktestResult, prepare, run_backtest, simulate
from .config import Config, tf_seconds
from .data import trim_to_common
from .indicators import warmup
from .portfolio import TRADE_FIELDS


def max_drawdown(curve: pd.Series) -> float:
    return float((curve / curve.cummax() - 1).min())


# --------------------------------------------------------------------------
# Kennzahlen
# --------------------------------------------------------------------------
def compute_stats(res: BacktestResult, cfg: Config) -> dict:
    pf, curve = res.pf, res.curve
    tf_s = tf_seconds(cfg.timeframe)
    ppy = 365 * 86400 / tf_s
    rets = curve.pct_change().dropna()
    std = rets.std()
    downside = (rets.clip(upper=0) ** 2).mean() ** 0.5
    total = curve.iloc[-1] / cfg.start_cash
    years = len(curve) / ppy
    dd = max_drawdown(curve)
    under = curve < curve.cummax()
    dd_bars = int(under.groupby((~under).cumsum()).sum().max()) if under.any() else 0
    cagr = total ** (1 / years) - 1 if total > 0 and years > 0 else float("nan")

    s = {
        "ret": total - 1, "cagr": cagr, "bh": res.bench.iloc[-1] / res.bench.iloc[0] - 1,
        "dd": dd, "dd_days": dd_bars * tf_s / 86400,
        "sharpe": rets.mean() / std * ppy ** 0.5 if std > 0 else 0.0,
        "sortino": rets.mean() / downside * ppy ** 0.5 if downside > 0 else 0.0,
        "calmar": cagr / abs(dd) if dd < 0 and cagr == cagr else float("nan"),
        "exposure": float(res.exposure.mean()), "trades": len(pf.trades),
        "max_open": pf.max_open_seen, "skipped": dict(pf.skipped), "by_symbol": {},
        "avg_corr": float("nan"),
    }
    syms = res.prep.symbols
    if len(syms) > 1:
        closes = pd.concat({x: res.prep.frames[x]["close"].ffill() for x in syms}, axis=1).loc[curve.index]
        c = closes.pct_change().dropna().corr().values
        n = len(c)
        s["avg_corr"] = float((c.sum() - n) / (n * (n - 1)))
    if pf.trades:
        t = pd.DataFrame(pf.trades)
        wins, losses = t[t.pnl > 0], t[t.pnl <= 0]
        s["winrate"] = len(wins) / len(t)
        s["pf"] = wins.pnl.sum() / abs(losses.pnl.sum()) if abs(losses.pnl.sum()) > 0 else float("inf")
        s["avg_win"] = wins.pnl_pct.mean() if len(wins) else 0.0
        s["avg_loss"] = losses.pnl_pct.mean() if len(losses) else 0.0
        s["payoff"] = s["avg_win"] / abs(s["avg_loss"]) if s["avg_loss"] else float("inf")
        s["stops"] = int((t.reason == "stop").sum())
        hold = (pd.to_datetime(t.closed_at, utc=True, errors="coerce")
                - pd.to_datetime(t.opened_at, utc=True, errors="coerce"))
        s["avg_hold_h"] = hold.mean().total_seconds() / 3600 if hold.notna().any() else float("nan")
        for sym, g in t.groupby("symbol"):
            s["by_symbol"][sym] = {"trades": len(g), "pnl": float(g.pnl.sum()),
                                   "winrate": float((g.pnl > 0).mean())}
    return s


def print_stats(s: dict, res: BacktestResult, cfg: Config):
    c, syms = res.curve, res.prep.symbols
    print("\n=== Backtest-Ergebnis ===")
    print(f"Symbole:          {', '.join(syms)}  ({cfg.timeframe}, gemeinsame Kasse)")
    print(f"Zeitraum:         {c.index[0].date()} -> {c.index[-1].date()}")
    print(f"Endkapital:       {c.iloc[-1]:,.2f} USDT (Start {cfg.start_cash:,.2f})")
    print(f"Rendite:          {s['ret'] * 100:+.2f} %   (Buy & Hold gleichgewichtet: {s['bh'] * 100:+.2f} %)   "
          f"CAGR: {s['cagr'] * 100:+.1f} %")
    print(f"Max. Drawdown:    {s['dd'] * 100:.2f} %  (längste Verlustphase: {s['dd_days']:.0f} Tage)")
    print(f"Sharpe / Sortino: {s['sharpe']:.2f} / {s['sortino']:.2f}   Calmar: {s['calmar']:.2f}")
    print(f"Marktexposure:    Ø {s['exposure'] * 100:.0f} % des Kapitals investiert, "
          f"max. {s['max_open']} Positionen gleichzeitig")
    if s["trades"]:
        print(f"Trades:           {s['trades']}  (Trefferquote {s['winrate'] * 100:.0f} %, "
              f"per Stop beendet: {s['stops']}, Ø Haltedauer {s['avg_hold_h']:.0f} h)")
        print(f"Profit-Faktor:    {s['pf']:.2f}   Ø Gewinn {s['avg_win']:+.2f} % / Ø Verlust {s['avg_loss']:+.2f} %"
              f"   Payoff {s['payoff']:.2f}")
    else:
        print("Keine Trades.")
    if len(syms) > 1:
        print(f"\n{'Symbol':<14}{'Trades':>7}{'Trefferq.':>11}{'PnL (USDT)':>13}")
        for sym in syms:
            b = s["by_symbol"].get(sym, {"trades": 0, "winrate": 0.0, "pnl": 0.0})
            print(f"{sym:<14}{b['trades']:>7}{b['winrate'] * 100:>10.0f}%{b['pnl']:>+13.2f}")
        if s["avg_corr"] == s["avg_corr"]:
            print(f"Ø Korrelation der Paare (Kerzenrenditen): {s['avg_corr']:.2f} "
                  f"- je näher an 1, desto weniger streut das Portfolio wirklich.")
    if s["skipped"]:
        names = {"risk_budget": "Risikobudget erschöpft", "max_positions": "max. Positionen erreicht",
                 "too_small": "Order zu klein", "bad_stop": "ungültiger Stop"}
        print("Übersprungene Signale: " + ", ".join(f"{names.get(k, k)}: {v}" for k, v in s["skipped"].items()))
    print("Hinweis: Vergangene Ergebnisse sagen nichts über die Zukunft.")


# --------------------------------------------------------------------------
# Monte-Carlo: Wie viel von Ergebnis und Drawdown ist Reihenfolge-Zufall?
# --------------------------------------------------------------------------
def monte_carlo(trade_returns, n_sims=2000, seed=42, min_trades=10):
    r = np.clip(np.asarray(trade_returns, float), -0.99, None)
    if len(r) < min_trades:
        return None
    rng = np.random.default_rng(seed)
    eq = np.cumprod(1 + rng.choice(r, size=(n_sims, len(r)), replace=True), axis=1)
    peak = np.maximum.accumulate(np.concatenate([np.ones((n_sims, 1)), eq], axis=1), axis=1)[:, 1:]
    final, dd = eq[:, -1] - 1, (eq / peak - 1).min(axis=1)
    return {
        "n_trades": len(r),
        "ret_p5": float(np.percentile(final, 5)), "ret_p50": float(np.percentile(final, 50)),
        "ret_p95": float(np.percentile(final, 95)),
        "dd_median": float(np.median(dd)), "dd_worst5": float(np.percentile(dd, 5)),
        "p_loss": float((final < 0).mean()),
    }


def print_monte_carlo(mc):
    if mc is None:
        print("\nMonte-Carlo: zu wenige Trades (< 10) für eine sinnvolle Aussage.")
        return
    print(f"\n=== Monte-Carlo ({mc['n_trades']} Trades, 2000 zufällige Reihenfolgen) ===")
    print(f"Rendite:  5 %-Quantil {mc['ret_p5'] * 100:+.1f} %  |  Median {mc['ret_p50'] * 100:+.1f} %  |  "
          f"95 %-Quantil {mc['ret_p95'] * 100:+.1f} %")
    print(f"Drawdown: Median {mc['dd_median'] * 100:.1f} %  |  schlechtere 5 % der Fälle: {mc['dd_worst5'] * 100:.1f} % oder mehr")
    print(f"Verlust-Wahrscheinlichkeit: {mc['p_loss'] * 100:.0f} %")
    print("Plane mit dem schlechten Drawdown-Wert, nicht mit dem Backtest-Drawdown. "
          "Annahme: Trades sind unabhängig - bei korrelierten Krypto-Paaren häufen sich Verluste oft.")


# --------------------------------------------------------------------------
# Varianten-Vergleich: Was bringt welche Verbesserung / welches Symbol wirklich?
# --------------------------------------------------------------------------
def variants(cfg: Config) -> dict:
    trend = cfg.trend_period or 200
    adx = cfg.adx_min or 20.0
    base = dict(trend_period=0, adx_min=0.0, trailing=0)
    return {
        "Basis (keine Filter, fester Stop)": replace(cfg, **base),
        "+ Trendfilter": replace(cfg, **{**base, "trend_period": trend}),
        "+ ADX-Filter": replace(cfg, **{**base, "adx_min": adx}),
        "+ Trailing-Stop": replace(cfg, **{**base, "trailing": 1}),
        "Alle Filter (aktuelle Config)": cfg,
    }


def compare_variants(dfs: dict, cfg: Config):
    dfs = trim_to_common(dfs)
    vs = variants(cfg)
    start = max(warmup(c) for c in vs.values())   # gemeinsamer Start: sonst wäre der Vergleich unfair
    rows = []
    for name, c in vs.items():
        res = simulate(prepare(dfs, c), c, start)
        rows.append({"name": name + (" [Portfolio]" if len(dfs) > 1 and name.startswith("Alle") else ""),
                     "start": res.curve.index[0], **compute_stats(res, c)})
    if len(dfs) > 1:   # Jedes Symbol allein mit derselben Config -> lohnt sich Streuung?
        for sym in dfs:
            res = simulate(prepare({sym: dfs[sym]}, cfg), cfg, start)
            rows.append({"name": f"Nur {sym}", "start": res.curve.index[0], **compute_stats(res, cfg)})
    print(f"\n{'Variante':<40}{'Rendite':>9}{'MaxDD':>9}{'Sharpe':>8}{'Trades':>8}{'Invest.':>9}")
    for r in rows:
        print(f"{r['name']:<40}{r['ret'] * 100:>+8.1f}%{r['dd'] * 100:>8.1f}%{r['sharpe']:>8.2f}"
              f"{r['trades']:>8}{r['exposure'] * 100:>8.0f}%")
    print(f"{'Buy & Hold (gleichgewichtet)':<40}{rows[0]['bh'] * 100:>+8.1f}%")
    print(f"Alle Zeilen: gleicher Zeitraum ab {rows[0]['start'].date()}. Eine Verbesserung zählt nur, wenn sie auch im "
          "Walk-Forward-Test (optimize) und in anderen Zeiträumen hält.")
    return rows


# --------------------------------------------------------------------------
# Walk-Forward (alle Symbole mit denselben Parametern -> weniger Overfitting)
# --------------------------------------------------------------------------
GRID = {"fast": [10, 20, 30], "slow": [40, 50, 80], "atr_mult": [2.0, 3.0, 4.0]}


def score(res: BacktestResult, cfg: Config) -> float:
    """Rendite relativ zum Drawdown; zu wenige Trades -> unbrauchbar."""
    if len(res.pf.trades) < 5:
        return float("-inf")
    ret = res.curve.iloc[-1] / cfg.start_cash - 1
    return ret / max(abs(max_drawdown(res.curve)), 0.02)


def walk_forward(dfs, cfg: Config, train_days: int, test_days: int):
    if isinstance(dfs, pd.DataFrame):
        dfs = {cfg.symbol_list[0]: dfs}
    dfs = trim_to_common(dfs)
    bpd = 86400 / tf_seconds(cfg.timeframe)
    n_train, n_test = int(train_days * bpd), int(test_days * bpd)
    combos = [dict(zip(GRID, v)) for v in itertools.product(*GRID.values()) if v[0] < v[1]]
    # Indikatoren sind kausal -> pro Kombination EINMAL über alle Daten berechnen und nur noch zuschneiden.
    fulls = {tuple(p.values()): prepare(dfs, replace(cfg, **p)) for p in combos}
    ref = fulls[tuple(combos[0].values())]
    n = len(ref.idx)
    closes = np.array([ref.ffclose[s] for s in ref.symbols], dtype=float)   # (Symbole, Kerzen)
    total = max(0, (n - n_train - n_test) // n_test + 1)
    print(f"\nWalk-Forward: {len(ref.symbols)} Symbol(e), Train {train_days}d / Test {test_days}d, "
          f"{len(combos)} Parameter-Kombinationen, {total} Fenster")

    results, pos = [], 0
    while pos + n_train + n_test <= n:
        print(f"  Fenster {len(results) + 1}/{total} ...", end="\r", flush=True)
        best, best_score = None, float("-inf")
        for p in combos:
            c = replace(cfg, **p)
            try:
                sc = score(simulate(fulls[tuple(p.values())].slice(pos, pos + n_train), c, 1), c)
            except ValueError:
                continue
            if sc > best_score:
                best, best_score = p, sc
        a, b = pos + n_train, pos + n_train + n_test
        row = {"period": f"{ref.idx[a].date()} -> {ref.idx[b - 1].date()}", "params": best, "oos": 0.0,
               "bh": float(np.mean(closes[:, b - 1] / closes[:, a - 1] - 1))}
        if best is not None:   # ab a-1 schneiden: Signal der letzten Train-Kerze darf in Kerze a ausgeführt werden
            c = replace(cfg, **best)
            row["oos"] = simulate(fulls[tuple(best.values())].slice(a - 1, b), c, 1).curve.iloc[-1] / cfg.start_cash - 1
        results.append(row)
        pos += n_test
    print(" " * 40, end="\r")

    if not results:
        print("Zu wenig Daten für Walk-Forward (mehr --days angeben).")
        return results
    print(f"\n{'Test-Fenster':<26}{'Parameter':<34}{'OOS':>9}{'B&H':>9}")
    for r in results:
        p = "kein Handel (Train unbrauchbar)" if r["params"] is None else \
            f"fast={r['params']['fast']} slow={r['params']['slow']} atr={r['params']['atr_mult']}"
        print(f"{r['period']:<26}{p:<34}{r['oos'] * 100:>+8.1f}%{r['bh'] * 100:>+8.1f}%")
    oos_total = bh_total = 1.0
    for r in results:
        oos_total *= 1 + r["oos"]
        bh_total *= 1 + r["bh"]
    chosen = Counter(tuple(r["params"].values()) for r in results if r["params"])
    print(f"\nOut-of-Sample gesamt (verkettet): {(oos_total - 1) * 100:+.1f} %   "
          f"Buy & Hold (gleichgewichtet): {(bh_total - 1) * 100:+.1f} %")
    print(f"Profitable Fenster: {sum(r['oos'] > 0 for r in results)}/{len(results)}")
    print(f"Parameter-Stabilität: {len(chosen)} verschiedene Kombinationen in {len(results)} Fenstern "
          f"(viele verschiedene = die 'beste' Einstellung ist eher Rauschen).")
    print("Nur die Out-of-Sample-Zahlen sind aussagekräftig - die Parameter wurden jeweils auf "
          "Daten gewählt, die der Test nicht kennt.")
    return results


# --------------------------------------------------------------------------
# Plot & Export
# --------------------------------------------------------------------------
def plot_equity(res: BacktestResult, cfg: Config, path="equity.png"):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib fehlt (pip install matplotlib) - Plot übersprungen.")
        return
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True, gridspec_kw={"height_ratios": [3, 1]})
    ax.plot(res.curve.index, res.curve, label="Bot (Portfolio)")
    ax.plot(res.bench.index, res.bench, label="Buy & Hold (gleichgewichtet)", alpha=0.6)
    ax.set_title(f"{', '.join(res.prep.symbols)} {cfg.timeframe} - Equity (USDT)")
    ax.legend()
    ax.grid(alpha=0.3)
    ax2.fill_between(res.curve.index, (res.curve / res.curve.cummax() - 1) * 100, 0, color="tab:red", alpha=0.4)
    ax2.set_ylabel("Drawdown %")
    ax2.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    print(f"Plot gespeichert: {path}")


def export_results(res: BacktestResult, prefix="backtest"):
    pd.DataFrame(res.pf.trades, columns=TRADE_FIELDS).to_csv(f"{prefix}_trades.csv", index=False)
    pd.DataFrame({"equity": res.curve, "exposure": res.exposure, "buy_and_hold": res.bench}).to_csv(f"{prefix}_equity.csv")
    print(f"Export: {prefix}_trades.csv, {prefix}_equity.csv")
