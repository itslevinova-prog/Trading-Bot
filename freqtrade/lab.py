"""Run only the paper bot and time-bounded historical Freqtrade commands."""

import argparse
import csv
import json
import os
import re
import secrets
import subprocess
import tempfile
from datetime import UTC, datetime, timedelta
from pathlib import Path

USER_DATA = Path(__file__).resolve().parent / "user_data"
BASE_CONFIG = USER_DATA / "config.base.json"
HISTORICAL_START = "20200101"
HISTORICAL_STOP = "20240101"  # Exclusive UTC boundary.
HYPEROPT_STOP = "20230101"  # 2023 is the untouched test year; optimize on 2020-2022 only.
MAX_EPOCHS = 300
TIMEFRAMES = ("5m", "15m", "1h", "1d")
PROFILES = ("vorsichtig", "normal", "aggressiv", "fix2")
MINIMUM_SIGNALS = 10


def historical_range(value, stop_limit=HISTORICAL_STOP):
    if not re.fullmatch(r"[0-9]{8}-[0-9]{8}", value):
        raise argparse.ArgumentTypeError("Expected YYYYMMDD-YYYYMMDD with both dates.")
    start, stop = value.split("-")
    try:
        first, end = (datetime.strptime(day, "%Y%m%d").replace(tzinfo=UTC)
                      for day in (start, stop))
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error)) from error
    if not HISTORICAL_START <= start < stop <= stop_limit:
        raise argparse.ArgumentTypeError(
            f"Required: {HISTORICAL_START} <= start < stop <= {stop_limit} (UTC)."
        )
    # Freqtrade's backtester includes candles stamped exactly at the stop.
    return f"{int(first.timestamp())}-{int((end - timedelta(seconds=1)).timestamp())}"


def hyperopt_range(value):
    return historical_range(value, HYPEROPT_STOP)


def epochs(value):
    number = int(value)
    if not 1 <= number <= MAX_EPOCHS:
        raise argparse.ArgumentTypeError(f"Epochs must be between 1 and {MAX_EPOCHS}.")
    return number


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    download = commands.add_parser("download", allow_abbrev=False)
    backtest = commands.add_parser("backtest", allow_abbrev=False)
    lookahead = commands.add_parser("lookahead", allow_abbrev=False)
    recursive = commands.add_parser("recursive", allow_abbrev=False)
    hyperopt = commands.add_parser("hyperopt", allow_abbrev=False)
    dryrun = commands.add_parser("dryrun", allow_abbrev=False)

    for command in (download, backtest, lookahead, recursive):
        command.add_argument(
            "--timerange", type=historical_range,
            default=f"{HISTORICAL_START}-{HISTORICAL_STOP}",
        )
    hyperopt.add_argument(
        "--timerange", type=hyperopt_range, default=f"{HISTORICAL_START}-{HYPEROPT_STOP}",
    )
    hyperopt.add_argument("--epochs", type=epochs, default=100)
    hyperopt.add_argument("--hyperopt-loss", default="SharpeHyperOptLossDaily")
    hyperopt.add_argument("--spaces", nargs="+", default=["buy", "sell"])
    for command in (download, backtest, lookahead, recursive, hyperopt):
        command.add_argument("--pairs", nargs="+", default=["BTC/USDT", "ETH/USDT"])
    download.add_argument("--timeframes", choices=TIMEFRAMES, nargs="+", default=TIMEFRAMES)
    download.add_argument("--prepend", action="store_true")
    for command in (backtest, lookahead, recursive, hyperopt, dryrun):
        command.add_argument("--strategy", default="SampleStrategy")
        command.add_argument("--profile", choices=PROFILES, default="normal")
        command.add_argument("--sizing", choices=("fixed", "score"), default="fixed")
    for command in (backtest, lookahead, recursive, hyperopt):
        command.add_argument("--timeframe", choices=TIMEFRAMES, default="15m")
    return parser.parse_args()


def main():
    options = parse_args()
    env = {name: value for name, value in os.environ.items()
           if not name.startswith("FREQTRADE__") and name != "LIVE_ACK"}
    env.update(LIVE_ENABLED="false", AI_ALLOW_REMOTE="false", FREQTRADE__DRY_RUN="true")
    config = json.loads(BASE_CONFIG.read_text(encoding="utf-8"))
    if config.get("dry_run") is not True or any(
        config["exchange"].get(field)
        for field in ("key", "secret", "password", "uid", "account_id", "wallet_address", "private_key")
    ):
        raise SystemExit("The lab requires dry_run: true and no exchange credentials.")

    base = ["--userdir", str(USER_DATA), "--config", str(BASE_CONFIG)]
    if options.command != "download":
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", options.strategy):
            raise SystemExit("Invalid strategy name.")
        overlay = Path(tempfile.mkdtemp()) / "lab-sizing.json"
        overlay.write_text(json.dumps({"lab_sizing": options.sizing}), encoding="utf-8")
        base += ["--config", str(USER_DATA / f"config.profile-{options.profile}.json"),
                 "--config", str(overlay)]
    if options.command == "dryrun":
        password = env.pop("LAB_UI_PASSWORD", "")
        if not password.strip():
            raise SystemExit("Set LAB_UI_PASSWORD in freqtrade/.env before starting FreqUI.")
        env.update(
            FREQTRADE__API_SERVER__ENABLED="true",
            # Container port only. Compose publishes it on the host loopback.
            FREQTRADE__API_SERVER__LISTEN_IP_ADDRESS="0.0.0.0",
            FREQTRADE__API_SERVER__LISTEN_PORT="8080",
            FREQTRADE__API_SERVER__USERNAME="lab",
            FREQTRADE__API_SERVER__PASSWORD=password,
            FREQTRADE__API_SERVER__JWT_SECRET_KEY=secrets.token_urlsafe(48),
        )
        database = USER_DATA / f"lab-{options.strategy}-{options.profile}-{options.sizing}.sqlite"
        args = ["freqtrade", "trade", *base, "--strategy", options.strategy,
                "--db-url", f"sqlite:///{database}"]
        os.execvpe(args[0], args, env)

    env.pop("LAB_UI_PASSWORD", None)
    historical = [*base, "--config", str(USER_DATA / "config.backtest.json"),
                  "--timerange", options.timerange, "--pairs", *options.pairs]
    if options.command == "download":
        stop = int(options.timerange.split("-")[1])
        with tempfile.TemporaryDirectory() as temp:
            bounds = Path(temp) / "download-bounds.json"
            # Binance otherwise returns a full page even at the final request.
            bounds.write_text(json.dumps({
                "exchange": {"_ft_has_params": {
                    "ohlcv_params": {"until": stop * 1000 + 999},
                    "ohlcv_partial_candle": False,
                }}
            }), encoding="utf-8")
            args = ["freqtrade", "download-data", *historical, "--config", str(bounds),
                    "--timeframes", *options.timeframes]
            if options.prepend:
                args.append("--prepend")
            subprocess.run(args, env=env, check=True)
        return

    strategy = ["--strategy", options.strategy, "--timeframe", options.timeframe]
    if options.command == "backtest":
        args = ["freqtrade", "backtesting", *historical, *strategy, "--cache", "none",
                "--export", "trades"]
        os.execvpe(args[0], args, env)
    if options.command == "hyperopt":
        args = ["freqtrade", "hyperopt", *historical, *strategy, "--epochs", str(options.epochs),
                "--hyperopt-loss", options.hyperopt_loss, "--spaces", *options.spaces]
        os.execvpe(args[0], args, env)
    if options.command == "recursive":
        args = ["freqtrade", "recursive-analysis", *historical, *strategy]
        os.execvpe(args[0], args, env)

    with tempfile.TemporaryDirectory() as temp:
        report = Path(temp) / "lookahead.csv"
        result = subprocess.run(
            ["freqtrade", "lookahead-analysis", *historical, *strategy,
             "--minimum-trade-amount", str(MINIMUM_SIGNALS), "--targeted-trade-amount", "20",
             "--lookahead-analysis-exportfilename", str(report)],
            env=env,
        )
        if result.returncode:
            raise SystemExit(result.returncode)
        if not report.is_file():
            raise SystemExit("Lookahead analysis produced no report.")
        with report.open(newline="", encoding="utf-8") as stream:
            rows = list(csv.DictReader(stream))
        if len(rows) != 1 or rows[0]["strategy"] != options.strategy:
            raise SystemExit("Lookahead analysis did not evaluate the requested strategy.")
        if int(rows[0]["total_signals"]) < MINIMUM_SIGNALS or rows[0]["has_bias"] != "False":
            raise SystemExit("Lookahead analysis found bias or too few signals.")


if __name__ == "__main__":
    main()
