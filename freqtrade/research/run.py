"""Run the preregistered Daytrading-Lab backtests for one hypothesis.

Phase ``dev`` only touches 2020-2022 and picks the best variant. Phase ``test``
needs the committed dev result and is the one-time look at 2023, plus the
full-period, stress and bias checks. Results: freqtrade/results/<H-ID>/.
"""

import argparse
import json
import os
import shlex
import subprocess
import tempfile
from datetime import UTC, datetime
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
USER = Path(os.environ.get("LAB_USERDIR", "/freqtrade/user_data"))
RESULTS = Path(os.environ.get("LAB_RESULTS", ROOT / "results"))
FT = shlex.split(os.environ.get("FT_CMD", "freqtrade"))
FEE = 0.001
STRESS_FEE = 0.002
BIAS_RANGE = os.environ.get("R_BIAS", "20200101-20230101")  # dev years only

HYPOTHESES = {
    "H-032": {"strategy": "H_032", "timeframe": "5m", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 40), "data_tf": "5m"},
    "H-033": {"strategy": "H_033", "timeframe": "5m", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 40), "data_tf": "5m"},
    "H-034": {"strategy": "H_034", "timeframe": "15m", "variants": ["v1", "v2"],
              "universe": ("rank_24h", 20, 120), "data_tf": "15m"},
    "H-036": {"strategy": "H_036", "timeframe": "15m", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 20), "data_tf": "15m",
              "extraProfiles": ["fix2"]},
    "H-037": {"strategy": "H_037", "timeframe": "1h", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 20), "data_tf": "1h",
              "extraProfiles": ["fix2"]},
    "H-038": {"strategy": "H_038", "timeframe": "1h", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 20), "data_tf": "1h"},
    "H-039": {"strategy": "H_039", "timeframe": "1h", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 20), "data_tf": "1h"},
    "H-035": {"strategy": "H_035", "timeframe": "15m", "variants": ["v1", "v2"],
              "universe": ("rank_7d", 1, 40), "data_tf": "15m", "needs_funding": True},
}


def pairs_for(spec: dict, start: str, stop: str) -> list[str]:
    ranks = pd.read_feather(USER / "research" / "universe_daily.feather")
    column, low, high = spec["universe"]
    window = ranks[(ranks["date"] >= pd.Timestamp(start, tz="UTC")) & (ranks["date"] < pd.Timestamp(stop, tz="UTC"))]
    pairs = set(window.loc[window[column].between(low, high), "pair"])
    pairs |= {"BTC/USDT", "ETH/USDT"}
    data = USER / "data" / "binance"
    keep = [p for p in sorted(pairs) if (data / f"{p.replace('/', '_')}-{spec['data_tf']}.feather").exists()]
    if spec.get("needs_funding"):
        funding = USER / "research" / "funding"
        keep = [p for p in keep if (funding / f"{p.replace('/', '_')}.feather").exists() or p in ("BTC/USDT",)]
    return keep


def backtest(spec, variant, profile, sizing, timerange, pairs, fee=FEE, tag="") -> dict:
    out_dir = Path(tempfile.mkdtemp(prefix="bt-"))
    overlay = out_dir / "overlay.json"
    overlay.write_text(json.dumps({"lab_variant": variant, "lab_sizing": sizing, "lab_cross_pairs": pairs}))
    cmd = [*FT, "backtesting", "--userdir", str(USER),
           "--config", str(USER / "config.base.json"), "--config", str(USER / "config.backtest.json"),
           "--config", str(USER / f"config.profile-{profile}.json"), "--config", str(overlay),
           "--strategy", spec["strategy"], "--timeframe", spec["timeframe"],
           "--timerange", timerange, "--fee", str(fee), "--cache", "none",
           "--export", "trades", "--backtest-directory", str(out_dir), "--pairs", *pairs]
    print(f"[run] {spec['strategy']} {variant} {profile} {sizing} {timerange} fee={fee} {tag}", flush=True)
    log = subprocess.run(cmd, capture_output=True, text=True)
    if log.returncode != 0:
        print(log.stdout[-4000:], log.stderr[-4000:], flush=True)
        raise RuntimeError("backtest failed")
    from freqtrade.data.btanalysis import get_latest_backtest_filename, load_backtest_stats
    stats = load_backtest_stats(out_dir / get_latest_backtest_filename(out_dir))
    s = stats["strategy"][spec["strategy"]]
    return s, pd.DataFrame(s["trades"])


YEARS = {"2020": "20200101-20210101", "2021": "20210101-20220101",
         "2022": "20220101-20230101", "2023": "20230101-20240101"}


def yearly(spec, variant, profile, sizing, years, fee=FEE, tag="") -> dict:
    """Backtest calendar years separately (memory: ~100 pairs of 5m data per year).

    Each year starts with a fresh 10'000 USDT wallet. Totals add the yearly
    profits; max drawdown is the worst yearly drawdown.
    """
    parts, frames, pairs_used = [], [], 0
    for year in years:
        start, stop = YEARS[year].split("-")
        pairs = pairs_for(spec, f"{start[:4]}-01-01", f"{stop[:4]}-01-01")
        pairs_used = max(pairs_used, len(pairs))
        s, trades = backtest(spec, variant, profile, sizing, YEARS[year], pairs, fee, f"{tag} {year}")
        parts.append(s)
        frames.append(trades)
    trades = pd.concat([f for f in frames if not f.empty], ignore_index=True) if any(
        not f.empty for f in frames) else pd.DataFrame()
    summary = {"total_trades": sum(p["total_trades"] for p in parts),
               "profit_total_abs": sum(p["profit_total_abs"] for p in parts),
               "max_drawdown_account": max(p.get("max_drawdown_account", 0.0) for p in parts)}
    summary["profit_total"] = summary["profit_total_abs"] / 10_000
    out = metrics(summary, trades, ",".join(years), variant, profile, sizing, fee)
    out["pairsMax"] = pairs_used
    out["yearlyDrawdown"] = {y: p.get("max_drawdown_account", 0.0) for y, p in zip(years, parts)}
    return out


def profit_factor(profits: pd.Series) -> float | None:
    wins, losses = profits[profits > 0].sum(), -profits[profits < 0].sum()
    if losses == 0:
        return None if wins == 0 else float("inf")
    return float(wins / losses)


def metrics(s, trades, timerange, variant, profile, sizing, fee) -> dict:
    out = {"variant": variant, "profile": profile, "sizing": sizing, "timerange": timerange,
           "fee": fee, "trades": int(s["total_trades"]),
           "netReturn": float(s["profit_total"]), "profitAbs": float(s["profit_total_abs"]),
           "maxDrawdown": float(s.get("max_drawdown_account", 0.0)),
           "profitFactor": None, "winRate": None, "avgProfitRatio": None, "grossEdge": None,
           "avgHoldMinutes": None, "feesPaid": None, "years": {}, "pairsTraded": 0,
           "exitReasons": {}}
    if trades.empty:
        return out
    profits = trades["profit_abs"]
    out["profitFactor"] = profit_factor(profits)
    out["winRate"] = float((profits > 0).mean())
    out["avgProfitRatio"] = float(trades["profit_ratio"].mean())
    out["grossEdge"] = out["avgProfitRatio"] + 2 * fee
    out["avgHoldMinutes"] = float(trades["trade_duration"].mean())
    out["feesPaid"] = float((trades["stake_amount"] * fee * 2).sum())
    out["pairsTraded"] = int(trades["pair"].nunique())
    out["exitReasons"] = trades["exit_reason"].value_counts().to_dict()
    close = pd.to_datetime(trades["close_date"], utc=True)
    for year, group in trades.groupby(close.dt.year):
        out["years"][str(year)] = {"trades": len(group), "profitAbs": float(group["profit_abs"].sum()),
                                   "profitFactor": profit_factor(group["profit_abs"])}
    return out


def startup_candles(spec) -> list[str]:
    base = {"H_032": 1200, "H_033": 4082, "H_034": 2900, "H_035": 200, "H_036": 1200, "H_037": 1000, "H_038": 400, "H_039": 400}[spec["strategy"]]
    return [str(base), str(base + 1000)]


def bias_checks(spec, variant, pairs) -> dict:
    # A fixed 12-pair subset (incl. BTC/ETH) for signals *and* cross-pair peers keeps memory low.
    subset = sorted({"BTC/USDT", "ETH/USDT", *pairs[:10]})
    with tempfile.TemporaryDirectory() as tmp:
        overlay = Path(tmp) / "overlay.json"
        overlay.write_text(json.dumps({"lab_variant": variant, "lab_cross_pairs": subset}))
        csv = Path(tmp) / "lookahead.csv"
        common = ["--userdir", str(USER), "--config", str(USER / "config.base.json"),
                  "--config", str(USER / "config.backtest.json"),
                  "--config", str(USER / "config.profile-normal.json"), "--config", str(overlay),
                  "--strategy", spec["strategy"], "--timeframe", spec["timeframe"],
                  "--timerange", BIAS_RANGE, "--pairs", *subset]
        look = subprocess.run([*FT, "lookahead-analysis", *common, "--minimum-trade-amount", "5",
                               "--targeted-trade-amount", "20",
                               "--lookahead-analysis-exportfilename", str(csv)],
                              capture_output=True, text=True)
        table = pd.read_csv(csv) if csv.exists() else pd.DataFrame()
        rec = subprocess.run([*FT, "recursive-analysis", *common, "--startup-candle", *startup_candles(spec)],
                             capture_output=True, text=True)
    lookahead = {"returncode": look.returncode, "rows": table.to_dict("records"),
                 "tail": (look.stdout + look.stderr)[-3000:]}
    bias = None
    if not table.empty and "has_bias" in table.columns:
        bias = bool(table["has_bias"].astype(str).str.lower().eq("true").any())
    return {"lookaheadBias": bias, "lookahead": lookahead,
            "recursive": {"returncode": rec.returncode, "tail": (rec.stdout + rec.stderr)[-6000:]}}


def phase_dev(hid: str) -> dict:
    spec = HYPOTHESES[hid]
    runs = [yearly(spec, v, "normal", sizing, ["2020", "2021", "2022"])
            for v in spec["variants"] for sizing in ("fixed", "score")]
    fixed = [r for r in runs if r["sizing"] == "fixed"]
    best = max(fixed, key=lambda r: ((r["profitFactor"] or 0.0), r["trades"]))
    return {"hypothesis": hid, "phase": "dev", "generatedAt": datetime.now(UTC).isoformat(),
            "walletResetPerYear": True, "runs": runs, "bestVariant": best["variant"],
            "selectionRule": "höchster Profit-Faktor 2020–2022, Profil normal, fixer Einsatz"}


def phase_test(hid: str) -> dict:
    spec = HYPOTHESES[hid]
    dev = json.loads((RESULTS / hid / "dev.json").read_text())
    variant = dev["bestVariant"]
    test = [yearly(spec, variant, profile, sizing, ["2023"], tag="TEST")
            for profile in ("vorsichtig", "normal", "aggressiv", *spec.get("extraProfiles", []))
            for sizing in ("fixed", "score")]
    normal = {r["sizing"]: r for r in test if r["profile"] == "normal"}
    f, sc = normal["fixed"], normal["score"]
    score_better = ((sc["profitFactor"] or 0) > (f["profitFactor"] or 0)
                    and sc["maxDrawdown"] <= 1.5 * max(f["maxDrawdown"], 1e-9))
    sizing = "score" if score_better else "fixed"
    years = ["2020", "2021", "2022", "2023"]
    full = yearly(spec, variant, "normal", sizing, years, tag="FULL")
    stress = yearly(spec, variant, "normal", sizing, years, fee=STRESS_FEE, tag="STRESS")
    bias = bias_checks(spec, variant, pairs_for(spec, "2020-01-01", "2023-01-01"))
    chosen = normal[sizing]
    years_positive = sum(1 for y in ("2020", "2021", "2022", "2023")
                         if full["years"].get(y, {}).get("profitAbs", 0) > 0)
    checks = {
        "profitFactor2023>=1.2": (chosen["profitFactor"] or 0) >= 1.2,
        "trades2020-2023>=100": full["trades"] >= 100,
        "yearsPositive>=3of4": years_positive >= 3,
        "maxDrawdownNormal<20%": full["maxDrawdown"] < 0.20,
        "grossEdge>=2xRoundtrip": (full["grossEdge"] or 0) >= 2 * 2 * FEE,
        "stressReturn>=-5%": stress["netReturn"] >= -0.05,
        "noLookaheadBias": bias["lookaheadBias"] is False,
    }
    return {"hypothesis": hid, "phase": "test", "generatedAt": datetime.now(UTC).isoformat(),
            "variant": variant, "sizing": sizing, "scoreBetter": score_better,
            "test2023": test, "full": full, "stress": stress, "yearsPositive": years_positive,
            "bias": bias, "checks": checks, "passed": all(checks.values()),
            "walletResetPerYear": True}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("hypothesis", choices=sorted(HYPOTHESES))
    parser.add_argument("phase", choices=("dev", "test"))
    args = parser.parse_args()
    target = RESULTS / args.hypothesis
    target.mkdir(parents=True, exist_ok=True)
    if args.phase == "dev":
        result = phase_dev(args.hypothesis)
        (target / "dev.json").write_text(json.dumps(result, indent=1, default=str))
    else:
        if (target / "test.json").exists():
            raise SystemExit("2023 test already consumed for this hypothesis.")
        result = phase_test(args.hypothesis)
        (target / "test.json").write_text(json.dumps(result, indent=1, default=str))
    print(json.dumps({k: v for k, v in result.items() if k in ("bestVariant", "checks", "passed")}, indent=1))


if __name__ == "__main__":
    main()
