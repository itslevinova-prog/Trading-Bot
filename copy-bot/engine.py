"""Signal tracking and simulated accounts. No exchange orders are generated."""

from collections import defaultdict

from market import DAY, HL_PREFIX

CHECK_SECONDS = 300
MAX_CHECK_GAP = 600
START_BALANCE = 10_000
FEE = 0.001  # Binance spot, per side
HYPERLIQUID_FEE = 0.00045  # Hyperliquid native perps, taker, base tier
HIP3_FEE = 0.0009  # HIP-3 markets (stocks, indices, commodities): about twice the native rate
# Marks a state whose trader snapshots cover every Hyperliquid perp dex.
MARKETS = "alle"
PROFILES = {"vorsichtig": 0.005, "normal": 0.01, "aggressiv": 0.02}
# Traders needed to enter. a/c: copy a single new position. b/d: majority, at
# least three selected traders currently hold the same coin and direction.
VARIANTS = {"a": 1, "b": 3, "c": 1, "d": 3}
CONSENSUS = 3
CONSENSUS_VARIANTS = {"b", "d"}
# Stop distance in hourly ATRs. c/d give positions room to follow the trader;
# the risk per trade stays the same, so their positions are smaller.
STOP_ATR = {"a": 3, "b": 3, "c": 6, "d": 6}
# Exit once fewer than this many of the copied traders still hold the position.
# d stays in until all of its traders are out.
EXIT_BELOW = {"a": 1, "b": 3, "c": 1, "d": 1}
# a and c copy only crypto: on HIP-3 markets (stocks, indices, ...) single traders
# mostly jumped in and out within the hour, which lost money after fees.
CRYPTO_ONLY = {"a", "c"}
COOLDOWN = DAY  # after an exit, b and d wait a day before re-entering the same position
BTC = "BTCUSDT"
MAX_PRICE_DIFFERENCE = 0.05


def fee_rate(symbol):
    if not symbol.startswith(HL_PREFIX):
        return FEE
    return HIP3_FEE if ":" in symbol[len(HL_PREFIX):] else HYPERLIQUID_FEE


def new_account(now=None, btc=None):
    account = {"balance": START_BALANCE, "open": {}}
    if now is not None:  # added later: compare with Bitcoin from its own start
        account["since"] = now
        account["btc_start"] = btc
    return account


def ensure_accounts(state, now, prices):
    """Add accounts of new variants to an existing state without touching the others."""
    for variant in VARIANTS:
        for profile in PROFILES:
            account_id = f"{variant}/{profile}"
            if account_id not in state["accounts"]:
                state["accounts"][account_id] = new_account(now, prices.get(BTC))


def new_state():
    return {
        "version": 1,
        "markets": MARKETS,
        "last_check": None,
        "selection_day": None,
        "selection_progress": None,
        "traders": [],
        "snapshots": {},
        "pending": {},
        "marks": {},
        "btc_start": None,
        "accounts": {
            f"{variant}/{profile}": new_account()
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


def consensus(state, now, positions, pairs):
    """Positions held right now by at least CONSENSUS selected traders."""
    group = defaultdict(list)
    for trader in state["traders"]:
        wallet = trader["wallet"]
        for coin, side in positions.get(wallet, {}).items():
            if coin in pairs:
                group[coin, side].append(wallet)
    coins = [coin for (coin, _), wallets in group.items() if len(wallets) >= CONSENSUS]
    return {
        f"{coin}:{side}": {
            "coin": coin, "side": side, "wallets": sorted(wallets),
            "detected_at": now, "symbol": pairs[coin],
        }
        for (coin, side), wallets in sorted(group.items())
        # Skip coins where the majority is split between long and short.
        if len(wallets) >= CONSENSUS and coins.count(coin) == 1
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
            elif len(trade["remaining"]) < trade["required"]:
                reason = "sources"
            else:
                continue
            fee = price * trade["quantity"] * fee_rate(trade["symbol"])
            gross = profit(trade, price)
            account["balance"] += gross - fee
            trade["exit"] = {
                "at": now, "price": price, "reason": reason, "fee": fee,
                "gross": gross, "net": gross - fee - trade["entry_fee"],
            }
            state["closed"].append(account["open"].pop(key))
            if trade["account"].split("/")[0] in CONSENSUS_VARIANTS:
                account.setdefault("cooldown", {})[key] = now + COOLDOWN


def open_trade(account, account_id, signal, now, prices, atr, mid):
    variant, profile = account_id.split("/")
    key = f"{signal['coin']}:{signal['side']}"
    if key in account["open"] or any(
        trade["symbol"] not in prices for trade in account["open"].values()
    ):
        return
    price = prices[signal["symbol"]]
    rate = fee_rate(signal["symbol"])
    distance = STOP_ATR[variant] * atr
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
    per_unit_risk = distance + rate * (price + stop)
    quantity = min(account_equity * PROFILES[profile] / per_unit_risk, free / (price * (1 + rate)))
    entry_fee = quantity * price * rate
    account["balance"] -= entry_fee
    account["open"][key] = {
        **signal, "account": account_id, "required": EXIT_BELOW[variant],
        "remaining": list(signal["wallets"]), "entered_at": now, "entry": price,
        "mid": mid, "atr": atr, "stop": stop, "quantity": quantity, "entry_fee": entry_fee,
        "risk": quantity * per_unit_risk,
    }


def usable(signal, prices, mids, atrs):
    price, mid, atr = prices.get(signal["symbol"]), mids.get(signal["coin"]), atrs.get(signal["symbol"])
    return bool(price and mid and atr) and abs(mid - price) <= price * MAX_PRICE_DIFFERENCE


def check(state, now, positions, prices, pairs, mids, atrs):
    """Process current observations, then save new signals for the next check."""
    ensure_accounts(state, now, prices)
    settle_exits(state, now, positions, prices)
    for signal in consensus(state, now, positions, pairs).values():
        if not usable(signal, prices, mids, atrs):
            continue
        key = f"{signal['coin']}:{signal['side']}"
        for account_id, account in state["accounts"].items():
            if account_id.split("/")[0] not in CONSENSUS_VARIANTS:
                continue
            cooldown = account.setdefault("cooldown", {})
            if cooldown.get(key, 0) > now:
                continue
            cooldown.pop(key, None)
            open_trade(account, account_id, signal, now, prices, atrs[signal["symbol"]], mids[signal["coin"]])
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
            if variant in CRYPTO_ONLY and ":" in coin:
                continue
            if variant not in CONSENSUS_VARIANTS and len(still_open) >= VARIANTS[variant]:
                open_trade(account, account_id, {**signal, "wallets": still_open}, now, prices, atr, mid)

    if state.get("markets") == MARKETS:
        state["pending"] = new_signals(state, now, positions, pairs)
    else:
        # First check with all markets: positions on newly watched markets are
        # the starting point, not new entries.
        state["pending"] = {}
        state["markets"] = MARKETS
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
