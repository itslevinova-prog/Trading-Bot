"""Run and persist the H-042 market observations."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import logging
import os
from pathlib import Path
import subprocess
import time

from engine import CHECK_SECONDS, MAX_CHECK_GAP, check, consensus, new_state, tracked_wallets
from market import HL_PREFIX, Market, MarketDataError, refresh_traders
from report import render

STATE_FILE = "state.json"
REPORT_FILE = "REPORT.md"


def read_market(label, read, *args, default=None):
    try:
        return read(*args)
    except MarketDataError as error:
        logging.warning("%s unavailable: %s", label, error)
        return default


def market_pairs(spot_pairs, mids):
    """Binance spot first; everything else Hyperliquid lists is executed there."""
    if not spot_pairs:
        return {}  # without the spot list, crypto could be mapped to the wrong venue
    pairs = dict(spot_pairs)
    for coin in mids:
        pairs.setdefault(coin, f"{HL_PREFIX}{coin}")
    return pairs


def observe(state, now, market):
    refresh_traders(market, state, now)
    dexes = read_market("Hyperliquid perp dexes", market.dexes, now, default=None)
    wallets = sorted(tracked_wallets(state))
    if dexes is None:
        positions = {}  # incomplete snapshots would look like exits
        dexes = [""]
    else:
        with ThreadPoolExecutor(max_workers=5) as workers:
            snapshots = workers.map(
                lambda wallet: read_market("Trader positions", market.positions, wallet, dexes), wallets)
            positions = {wallet: snapshot for wallet, snapshot in zip(wallets, snapshots) if snapshot is not None}

    prices = read_market("Binance spot quotes", market.prices, default={})
    mids = read_market("Hyperliquid mid prices", market.mids, dexes, default={})
    prices.update({f"{HL_PREFIX}{coin}": price for coin, price in mids.items()})
    if mids:  # lets the report tell crypto on HIP-3 dexes (e.g. cash:BTC) from stocks
        state["native_coins"] = sorted(coin for coin in mids if ":" not in coin)
    spot = read_market("Binance spot pairs", market.pairs, now, default={})
    pairs = market_pairs(spot, mids)
    pending = [
        signal for signal in state["pending"].values()
        if now - signal["detected_at"] <= MAX_CHECK_GAP and signal["symbol"] in prices
        and pairs.get(signal["coin"]) == signal["symbol"]
    ]
    majority = [
        signal for signal in consensus(state, now, positions, pairs).values() if signal["symbol"] in prices
    ]
    candidates = pending + majority
    atrs = {
        symbol: read_market("Hourly candles", market.atr, symbol, now)
        for symbol in sorted({signal["symbol"] for signal in candidates if signal["coin"] in mids})
    }
    check(state, now, positions, prices, pairs, mids, atrs)


def load(directory):
    path = directory / STATE_FILE
    if not path.exists():
        return new_state()
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("version") != 1:
        raise ValueError("Unsupported paper state version")
    return state


def write(path, content):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)


def save(directory, state):
    directory.mkdir(parents=True, exist_ok=True)
    write(directory / STATE_FILE, json.dumps(state, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n")
    write(directory / REPORT_FILE, render(state))


def run(directory, seconds, publish):
    state = load(directory)
    market = Market()
    deadline = time.monotonic() + seconds
    while True:
        now = int(time.time())
        if state["last_check"] is None or now - state["last_check"] >= CHECK_SECONDS:
            observe(state, now, market)
            save(directory, state)
            logging.info(
                "Paper checkpoint: %d selected accounts, %d open, %d closed",
                len(state["traders"]), sum(len(account["open"]) for account in state["accounts"].values()),
                len(state["closed"]),
            )
            if publish:
                script = Path(__file__).resolve().with_name("state-branch.sh")
                subprocess.run(["bash", str(script), "publish", str(directory.parent)], check=True)
        next_check = state["last_check"] + CHECK_SECONDS - time.time()
        remaining = deadline - time.monotonic()
        if remaining <= max(0, next_check):
            return
        time.sleep(max(0, next_check))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--duration", type=int, default=0, help="Seconds to run. Zero performs one check.")
    parser.add_argument("--publish", action="store_true", help="Publish checkpoints to the prepared state worktree.")
    args = parser.parse_args()
    if not 0 <= args.duration <= 19_800:
        parser.error("Duration must be in 0–19800 seconds")
    if any(os.environ.get(flag, "false").lower() != "false" for flag in ("LIVE_ENABLED", "AI_ALLOW_REMOTE")):
        parser.error("Only local paper simulation is allowed")
    if "LIVE_ACK" in os.environ:
        parser.error("Live confirmation must be absent")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    run(args.state_dir.resolve(), args.duration, args.publish)
