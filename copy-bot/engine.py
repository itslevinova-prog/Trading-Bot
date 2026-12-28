"""Signal tracking and simulated accounts. No exchange orders are generated."""

from collections import defaultdict
import math

from market import DAY, HL_PREFIX

CHECK_SECONDS = 300
MAX_CHECK_GAP = 600
START_BALANCE = 10_000
FEE = 0.001  # Binance spot, per side
HYPERLIQUID_FEE = 0.00045  # Hyperliquid native perps, taker, base tier
HIP3_FEE = 0.0009  # HIP-3 markets (stocks, indices, commodities): about twice the native rate
# Marks a state whose trader snapshots cover every Hyperliquid perp dex.
MARKETS = "alle"
# a-d size by risk up to the stop (share of the account lost if the stop is hit).
RISK_PROFILES = {"vorsichtig": 0.005, "normal": 0.01, "aggressiv": 0.02}
PROFILES = RISK_PROFILES
# e/f size by a fixed stake: share of the account put into the position.
STAKE_PROFILES = {"3-prozent": 0.03, "5-prozent": 0.05}
# Traders needed to enter. a/c: copy a single new position. b/d/e/f: majority, at
# least three selected traders currently hold the same coin and direction.
VARIANTS = {"a": 1, "b": 3, "c": 1, "d": 3, "e": 3, "f": 3, "d2": 3}
VARIANT_PROFILES = {
    "a": RISK_PROFILES, "b": RISK_PROFILES, "c": RISK_PROFILES, "d": RISK_PROFILES,
    "e": STAKE_PROFILES, "f": STAKE_PROFILES, "d2": RISK_PROFILES,
}
CONSENSUS = 3
CONSENSUS_VARIANTS = {"b", "d", "e", "f", "d2"}
# f leaves by the rule that did best in the exit lab (copy-bot/EXIT_LAB.md on copy-bot-lab).
# Chosen 16.12.2026: best majority-entry rule that was positive overall and in both halves
# (15 entries, account +0,31 % at 5 % stake, halves +0,11 % / +0,20 %). Same exit as d; f sizes by stake.
F_RULE = "Trader + Stop 6× ATR + max. 3 Tage"
F_EXIT = {"trader": "alle", "stop": 6, "hold": 3 * DAY}
# d2 = d, but leaves as soon as half of the copied traders are out (owner's idea, 17.12.2026).
# Exit lab 17.12.2026 (20 majority entries): all rules negative; d's rule -0,68 %, this one -1,19 %.
# Runs anyway as a live comparison to d; same entry and sizing as d.
D2_RULE = "Hälfte draussen + Stop 6× ATR + max. 3 Tage"
D2_EXIT = {"trader": 0.5, "stop": 6, "hold": 3 * DAY}
# Stop distance in hourly ATRs. c/d give positions room to follow the trader;
# the risk per trade stays the same, so their positions are smaller. e has no stop.
STOP_ATR = {"a": 3, "b": 3, "c": 6, "d": 6, "e": None, "f": F_EXIT.get("stop"), "d2": D2_EXIT.get("stop")}
TARGET_ATR = {"f": F_EXIT.get("target"), "d2": D2_EXIT.get("target")}
TRAIL_ATR = {"f": F_EXIT.get("trail"), "d2": D2_EXIT.get("trail")}
# Longest holding time; None = no limit.
MAX_HOLD = {"a": 3 * DAY, "b": 3 * DAY, "c": 3 * DAY, "d": 3 * DAY, "e": None, "f": F_EXIT.get("hold"),
            "d2": D2_EXIT.get("hold")}
# Exit once fewer than this many of the copied traders still hold the position.
# d, e and f stay in until all of their traders are out; 0 = ignore the traders.
EXIT_BELOW = {"a": 1, "b": 3, "c": 1, "d": 1, "e": 1, "f": 1 if F_EXIT.get("trader") else 0, "d2": 1}
# Leave once at least this share of the copied traders is out (overrides EXIT_BELOW).
EXIT_SHARE = {"d2": D2_EXIT["trader"]} if isinstance(D2_EXIT.get("trader"), float) else {}


def required_holders(variant, wallets):
    """Fewest copied traders that must still hold the position to stay in."""
    share = EXIT_SHARE.get(variant)
    if share is None:
        return EXIT_BELOW[variant]
    out_needed = max(1, math.ceil(share * len(wallets) - 1e-9))
    return len(wallets) - out_needed + 1
# a and c copy only crypto: on HIP-3 markets (stocks, indices, ...) single traders
# mostly jumped in and out within the hour, which lost money after fees.
CRYPTO_ONLY = {"a", "c"}
# a, b and c lost money (mostly through their own stops): no new trades, open ones run out.
# d2 (22.12.2026): same entries as d, but its earlier exit did worse in the exit lab (-1,19 % against -0,68 %).
# f, d/vorsichtig and d/normal (28.12.2026, owner's wish): negative after 7 and 17 trades.
# Entries are whole variants or single accounts.
RETIRED = {"a", "b", "c", "d2", "f", "d/vorsichtig", "d/normal"}
RETIRED_SINCE = "16.12.2026, d2 seit 22.12.2026, f sowie d vorsichtig und normal seit 28.12.2026"
COOLDOWN = DAY  # after an exit, majority variants wait a day before re-entering the same position
BTC = "BTCUSDT"
MAX_PRICE_DIFFERENCE = 0.05


def is_retired(account_id):
    return account_id in RETIRED or account_id.split("/")[0] in RETIRED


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
        for profile in VARIANT_PROFILES[variant]:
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
            for profile in VARIANT_PROFILES[variant]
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
            variant = trade["account"].split("/")[0]
            sign = 1 if side == "long" else -1
            stop, target = trade.get("stop"), trade.get("target")
            hold = MAX_HOLD.get(variant, 3 * DAY)
            if stop is not None and sign * (price - stop) <= 0:
                reason = "trail" if trade.get("trailed") else "stop"
            elif target is not None and sign * (price - target) >= 0:
                reason = "target"
            elif hold is not None and now - trade["entered_at"] >= hold:
                reason = "time"
            elif len(trade["remaining"]) < trade["required"]:
                reason = "sources"
            else:
                trail = trade.get("trail_atr")
                if trail:
                    best = trade.get("best", trade["entry"])
                    best = max(best, price) if sign > 0 else min(best, price)
                    trade["best"] = best
                    level = best - sign * trail * trade["atr"]
                    if stop is None or sign * (level - stop) > 0:
                        trade["stop"] = level
                        trade["trailed"] = True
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
    sign = 1 if signal["side"] == "long" else -1
    stop_atr, trail_atr = STOP_ATR.get(variant), TRAIL_ATR.get(variant)
    stop = price - sign * stop_atr * atr if stop_atr else None
    if stop is None and trail_atr:
        stop = price - sign * trail_atr * atr
    if stop is not None and stop <= 0:
        return
    target_atr = TARGET_ATR.get(variant)
    target = price + sign * target_atr * atr if target_atr else None
    if target is not None and target <= 0:
        return
    account_equity = equity(account, prices)
    reserved = sum(
        max(trade["entry"], prices[trade["symbol"]]) * trade["quantity"]
        for trade in account["open"].values()
    )
    free = min(account["balance"], account_equity) - reserved
    if free <= 0:
        return
    per_unit_risk = None if stop is None else abs(price - stop) + rate * (price + stop)
    stakes = VARIANT_PROFILES[variant]
    if stakes is STAKE_PROFILES:
        quantity = min(account_equity * stakes[profile] / price, free / (price * (1 + rate)))
    else:
        quantity = min(account_equity * stakes[profile] / per_unit_risk, free / (price * (1 + rate)))
    entry_fee = quantity * price * rate
    account["balance"] -= entry_fee
    trade = {
        **signal, "account": account_id, "required": required_holders(variant, signal["wallets"]),
        "remaining": list(signal["wallets"]), "entered_at": now, "entry": price,
        "mid": mid, "atr": atr, "stop": stop, "quantity": quantity, "entry_fee": entry_fee,
        "risk": None if per_unit_risk is None else quantity * per_unit_risk,
    }
    if stakes is STAKE_PROFILES:
        trade["stake"] = stakes[profile]
    if target is not None:
        trade["target"] = target
    if trail_atr:
        trade["trail_atr"] = trail_atr
    account["open"][key] = trade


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
            variant = account_id.split("/")[0]
            if variant not in CONSENSUS_VARIANTS or is_retired(account_id):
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
            if is_retired(account_id) or (variant in CRYPTO_ONLY and ":" in coin):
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
