"""Bot list for the Daytrading-Lab tournament (Issue #60).

All four hypotheses run in all three profiles. Hypotheses whose backtest was
rejected run as clearly labelled shadow bots. Variant and sizing come from the
committed test result when present.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
PROFILES = ("vorsichtig", "normal", "aggressiv")
STRATEGIES = {
    "H_032": {"hypothesis": "H-032", "group": "h032", "title": "Kapitulations-Rebound"},
    "H_033": {"hypothesis": "H-033", "group": "h033", "title": "BTC-Lead-Lag"},
    "H_034": {"hypothesis": "H-034", "group": "h034", "title": "Volumen-Explosion"},
    "H_035": {"hypothesis": "H-035", "group": "h035", "title": "Funding-Squeeze"},
    "H_036": {"hypothesis": "H-036", "group": "h036", "title": "Trend-Rücksetzer",
              "profiles": ("normal", "aggressiv", "fix2")},
    "H_037": {"hypothesis": "H-037", "group": "h037", "title": "Swing-Ausbruch",
              "profiles": ("normal", "aggressiv", "fix2")},
    "H_038": {"hypothesis": "H-038", "group": "h038", "title": "Kurzfrist-Trend"},
    "H_039": {"hypothesis": "H-039", "group": "h039", "title": "Retest"},
    "H_040": {"hypothesis": "H-040", "group": "h040", "title": "US-Session-Momentum"},
}
# Abgeschaltete Strategien laufen nicht mehr, bleiben aber im Bericht erwähnt.
DISABLED = {
    "H_038": "Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt "
             "(Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).",
    "H_039": "Ersetzt durch H-040 US-Session-Momentum.",
    "H_034": "Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier "
             "95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).",
}
MAX_OPEN = {"vorsichtig": 2, "normal": 3, "aggressiv": 4, "fix2": 3}
H034_PAIRLISTS = {
    "v1": {"offset": 19, "number_assets": 61},
    "v2": {"offset": 39, "number_assets": 81},
}


def hypothesis_status(hid: str) -> str:
    path = REPO / "docs/research/hypotheses.json"
    if not path.exists():  # e.g. inside the container, where only freqtrade/ is mounted
        return "open"
    entries = json.loads(path.read_text())
    for entry in entries:
        if entry.get("id") == hid:
            return entry.get("status", "open")
    return "open"


def test_choice(hid: str) -> tuple[str, str]:
    path = ROOT / "results" / hid / "test.json"
    if path.exists():
        result = json.loads(path.read_text())
        return result.get("variant", "v1"), result.get("sizing", "fixed")
    dev = ROOT / "results" / hid / "dev.json"
    if dev.exists():
        return json.loads(dev.read_text()).get("bestVariant", "v1"), "fixed"
    return "v1", "fixed"


def bots() -> list[dict]:
    out = []
    for strategy, meta in STRATEGIES.items():
        if strategy in DISABLED:
            continue
        hid = meta["hypothesis"]
        variant, sizing = test_choice(hid)
        if strategy == "H_040":
            sizing = "score"
        status = hypothesis_status(hid)
        for profile in meta.get("profiles", PROFILES):
            overlay = {
                "lab_profile": profile, "lab_sizing": sizing, "lab_variant": variant,
                "max_open_trades": MAX_OPEN[profile],
                "bot_name": f"{strategy}-{profile}",
            }
            if strategy in ("H_037", "H_038", "H_039", "H_040"):
                overlay["timeframe"] = "1h"
            if strategy in ("H_036", "H_037", "H_038", "H_039", "H_040"):
                wrapped = "(WBTC|WBETH|BETH|PAXG|BTCB|BTCST)/.*"
                if strategy == "H_040":
                    base = json.loads((ROOT / "user_data/config.base.json").read_text())
                    overlay["exchange"] = {"pair_blacklist": [*base["exchange"]["pair_blacklist"], wrapped]}
                else:
                    overlay["pair_blacklist"] = [wrapped]
                overlay["pairlists"] = [
                    {"method": "VolumePairList", "number_assets": 10 if strategy == "H_040" else 20, "sort_key": "quoteVolume",
                     "min_value": 0},
                    {"method": "AgeFilter", "min_days_listed": 30},
                    {"method": "SpreadFilter", "max_spread_ratio": 0.005},
                ]
            if strategy in ("H_032", "H_033"):
                overlay["timeframe"] = "5m"
            if strategy == "H_034":
                offset = H034_PAIRLISTS[variant]
                overlay["pairlists"] = [
                    {"method": "VolumePairList", "number_assets": 130, "sort_key": "quoteVolume",
                     "min_value": 1_000_000},
                    {"method": "OffsetFilter", **offset},
                    {"method": "AgeFilter", "min_days_listed": 30},
                    {"method": "SpreadFilter", "max_spread_ratio": 0.0015},
                ]
            out.append({
                "name": f"{strategy}-{profile}", "strategy": strategy, "group": meta["group"],
                "hypothesis": hid, "title": meta["title"], "profile": profile, "variant": variant,
                "sizing": sizing, "status": status,
                "shadow": status != "passed",
                "paused_reason": ("Keine kostenlose Live-Funding-Quelle, die von GitHub-Runnern "
                                  "erreichbar ist; Bot läuft, kann aber nicht einsteigen."
                                  if strategy == "H_035" else None),
                "overlay": overlay,
            })
    return out


if __name__ == "__main__":
    print(json.dumps(bots(), indent=1, ensure_ascii=False))
