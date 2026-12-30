"""Paper account of the trend bot: two halves in one account, no real orders."""

START = 25_000.0
SHARE = {"BTC": 0.5, "QQQ": 0.5}
COST = {"BTC": 0.0010, "QQQ": 0.0005}   # fee plus slippage per side
CARRY = 0.05                            # yearly cost of any Bitcoin position and of a Nasdaq position above its half
YEAR = 365 * 86_400


def new_account():
    return {"cash": START, "units": {"BTC": 0.0, "QQQ": 0.0}, "mark": {"BTC": None, "QQQ": None}, "weight": {"BTC": 0.0, "QQQ": 0.0},
            "paid_until": {"BTC": None, "QQQ": None}, "result": {"BTC": 0.0, "QQQ": 0.0}, "costs": 0.0, "trades": []}


def value(account, asset):
    return account["units"][asset] * (account["mark"][asset] or 0.0)


def equity(account):
    return account["cash"] + value(account, "BTC") + value(account, "QQQ")


def mark(account, asset, price):
    old = account["mark"][asset]
    if old:
        account["result"][asset] += account["units"][asset] * (price - old)
    account["mark"][asset] = price


def charge(account, asset, amount):
    account["cash"] -= amount
    account["result"][asset] -= amount
    account["costs"] += amount


def carry(account, asset, ts):
    """Conservative financing: Bitcoin pays in both directions, the Nasdaq only for the part above its half."""
    since = account["paid_until"][asset]
    if since is not None and ts > since:
        size = abs(value(account, asset))
        if asset == "QQQ":
            size = max(0.0, size - SHARE[asset] * equity(account))
        charge(account, asset, size * CARRY * (ts - since) / YEAR)
    account["paid_until"][asset] = max(ts, since or ts)


def dividend(account, asset, share_of_price):
    amount = value(account, asset) * share_of_price
    account["cash"] += amount
    account["result"][asset] += amount


def rebalance(account, asset, ts, price, weight, reason):
    """Trade only when the target weight changed; the size follows the account value at that moment."""
    carry(account, asset, ts)
    mark(account, asset, price)
    before = account["weight"][asset]
    if abs(weight - before) < 1e-9:
        return False
    wanted = weight * SHARE[asset] * equity(account) / price
    delta = wanted - account["units"][asset]
    account["cash"] -= delta * price
    account["units"][asset] = wanted
    charge(account, asset, abs(delta) * price * COST[asset])
    account["weight"][asset] = weight
    account["trades"].append({"ts": ts, "asset": asset, "from": before, "to": weight, "price": price, "usd": delta * price, "equity": equity(account), "why": reason})
    return True
