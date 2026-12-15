"""Features of one setup, computed only from candles up to the entry decision (no look-ahead).

Used by the AI filter (ml.py) to learn which setups tend to reach the 1:1 target.
"""

import math

FEATURES = [
    "side", "session_us", "smt", "smt_gap_bp", "k", "run", "penetration_atr", "risk_atr", "structure_atr",
    "level_age_min", "volume_ratio", "minutes_since_open", "move_since_open_atr", "trend_30_atr",
    "body_bos_atr", "weekday", "atr_points",
]


def _mean(values):
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def features(event, session_start, session_us):
    bars = event["bars"]
    sweep = event["sweep_idx"]
    bos = event["entry_idx"] - 1
    sign = 1 if event["side"] == "long" else -1
    before = bars[max(0, sweep - 30):sweep] or bars[:1]
    atr = max(_mean(bar[2] - bar[3] for bar in before), 0.25)
    volume_before = _mean(bar[5] for bar in before)
    volume_setup = _mean(bar[5] for bar in bars[sweep:bos + 1])
    first = next((bar for bar in bars if bar[0] >= session_start), bars[0])
    smt = event.get("smt")
    gap = 0.0
    if event.get("es_ref") and event.get("es_extreme") is not None:
        # long: ES low stayed above its reference low; short: ES high stayed below its reference high
        gap = sign * (event["es_extreme"] - event["es_ref"]) / event["es_ref"] * 10_000
    bos_bar = bars[bos]
    trend_from = bars[max(0, sweep - 30)][4]
    return {
        "side": sign,
        "session_us": 1 if session_us else 0,
        "smt": 1 if smt is True else 0 if smt is False else -1,
        "smt_gap_bp": gap,
        "k": event["k"],
        "run": event["run"],
        "penetration_atr": event["penetration"] / atr,
        "risk_atr": abs(event["entry_open"] - event["extreme"]) / atr,
        "structure_atr": abs(event["level"] - event["structure"]) / atr,
        "level_age_min": (event["sweep_ts"] - event["level_ts"]) / 60,
        "volume_ratio": volume_setup / volume_before if volume_before else 1.0,
        "minutes_since_open": (event["entry_ts"] - session_start) / 60,
        "move_since_open_atr": sign * (bos_bar[4] - first[1]) / atr,
        "trend_30_atr": sign * (bars[sweep][4] - trend_from) / atr,
        "body_bos_atr": sign * (bos_bar[4] - bos_bar[1]) / atr,
        "weekday": _weekday(event["entry_ts"]),
        "atr_points": atr,
    }


def _weekday(ts):
    return math.floor((ts // 86_400 + 3) % 7)  # 0 = Monday (1970-01-01 was a Thursday)
