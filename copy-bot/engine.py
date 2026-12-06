"""Signal tracking and simulated accounts. No exchange orders are generated."""

from collections import defaultdict

from market import DAY

CHECK_SECONDS = 300
MAX_CHECK_GAP = 600
START_BALANCE = 10_000
FEE = 0.001
PROFILES = {"vorsichtig": 0.005, "normal": 0.01, "aggressiv": 0.02}
VARIANTS = {"a": 1, "b": 3}
BTC = "BTCUSDT"
MAX_PRICE_DIFFERENCE = 0.05


def new_state():
    return {
        "version": 1,
        "last_check": None,
        "selection_day": None,
        "selection_progress": None,
        "traders": [],
        "snapshots": {},
        "pending": {},
        "marks": {},
        "btc_start": None,
        "accounts": {
            f"{variant}/{profile}": {"balance": START_BALANCE, "open": {}}
            for variant in VARIANTS
            for profile in PROFILES
        },
        "closed": [],
    }


def tracked_wallets(state):
    wallets = {trader["wallet"] for trader in state["traders"]}
    for pending in state["pending"].values():
        wallets.update(pending["wallets"])
    for account in state["accounts"].values():
        for trade in account["open"].values():
            wallets.update(trade["remaining"])
    return wallets


def new_signals(state, now, positions, pairs):
    group = defaultdict(list)
    if state["last_check"] is None or now - state["last_check"] > MAX_CHECK_GAP:
        return {}
    for trader in state["traders"]:
        wallet = trader["wallet"]
        previous = state["snapshots"].get(wallet)
        current = positions.get(wallet)
        if previous is None or current is None:
            continue
        for coin, side in current.items():
            if coin in pairs and previous.get(coin) != side:
                group[coin, side].append(wallet)
    return {
        f"{coin}:{side}": {
            "coin": coin, "side": side, "wallets": sorted(wallets),
            "detected_at": now, "symbol": pairs[coin],
        }
        for (coin, side), wallets in sorted(group.items())
    }


def profit(trade, price):
    direction = 1 if trade["side"] == "long" else -1
    return direction * (price - trade["entry"]) * trade["quantity"]


def equity(account, prices):
    return account["balance"] + sum(
        profit(trade, prices[trade["symbol"]])
        for trade in account["open"].values()
    )


def settle_exits(state, now, positions, prices):
    for account in state["accounts"].values():
        for key, trade in list(account["open"].items()):
            coin, side = trade["coin"], trade["side"]
            trade["remaining"] = [
                wallet for wallet in trade["remaining"]
                if wallet not in positions or positions[wallet].get(coin) == side
            ]
            price = prices.get(trade["symbol"])
            if price is None:
                continue
            stopped = price <= trade["stop"] if side == "long" else price >= trade["stop"]
            if stopped:
                reason = "stop"
            elif now - trade["entered_at"] >= 3 * DAY:
                reason = "time"
            elif not trade["remaining"]:
                reason = "sources"
            else:
                continue
            fee = price * trade["quantity"] * FEE
            gross = profit(trade, price)
            account["balance"] += gross - fee
            trade["exit"] = {
                "at": now, "price": price, "reason": reason, "fee": fee,
                "gross": gross, "net": gross - fee - trade["entry_fee"],
            }
            state["closed"].append(account["open"].pop(key))


def open_trade(account, account_id, signal, now, prices, atr, mid):
    variant, profile = account_id.split("/")
    key = f"{signal['coin']}:{signal['side']}"
    if key in account["open"] or any(
        trade["symbol"] not in prices for trade in account["open"].values()
    ):
        return
    price = prices[signal["symbol"]]
    distance = 3 * atr
    stop = price - distance if signal["side"] == "long" else price + distance
    if stop <= 0:
        return
    account_equity = equity(account, prices)
    reserved = sum(
        max(trade["entry"], prices[trade["symbol"]]) * trade["quantity"]
        for trade in account["open"].values()
    )
    free = min(account["balance"], account_equity) - reserved
    if free <= 0:
        return
    per_unit_risk = distance + FEE * (price + stop)
    quantity = min(account_equity * PROFILES[profile] / per_unit_risk, free / (price * (1 + FEE)))
    entry_fee = quantity * price * FEE
    account["balance"] -= entry_fee
    account["open"][key] = {
        **signal, "account": account_id, "required": VARIANTS[variant],
        "remaining": list(signal["wallets"]), "entered_at": now, "entry": price,
        "mid": mid, "atr": atr, "stop": stop, "quantity": quantity, "entry_fee": entry_fee,
        "risk": quantity * per_unit_risk,
    }


def check(state, now, positions, prices, pairs, mids, atrs):
    """Process current observations, then save new signals for the next check."""
    settle_exits(state, now, positions, prices)
    for signal in state["pending"].values():
        coin, symbol, side = signal["coin"], signal["symbol"], signal["side"]
        if now - signal["detected_at"] > MAX_CHECK_GAP or pairs.get(coin) != symbol:
            continue
        price, mid, atr = prices.get(symbol), mids.get(coin), atrs.get(symbol)
        if not price or not mid or not atr or abs(mid - price) > price * MAX_PRICE_DIFFERENCE:
            continue
        still_open = [
            wallet for wallet in signal["wallets"] if positions.get(wallet, {}).get(coin) == side
        ]
        for account_id, account in state["accounts"].items():
            variant, _ = account_id.split("/")
            if len(still_open) >= VARIANTS[variant]:
                open_trade(account, account_id, {**signal, "wallets": still_open}, now, prices, atr, mid)

    state["pending"] = new_signals(state, now, positions, pairs)
    state["snapshots"] = {
        trader["wallet"]: positions[trader["wallet"]]
        for trader in state["traders"]
        if trader["wallet"] in positions
    }
    state["last_check"] = now
    if state["btc_start"] is None and BTC in prices:
        state["btc_start"] = prices[BTC]
    relevant = {BTC, *(
        trade["symbol"]
        for account in state["accounts"].values()
        for trade in account["open"].values()
    )}
    state["marks"] = {
        symbol: [prices[symbol], now] if symbol in prices else state["marks"][symbol]
        for symbol in sorted(relevant)
        if symbol in prices or symbol in state["marks"]
    }
