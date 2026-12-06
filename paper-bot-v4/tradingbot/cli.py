"""Kommandozeile: backtest | compare | optimize | paper"""
import argparse
import logging
import logging.handlers

from .analysis import (compare_variants, compute_stats, export_results, monte_carlo, plot_equity,
                       print_monte_carlo, print_stats, walk_forward)
from .backtest import run_backtest
from .config import CONFIG_FIELDS, make_config, tf_seconds
from .data import fetch_all, find_gaps, trim_to_common
from .paper import run_paper


def build_parser():
    p = argparse.ArgumentParser(description="Binance Paper-Trading-Bot v4 (mehrere Paare, gemeinsame Kasse)")
    p.add_argument("mode", choices=["backtest", "compare", "optimize", "paper"],
                   help="backtest: Test + Kennzahlen + Monte-Carlo | compare: Wirkung jedes Filters und jedes "
                        "Symbols | optimize: Walk-Forward | paper: Live-Kurse, virtuelle Orders")
    p.add_argument("--config", help="JSON-Datei mit Config-Werten (CLI-Flags haben Vorrang)")
    p.add_argument("--days", type=int, default=365, help="Historie in Tagen (backtest/compare/optimize)")
    p.add_argument("--train-days", type=int, default=180)
    p.add_argument("--test-days", type=int, default=60)
    p.add_argument("--plot", action="store_true", help="Equity-Kurve als equity.png speichern")
    p.add_argument("--export", action="store_true", help="Trades und Equity als CSV speichern (backtest)")
    for name, f in CONFIG_FIELDS.items():
        flags = [f"--{name.replace('_', '-')}"] + (["--symbol"] if name == "symbols" else [])
        p.add_argument(*flags, dest=name, type=f.type, default=argparse.SUPPRESS, help=f"(Standard: {f.default})")
    return p


def setup_logging(cfg, to_file: bool):
    handlers = [logging.StreamHandler()]
    if to_file:
        handlers.append(logging.handlers.RotatingFileHandler(cfg.log_file, maxBytes=1_000_000, backupCount=3))
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                        handlers=handlers, force=True)


def main(argv=None):
    args = vars(build_parser().parse_args(argv))
    mode, config_path = args.pop("mode"), args.pop("config")
    days, plot, export = args.pop("days"), args.pop("plot"), args.pop("export")
    train_days, test_days = args.pop("train_days"), args.pop("test_days")
    cfg = make_config(config_path, args)
    setup_logging(cfg, to_file=(mode == "paper"))

    if mode == "paper":
        run_paper(cfg)
        return

    dfs = fetch_all(cfg, days)
    tf_s = tf_seconds(cfg.timeframe)
    for sym, df in dfs.items():
        gaps = find_gaps(df, tf_s)
        if len(gaps):
            print(f"Warnung {sym}: {len(gaps)} Lücke(n) in den Kursdaten, größte: {gaps.max()}.")
    if len(dfs) > 1:
        common = trim_to_common(dfs)
        first = {s: d.index[0].date() for s, d in dfs.items()}
        print(f"Gemeinsamer Zeitraum: {next(iter(common.values())).index[0].date()} -> "
              f"{next(iter(common.values())).index[-1].date()} "
              f"(Daten ab: {', '.join(f'{s} {d}' for s, d in first.items())})")

    if mode == "backtest":
        res = run_backtest(dfs, cfg)
        print_stats(compute_stats(res, cfg), res, cfg)
        print_monte_carlo(monte_carlo([t["ret_on_equity"] for t in res.pf.trades]))
        if plot:
            plot_equity(res, cfg)
        if export:
            export_results(res)
    elif mode == "compare":
        compare_variants(dfs, cfg)
    else:
        walk_forward(dfs, cfg, train_days, test_days)
