"""AI filter test for H-044: can a model learn from past setups which ones reach the 1:1 target?

Walk-forward by year: for every test year the model is trained only on earlier years
(at least two), then decides on the test year's setups. Free and local: scikit-learn.
Input: CSV files written by backtest.py --export. Output: German Markdown report.

Each setup is evaluated on its own (one MNQ position sizing as in the bot, costs included);
overlapping positions are ignored, which is stated in the report.
"""

import argparse
import csv
import random
from collections import defaultdict
from pathlib import Path

from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from features import FEATURES

SHARES = (0.30, 0.15)   # trade the best 30 % / 15 % (cut-off from training years only), fixed in advance
MIN_TRAIN_YEARS = 2


def load(paths):
    rows = []
    for path in paths:
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                rows.append({"day": row["day"], "x": [float(row[name]) for name in FEATURES],
                             "r": float(row["r"]), "target": int(row["target"]), "exit": row["exit"],
                             "session_us": int(float(row["session_us"])), "smt": int(float(row["smt"]))})
    return rows


def models():
    return {
        "Gradient Boosting": lambda: HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200,
                                                                    min_samples_leaf=30, random_state=0),
        "Logistische Regression": lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=1000)),
    }


def summary(rows):
    n = len(rows)
    if not n:
        return {"n": 0, "avg_r": 0.0, "sum_r": 0.0, "pf": None, "target": 0.0}
    wins = sum(r["r"] for r in rows if r["r"] > 0)
    losses = -sum(r["r"] for r in rows if r["r"] <= 0)
    return {"n": n, "avg_r": sum(r["r"] for r in rows) / n, "sum_r": sum(r["r"] for r in rows),
            "pf": wins / losses if losses else None, "target": sum(r["target"] for r in rows) / n}


def walk_forward(rows):
    years = sorted({row["day"][:4] for row in rows})
    results = defaultdict(lambda: defaultdict(list))  # strategy -> year -> rows
    for i, year in enumerate(years):
        test = [row for row in rows if row["day"][:4] == year]
        train = [row for row in rows if row["day"][:4] < year]
        results["alle Setups (ohne KI)"][year] = test
        results["nur mit SMT (Regel)"][year] = [row for row in test if row["smt"] == 1]
        if i < MIN_TRAIN_YEARS or len({r["target"] for r in train}) < 2:
            continue
        for name, build in models().items():
            model = build()
            model.fit([r["x"] for r in train], [r["target"] for r in train])
            fitted = sorted(model.predict_proba([r["x"] for r in train])[:, 1])
            proba = model.predict_proba([r["x"] for r in test])[:, 1]
            for share in SHARES:
                cut = fitted[int(len(fitted) * (1 - share))]
                results[f"KI {name}, beste {share:.0%}"][year] = [row for row, p in zip(test, proba) if p >= cut]
    return years[MIN_TRAIN_YEARS:], results


def chance(pool, chosen, runs=1000):
    """Share of random selections of the same size that reach at least the same total R."""
    rng = random.Random(0)
    target = sum(row["r"] for row in chosen)
    hits = sum(sum(row["r"] for row in rng.sample(pool, len(chosen))) >= target for _ in range(runs))
    return hits / runs


def fmt(value, digits=2):
    return "–" if value is None else f"{value:.{digits}f}".replace(".", ",")


def render(rows, years, results):
    lines = [
        "# KI-Filter-Test (H-044)",
        "",
        f"{len(rows)} Setups (Sweep + BOS, mit und ohne SMT) aus London- und US-Session. Für jedes Testjahr lernt "
        f"das Modell nur aus den Jahren davor (mindestens {MIN_TRAIN_YEARS}). Bewertet werden die Testjahre "
        f"{years[0]}–{years[-1]}. Ergebnis je Setup in R nach Kosten (1 R = geplantes Risiko von 1 % des Kontos). "
        "Überlappende Positionen werden nicht ausgeschlossen. Die KI handelt nur die besten 30 % bzw. 15 % der Setups; "
        "die Grenze dafür stammt nur aus den Trainingsjahren und war vor dem Test festgelegt.",
        "",
        "## Gesamt über alle Testjahre",
        "",
        "| Strategie | Trades | Ziel erreicht | Ø R pro Trade | Summe R | Profit-Faktor | Zufall gleich gut oder besser |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    pool = [row for year in years for row in results["alle Setups (ohne KI)"].get(year, [])]
    for name, by_year in results.items():
        chosen = [row for year in years for row in by_year.get(year, [])]
        s = summary(chosen)
        luck = "–" if name.startswith("alle") or not chosen else f"{chance(pool, chosen):.0%}"
        lines.append(f"| {name} | {s['n']} | {fmt(s['target'] * 100, 1)} % | {s['avg_r']:+.3f} | {s['sum_r']:+.1f} | "
                     f"{fmt(s['pf'])} | {luck} |")
    lines += ["", "*Zufall gleich gut oder besser*: Anteil von 1000 zufälligen Auswahlen gleicher Grösse aus allen "
              "Setups der Testjahre, die mindestens dieselbe Summe R erreichen. Weil vier KI-Varianten getestet werden, "
              "sollte die beste unter etwa 1 % liegen, damit sie kaum noch durch Glück zu erklären ist."]
    lines += ["", "## Pro Testjahr (Summe R / Trades)", "",
              "| Strategie | " + " | ".join(years) + " |", "| --- | " + " | ".join("---:" for _ in years) + " |"]
    for name, by_year in results.items():
        cells = []
        for year in years:
            s = summary(by_year.get(year, []))
            cells.append(f"{s['sum_r']:+.1f} / {s['n']}")
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    for session, label in ((0, "London"), (1, "US")):
        lines += ["", f"## Nur {label}-Session", "",
                  "| Strategie | Trades | Ø R pro Trade | Summe R | Profit-Faktor |", "| --- | ---: | ---: | ---: | ---: |"]
        for name, by_year in results.items():
            chosen = [row for year in years for row in by_year.get(year, []) if row["session_us"] == session]
            s = summary(chosen)
            lines.append(f"| {name} | {s['n']} | {s['avg_r']:+.3f} | {s['sum_r']:+.1f} | {fmt(s['pf'])} |")
    lines += ["", "Ein Ø R über 0 nach Kosten in mehreren Testjahren wäre ein Hinweis auf einen echten Vorteil; "
              "ein einzelnes gutes Jahr nicht.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = load(args.csv)
    years, results = walk_forward(rows)
    report = render(rows, years, results)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(report, encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
