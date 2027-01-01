"""H-055: fade large weekend moves of HIP-3 perps shortly before the real market reopens.

Rules are fixed before the first look at the data, see docs/research/hypotheses.json."""
import gzip, json, math, sys
from collections import defaultdict
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
COST = 2 * (0.0009 + 0.0005)  # fee plus assumed slippage, both sides
MIN_VOLUME = 100_000          # USD traded in the 24 h before entry
INDEX = {"XYZ100", "SP500", "US500", "USTECH", "USA500", "NDX", "SPX", "GOLD", "SILVER", "CL", "WTIOIL", "BRENTOIL",
         "OIL", "COPPER", "NATGAS", "PLATINUM", "PALLADIUM", "JP225", "KR200", "NIKKEI", "RUT", "SMALL2000", "US100", "GAS"}
CRYPTO = {"BTC", "ETH", "SOL", "HYPE", "XRP", "DOGE", "XMR", "ZEC"}


def trades(data, threshold):
    found = []
    for name, rows in data["coins"].items():
        bars = {r[0]: r for r in rows}
        short = name.split(":")[1]
        if not rows or short in CRYPTO:
            continue
        day = datetime.fromtimestamp(rows[0][0], NY).date()
        last = datetime.fromtimestamp(rows[-1][0], NY).date()
        while day <= last:
            if day.weekday() == 6:
                at = lambda offset, hour: int(datetime(day.year, day.month, day.day, hour, tzinfo=NY).timestamp()) if offset == 0 \
                    else int(datetime.combine(day + timedelta(offset), datetime.min.time().replace(hour=hour), NY).timestamp())
                entry_ts, exit_ts = at(0, 17), (at(0, 20) if short in INDEX else at(1, 10))
                ref = bars.get(at(-2, 16))  # candle ending Friday 17:00 New York
                entry, leave = bars.get(entry_ts), bars.get(exit_ts)
                volume = sum(bars[t][5] * bars[t][4] for t in range(entry_ts - 86_400, entry_ts, 3600) if t in bars)
                if ref and entry and leave and volume >= MIN_VOLUME:
                    move = entry[1] / ref[4] - 1
                    if abs(move) >= threshold:
                        gross = -math.copysign(1, move) * (leave[1] / entry[1] - 1)
                        found.append((str(day), name, move, gross))
            day += timedelta(1)
    return sorted(found)


def describe(found):
    if not found:
        return "0 trades"
    weeks = defaultdict(list)
    for day, _, _, gross in found:
        weeks[day].append(gross - COST)
    means = [sum(v) / len(v) for _, v in sorted(weeks.items())]
    n, m = len(means), sum(means) / len(means)
    sd = math.sqrt(sum((x - m) ** 2 for x in means) / (n - 1)) if n > 1 else float("nan")
    half = n // 2
    gross = sum(t[3] for t in found) / len(found)
    return (f"{len(found)} trades, {n} weekends, gross {gross:+.3%}, net {gross - COST:+.3%}, wins "
            f"{sum(t[3] > COST for t in found) / len(found):.0%}, weekend mean {m:+.3%}, t {m / sd * math.sqrt(n):+.2f}, "
            f"halves {sum(means[:half]) / max(half, 1):+.3%} / {sum(means[half:]) / (n - half):+.3%}, "
            f"worst {min(t[3] for t in found):+.2%}, best {max(t[3] for t in found):+.2%}")


if __name__ == "__main__":
    with gzip.open(sys.argv[1], "rt") as handle:
        data = json.load(handle)
    for threshold in (0.01, 0.005, 0.02):  # first value is the registered rule, the others are diagnostics
        print(f"{threshold:.1%}: {describe(trades(data, threshold))}")
