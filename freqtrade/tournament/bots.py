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
    "H_041": {"hypothesis": "H-041", "group": "h041", "title": "KI-Bot", "service": "lab-ai"},
}
# Abgeschaltete Strategien laufen nicht mehr, bleiben aber im Bericht erwähnt.
DISABLED = {
    "H_038": "Am 06.12.2026 durch den verbesserten Nachfolger H-039 Retest ersetzt "
             "(Backtest 2023: Profit-Faktor 0,41, Kauf meist am lokalen Hoch).",
    "H_039": "Ersetzt durch H-040 US-Session-Momentum.",
    "H_034": "Am 05.12.2026 abgeschaltet: Backtest in jedem Jahr negativ und im Turnier "
             "95 Trades mit −668 USDT über alle Profile (Kauf meist am Top eines Pumps).",
    "H_035": "Am 21.12.2026 abgeschaltet: Keine kostenlose Live-Funding-Quelle, die von "
             "GitHub-Runnern erreichbar ist, deshalb konnte der Bot nie einsteigen.",
    # Aufgeräumt am 22.12.2026 (Wunsch Repo-Besitzer). Wieder einschalten: Zeile hier
    # löschen, die Gruppe in freqtrade-tournament.yml eintragen, dort Zeitplan und Anschlusslauf
    # wieder einbauen und den Workflow in wecker.py bei CHAINS ergänzen.
    "H_041": "Am 28.12.2026 abgeschaltet (Wunsch Repo-Besitzer): seit 21.12. im Minus, vorsichtig −2,0 % "
             "(27 Trades), normal −4,5 % (31), aggressiv −6,2 % (33), rund ein Drittel Treffer.",
    "H_032": "Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (Stresstest negativ). Die Idee "
             "„nach Abstürzen kaufen“ läuft besser im Claude Daytrading Bot.",
    "H_033": "Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (2020–2023 Profit-Faktor 0,80).",
    "H_036": "Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (2020–2023 in jedem Jahr im Minus).",
    "H_037": "Am 22.12.2026 abgeschaltet: Backtest nicht bestanden (2023 Profit-Faktor 0,85).",
    "H_040": "Am 22.12.2026 abgeschaltet: Test 2022 −18,5 %; Momentum am Tag war bei Krypto auch in "
             "432 Varianten nicht stabil (H-050). Auf dem Nasdaq läuft die Idee im Claude Daytrading Bot.",
}
MAX_OPEN = {"vorsichtig": 2, "normal": 3, "aggressiv": 4, "fix2": 3}
# H-041 KI-Bot: fixed list of 20 liquid coins (FreqAI trains one model per coin).
H041_PAIRS = [
    "BTC/USDT", "ETH/USDT", "SOL/USDT", "XRP/USDT", "BNB/USDT", "DOGE/USDT", "ADA/USDT",
    "LINK/USDT", "AVAX/USDT", "SUI/USDT", "LTC/USDT", "TRX/USDT", "DOT/USDT", "BCH/USDT",
    "NEAR/USDT", "AAVE/USDT", "UNI/USDT", "PEPE/USDT", "APT/USDT", "ARB/USDT",
]


def h041_freqai(identifier: str) -> dict:
    """FreqAI settings of the KI-Bot (local LightGBM, no cloud, no keys)."""
    return {
        "freqaimodel": "LightGBMRegressor",
        "freqai": {
            "enabled": True,
            "identifier": identifier,
            "purge_old_models": 2,
            "train_period_days": 60,
            "backtest_period_days": 7,
            "live_retrain_hours": 6,
            "expiration_hours": 12,
            "fit_live_predictions_candles": 300,
            "feature_parameters": {
                "include_timeframes": ["1h", "4h"],
                "include_corr_pairlist": ["BTC/USDT", "ETH/USDT"],
                "label_period_candles": 6,
                "include_shifted_candles": 1,
                "indicator_periods_candles": [12, 24, 48],
                "DI_threshold": 0.9,
                "weight_factor": 0.9,
                "principal_component_analysis": False,
                "use_SVM_to_remove_outliers": False,
            },
            "data_split_parameters": {"test_size": 0.25, "shuffle": False},
            "model_training_parameters": {
                "n_estimators": 400, "learning_rate": 0.03, "num_leaves": 31,
                "min_child_samples": 50, "subsample": 0.8, "subsample_freq": 1,
                "colsample_bytree": 0.7, "n_jobs": 1, "verbosity": -1,
            },
        },
    }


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
            if strategy == "H_041":
                overlay["timeframe"] = "1h"
                overlay["exchange"] = {"pair_whitelist": H041_PAIRS}
                overlay["pairlists"] = [{"method": "StaticPairList"}]
                overlay.update(h041_freqai(f"h041-{profile}"))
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
                "sizing": sizing, "status": status, "service": meta.get("service", "lab"),
                "shadow": status != "passed",
                "paused_reason": None,
                "overlay": overlay,
            })
    return out


if __name__ == "__main__":
    print(json.dumps(bots(), indent=1, ensure_ascii=False))
