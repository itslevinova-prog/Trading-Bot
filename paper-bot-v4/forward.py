"""Bounded, paper-only observation for a scheduled public runner."""
import argparse
import csv
import json
import logging
import math
import os
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

import ccxt

import tradingbot.data as tb_data
import tradingbot.paper as tb_paper
from tradingbot.config import Config
from tradingbot.paper import fetch_ticks, run_paper
from tradingbot.cli import setup_logging

# GitHub runners are in the US, where api.binance.com answers HTTP 451. Binance's
# own public market-data endpoint serves the same spot prices and candles for
# free and without keys. Only the data source of this runner wrapper changes;
# the strategy code in tradingbot/ stays untouched.
PUBLIC_MARKET_DATA = "https://data-api.binance.vision/api/v3"


def make_public_exchange():
    ex = ccxt.binance({"enableRateLimit": True, "options": {"fetchMarkets": {"types": ["spot"]}}})
    ex.urls["api"]["public"] = PUBLIC_MARKET_DATA
    return ex


# The strategy creates exchanges via make_exchange (e.g. for warm-up candles);
# route those through the public market-data endpoint as well.
tb_data.make_exchange = make_public_exchange
tb_paper.make_exchange = make_public_exchange


def utc():
    return datetime.now(timezone.utc).isoformat()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, required=True, choices=(180, 19500))
    args = parser.parse_args()
    if os.environ.get("LIVE_ENABLED") != "false" or os.environ.get("AI_ALLOW_REMOTE") != "false":
        raise RuntimeError("Paper-only guard failed")
    if os.environ.get("TELEGRAM_TOKEN") or os.environ.get("TELEGRAM_CHAT_ID"):
        raise RuntimeError("Notifications must be disabled")
    cfg = Config()
    setup_logging(cfg, to_file=True)
    stop = threading.Event()
    deadline = time.monotonic() + args.seconds
    report = {
        "mode": "paper", "started_at": utc(), "status": "starting",
        "successful_polls": 0, "last_successful_poll": None,
        "requested_seconds": args.seconds, "source_commit": os.getenv("GITHUB_SHA"),
        "starting_cash": cfg.start_cash,
    }
    ex = make_public_exchange()
    # Same exchange (Binance spot), public market data only; never a different exchange.
    def wait(delay):
        if delay == cfg.poll_seconds:
            report["successful_polls"] += 1
            report["last_successful_poll"] = utc()
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            stop.set()
        else:
            stop.wait(min(delay, remaining))
            if time.monotonic() >= deadline:
                stop.set()

    try:
        ex.load_markets()
        ticks = fetch_ticks(ex, cfg.symbol_list)
        if any(not all(math.isfinite(v) and v > 0 for v in t) for t in ticks.values()):
            raise ValueError("Invalid public market data")
        for symbol in cfg.symbol_list:
            if not ex.fetch_ohlcv(symbol, cfg.timeframe, limit=2):
                raise ValueError("Missing public candles")
        report["status"] = "running"
        run_paper(cfg, ex=ex, sleep=wait, stop_event=stop)
        report["status"] = "observed" if report["successful_polls"] else "no_successful_polls"
    except Exception as exc:
        logging.exception("Paper observation stopped")
        report["status"] = "error"
        report["error_type"] = type(exc).__name__
    finally:
        report["ended_at"] = utc()
        state = Path(cfg.state_file)
        report["account"] = None
        if state.exists():
            try:
                portfolio = json.loads(state.read_text())["portfolio"]
                with Path(cfg.trades_file).open(newline="") as f:
                    trades = list(csv.DictReader(f))
            except FileNotFoundError:
                trades = []
            except (ValueError, KeyError, OSError):
                portfolio = None
                trades = []
            try:
                if portfolio is not None:
                    pnl = [float(t["pnl"]) for t in trades]
                    report["account"] = {
                        "cash_usdt": portfolio["cash"],
                        "open_positions": len(portfolio["positions"]),
                        "closed_trades": len(trades),
                        "realized_pnl_usdt": sum(pnl),
                        "win_rate_pct": 100 * sum(p > 0 for p in pnl) / len(pnl) if pnl else None,
                        "equity_usdt": portfolio["cash"] if not portfolio["positions"] else None,
                    }
            except (ValueError, KeyError, TypeError, UnboundLocalError):
                report["status"] = "state_report_error"
        tmp = Path("latest.json.tmp")
        tmp.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
        tmp.replace("latest.json")
        print(json.dumps(report, indent=2))
    return 0 if report["status"] == "observed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
