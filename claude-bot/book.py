"""Paper account of the daily Claude bot. Weights are shares of the account, negative = bet on falling prices."""

START = 25_000.0
COST = {"BTC": 0.0010, "ETH": 0.0010, "SOL": 0.0010, "QQQ": 0.0005, "GLD": 0.0005}
CARRY = 0.05                # yearly cost of crypto positions and of any short position
MAX_ONE, MAX_ALL = 0.5, 1.0
YEAR = 365 * 86_400


def new_account():
    return {"cash": START, "units": {}, "mark": {}, "paid_until": None, "costs": 0.0, "trades": []}


def equity(account):
    return account["cash"] + sum(n * account["mark"][a] for a, n in account["units"].items())


def carry(account, now):
    since = account["paid_until"]
    if since is not None and now > since:
        base = sum(abs(n) * account["mark"][a] for a, n in account["units"].items() if n < 0 or a in ("BTC", "ETH", "SOL"))
        fee = base * CARRY * (now - since) / YEAR
        account["cash"] -= fee
        account["costs"] += fee
    account["paid_until"] = now


def check(weights):
    """Return clean weights or raise ValueError; nothing is silently corrected."""
    if not isinstance(weights, dict) or set(weights) - set(COST):
        raise ValueError("unknown asset")
    clean = {a: weights.get(a, 0.0) for a in COST}
    if any(isinstance(w, bool) or not isinstance(w, (int, float)) or w != w or abs(w) > MAX_ONE + 1e-9 for w in clean.values()):
        raise ValueError("weight outside the limit")
    if sum(abs(w) for w in clean.values()) > MAX_ALL + 1e-9:
        raise ValueError("more than the whole account")
    return {a: float(w) for a, w in clean.items()}


def trade(account, now, prices, weights, reason, decision):
    """Move every asset that has a price to its target. Changes below 1 % of the account are skipped."""
    total, done = equity(account), []
    for asset, weight in weights.items():
        if asset not in prices:
            continue
        price, before = prices[asset], account["units"].get(asset, 0.0)
        delta = weight * total / price - before
        if abs(delta) * price < 0.01 * total and not (weight == 0 and before):
            continue
        if not delta:
            continue
        fee = abs(delta) * price * COST[asset]
        account["cash"] -= delta * price + fee
        account["costs"] += fee
        account["mark"][asset] = price
        account["units"][asset] = before + delta
        if weight == 0:
            del account["units"][asset]
        done.append({"ts": now, "asset": asset, "usd": delta * price, "price": price, "to": weight, "why": reason, "decision": decision})
    account["trades"] += done
    return done
