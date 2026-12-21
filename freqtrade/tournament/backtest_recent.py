"""Look-back backtest of one tournament group over a recent window (on request).

Usage (host, like run_group.py):
    python3 tournament/backtest_recent.py run <group> <start YYYYMMDD> <end YYYYMMDD> <outdir>
    python3 tournament/backtest_recent.py report <outdir> <start> <end>

Every bot of the group is backtested with exactly the tournament config
(config.base.json + its overlay). The dynamic VolumePairList is frozen to the
list the live bot uses today, because Freqtrade cannot backtest a volume list;
this favours coins that are big today (survivorship bias) and is stated in the
report. No optimisation, no parameter changes, no keys, public data only.
"""

import json
import subprocess
import sys
import zipfile
from pathlib import Path

from bots import ROOT, bots

USER = "/freqtrade/user_data"
CONFIGS = ROOT / "user_data" / "tournament" / "configs"
RESULTS = ROOT / "user_data" / "backtest_results"
ALWAYS = ["BTC/USDT", "ETH/USDT"]  # informative and correlation pairs
TIMEFRAMES = ["5m", "15m", "1h", "4h"]
DOWNLOAD_DAYS_BEFORE = 90  # FreqAI trains on 60 days; 1h startup needs ~42 days


def freqtrade(service, *args, capture=False):
    cmd = ["docker", "compose", "run", "--rm", "-T", "--entrypoint", "freqtrade", service, *args]
    return subprocess.run(cmd, cwd=ROOT, check=True, text=True, capture_output=capture)


def unlock():
    # The container user may own files in the shared volume; on GitHub runners
    # sudo is passwordless, locally this silently does nothing.
    subprocess.run(["sudo", "-n", "chmod", "-R", "a+rwX", str(ROOT / "user_data")], capture_output=True)


def write(path, data):
    unlock()
    path.unlink(missing_ok=True)
    path.write_text(json.dumps(data, indent=1))
    path.chmod(0o666)


def write_configs(bot, pairs=None):
    """Write overlay files on the host, each name only once: files the container
    has touched may belong to the container user afterwards (as in run_group.py)."""
    if pairs is None:
        write(CONFIGS / f"{bot['name']}.json", bot["overlay"])
        return
    for suffix, whitelist in (("backtest", pairs), ("download", sorted(set(pairs) | set(ALWAYS)))):
        write(CONFIGS / f"{bot['name']}-{suffix}.json",
              {"pairlists": [{"method": "StaticPairList"}], "exchange": {"pair_whitelist": whitelist}})


def configs(bot, suffix=None):
    args = ["--userdir", USER, "--config", f"{USER}/config.base.json",
            "--config", f"{USER}/tournament/configs/{bot['name']}.json"]
    if suffix:
        args += ["--config", f"{USER}/tournament/configs/{bot['name']}-{suffix}.json"]
    return args


def live_pairs(bot):
    """The whitelist the live bot builds today (last JSON line of test-pairlist)."""
    out = freqtrade(bot["service"], "test-pairlist", *configs(bot), "--print-json", capture=True).stdout
    for line in reversed(out.strip().splitlines()):
        line = line.strip()
        if line.startswith("["):
            return json.loads(line)
    raise SystemExit(f"No pair list for {bot['name']}:\n{out[-2000:]}")


def start_minus(day, days):
    from datetime import datetime, timedelta
    return (datetime.strptime(day, "%Y%m%d") - timedelta(days=days)).strftime("%Y%m%d")


def load_result(directory, strategy):
    zips = sorted(directory.glob("*.zip"), key=lambda p: p.stat().st_mtime)
    if not zips:
        raise SystemExit(f"No backtest result in {directory}")
    with zipfile.ZipFile(zips[-1]) as archive:
        name = next(n for n in archive.namelist()
                    if n.endswith(".json") and not n.endswith(("_config.json", "_market_change.json")))
        data = json.loads(archive.read(name))
    return data["strategy"][strategy]


def run(group, start, end, outdir):
    members = [b for b in bots() if b["group"] == group]
    if not members:
        raise SystemExit(f"Unknown or disabled group: {group}")
    CONFIGS.mkdir(parents=True, exist_ok=True)
    for bot in members:
        write_configs(bot)
    first = members[0]
    pairs = live_pairs(first)
    print(f"{group}: {len(pairs)} Paare (Stand heute): {pairs}", flush=True)
    for bot in members:
        write_configs(bot, pairs)
    freqtrade(first["service"], "download-data", *configs(first, "download"),
              "--timerange", f"{start_minus(start, DOWNLOAD_DAYS_BEFORE)}-{end}",
              "--timeframes", *TIMEFRAMES)
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    for bot in members:
        unlock()
        target = RESULTS / bot["name"]
        target.mkdir(parents=True, exist_ok=True)
        target.chmod(0o777)
        freqtrade(bot["service"], "backtesting", *configs(bot, "backtest"), "--strategy", bot["strategy"],
                  "--timerange", f"{start}-{end}", "--export", "trades", "--cache", "none",
                  "--backtest-directory", f"{USER}/backtest_results/{bot['name']}")
        unlock()
        result = load_result(target, bot["strategy"])
        trades = [{key: trade.get(key) for key in ("pair", "open_date", "close_date", "open_rate", "close_rate",
                                                   "profit_abs", "profit_ratio", "exit_reason", "enter_tag")}
                  for trade in result.get("trades", [])]
        summary = {key: result.get(key) for key in (
            "total_trades", "wins", "losses", "draws", "profit_total_abs", "profit_total", "profit_factor",
            "max_drawdown_account", "market_change", "starting_balance", "final_balance")}
        (outdir / f"{bot['name']}.json").write_text(json.dumps(
            {"bot": bot["name"], "strategy": bot["strategy"], "title": bot["title"], "profile": bot["profile"],
             "shadow": bot["shadow"], "pairs": pairs, "timerange": f"{start}-{end}",
             "summary": summary, "trades": trades}, indent=1, default=str))
        print(f"{bot['name']}: {summary}", flush=True)


def num(value, sign=True):
    text = f"{value:+,.2f}" if sign else f"{value:,.2f}"
    return text.replace(",", "’").replace(".", ",")


def pct(value):
    return "–" if value is None else num(value * 100) + " %"


def report(outdir, start, end):
    outdir = Path(outdir)
    rows = [json.loads(p.read_text()) for p in sorted(outdir.glob("H_*.json"))]
    lines = [
        f"# Daytrading-Bots – Rückblick-Backtest {start[6:]}.{start[4:6]}.{start[:4]} bis "
        f"{end[6:]}.{end[4:6]}.{end[:4]}",
        "",
        "Auf Wunsch des Repo-Besitzers. Gleiche Konfiguration wie im Turnier, keine Optimierung, "
        "10’000 USDT Start je Bot, 0,1 % Gebühr pro Kauf und Verkauf (Binance Spot).",
        "",
        "> ⚠️ Die Coin-Liste ist auf die heutige Liste der Live-Bots eingefroren (Freqtrade kann eine "
        "Volumen-Liste nicht backtesten). Das bevorzugt Coins, die heute gross sind. Ein Monat ist eine kleine "
        "Stichprobe; das Ergebnis ist keine Gewinnprognose.",
        "",
        "| Bot | Profil | Trades | Gewinner | Ergebnis (USDT) | Rendite | Profit-Faktor | Max. Drawdown | Markt |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        s = row["summary"]
        trades = s.get("total_trades") or 0
        wins = f"{s.get('wins', 0)} ({s.get('wins', 0) / trades:.0%})" if trades else "–"
        pf = s.get("profit_factor")
        drawdown = s.get("max_drawdown_account")
        lines.append(
            f"| {row['strategy']} {row['title']} | {row['profile']} | {trades} | {wins} | "
            f"{num(s.get('profit_total_abs') or 0)} | {pct(s.get('profit_total'))} | "
            f"{'–' if not trades or pf is None else num(pf, sign=False)} | "
            f"{'–' if drawdown is None else pct(-abs(drawdown))} | {pct(s.get('market_change'))} |"
        )
    lines += ["", "«Markt» = durchschnittliche Kursänderung der gehandelten Coins im selben Zeitraum.", ""]
    for row in rows:
        if row["profile"] != "normal" or not row["trades"]:
            continue
        lines += [f"## {row['strategy']} {row['title']} – Trades (Profil normal)", "",
                  "| Coin | Kauf | Verkauf | Ergebnis (USDT) | Grund |", "|---|---|---|---:|---|"]
        for trade in row["trades"]:
            lines.append(f"| {trade['pair']} | {str(trade['open_date'])[:16]} | {str(trade['close_date'])[:16]} | "
                         f"{num(trade['profit_abs'])} | {trade['exit_reason']} |")
        lines.append("")
    (outdir / "README.md").write_text("\n".join(lines))


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run(*sys.argv[2:6])
    elif sys.argv[1] == "report":
        report(*sys.argv[2:5])
    else:
        raise SystemExit(__doc__)
