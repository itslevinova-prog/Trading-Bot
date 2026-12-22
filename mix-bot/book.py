"""Paper accounts of the mix bot (H-048): positions, costs and profit. Pure logic, no network access."""

from panic import weight

START_BALANCE = 25_000.0
# Multiples of the account: US dips (all four ETFs unless `etfs` is given), US nights, Claude rule (H-047),
# crypto dips (`coins`), panic buying of coins (`panic`, all positions together) and the share of capital in the funding harvest.
ACCOUNTS = {
    "treffer": {"dips": 3.0, "night": 0.0, "claude": 0.0, "funding": 0.7},
    "geld": {"dips": 3.0, "night": 2.0, "claude": 3.0, "funding": 0.2},
    "nasdaq": {"dips": 3.0, "night": 0.0, "claude": 0.0, "funding": 0.0, "etfs": ["QQQ"]},
    "krypto": {"dips": 0.0, "night": 0.0, "claude": 0.0, "funding": 0.6, "coins": 1.0},
    "tag": {"dips": 0.0, "night": 0.0, "claude": 3.0, "funding": 0.0, "panic": 2.0},
}
COIN_COST = 0.0008       # per side: taker fee and slippage of the most traded perpetuals
COIN_PLACES = 30
PANIC_HALF = 0.025       # of the account per half position of normal size (panic.weight)
PANIC_COST = 0.00125     # per side: taker fee and the wide spread during a crash
ETF_COST = 0.00015       # per side: spread and slippage
FINANCING = 0.05         # per year on every US position held over night
FUTURE_FEE = 0.00003     # per round trip on the Claude rule, slippage is already in its prices
FUNDING_COST = 0.0025    # per side for spot and perpetual together: fees and slippage
FUNDING_PLACES = 10
FUNDING_NOTIONAL = 0.75  # 1 USD of capital carries 0.75 USD: spot is paid in full, the short needs a third as margin


def new_account(name, since=None):
    return {"weights": ACCOUNTS[name], "since": since, "balance": START_BALANCE, "dips": {}, "night": {}, "coins": {}, "panic": {}, "funding": {}, "closed": [], "curve": []}


def equity(account, prices=None):
    """Balance plus open profit at the last known prices."""
    total = account["balance"]
    for block in ("dips", "coins"):
        for symbol, p in account[block].items():
            total += p["units"] * (prices or {}).get(symbol, p["mark"]) - p["cost"]
    for p in account.get("panic", {}).values():
        total += p["size"] * (p["mark"] / p["entry"] - 1)
    for p in account["funding"].values():
        total += p["units"] * ((p["spot_mark"] - p["spot"]) - (p["perp_mark"] - p["perp"]))
    return total


def close_trade(account, block, symbol, position, ts, pnl, size, **more):
    account["closed"].append({"block": block, "symbol": symbol, "entry_ts": position["ts"], "exit_ts": ts, "pnl": pnl,
                              "pct": pnl / size if size else 0.0, "size": size, "reason": position["reason"], **more})


def trade_dips(account, ts, prices, shares, reasons):
    """US dips: only the ETFs of this account."""
    chosen = account["weights"].get("etfs") or list(shares)
    shares = {s: v for s, v in shares.items() if s in chosen}
    if shares:
        move(account, "dips", account["weights"]["dips"] / len(shares), ETF_COST, ts, prices, shares, reasons)


def trade_coins(account, ts, prices, shares, reasons):
    move(account, "coins", account["weights"].get("coins", 0.0) / COIN_PLACES, COIN_COST, ts, prices, shares, reasons)


def move(account, block, weight, cost, ts, prices, shares, reasons):
    """Move every market to its share of the full size. Sizes only change when the votes change."""
    base = equity(account, prices)
    for symbol, share in shares.items():
        price, p = prices[symbol], account[block].get(symbol)
        before = p["share"] if p else 0.0
        if p:
            p["mark"] = price
        if abs(share - before) < 1e-9 or not weight:
            continue
        full = base * weight
        if share > before:
            amount = full * (share - before)
            fee = amount * cost
            if not p:
                p = account[block][symbol] = {"ts": ts, "units": 0.0, "cost": 0.0, "share": 0.0, "mark": price, "pnl": 0.0, "peak": 0.0, "reason": reasons[symbol]}
            p["units"] += amount / price
            p["cost"] += amount
            p["peak"] = max(p["peak"], p["cost"])
            gain = -fee
        else:
            part = 1 - share / before
            sold, paid = p["units"] * part, p["cost"] * part
            gain = sold * price - paid - sold * price * cost
            p["units"] -= sold
            p["cost"] -= paid
        account["balance"] += gain
        p["pnl"] += gain
        p["share"] = share
        if share < 1e-9:
            close_trade(account, block, symbol, p, ts, p["pnl"], p["peak"], exit=price)
            del account[block][symbol]


def trade_panic(account, events):
    """Panic buying: `events` from panic.all_events. A full account skips the entry, its exit then finds nothing."""
    limit = account["weights"].get("panic", 0.0)
    if not limit:
        return
    for ts, entry, key, price, *more in events:
        if entry:
            base = equity(account)
            goal, fall, many = more
            size = base * PANIC_HALF * weight(fall, many)
            if sum(p["size"] for p in account["panic"].values()) + size > base * limit * (1 + 1e-9):
                continue
            account["balance"] -= size * PANIC_COST
            account["panic"][key] = {"ts": ts, "entry": price, "mark": price, "goal": goal, "size": size,
                                     "reason": f"Panik-Verkauf: {fall:.1%} Absturz in 4 Stunden, über viermal so viel wie üblich, {many} Coins gleichzeitig. Ziel {goal:.6g}, spätestens nach 12 Stunden raus."}
        elif key in account["panic"]:
            p = account["panic"].pop(key)
            gain = p["size"] * (price / p["entry"] - 1) - p["size"] * PANIC_COST
            account["balance"] += gain
            close_trade(account, "panic", key.split("|")[0], p, ts, gain - p["size"] * PANIC_COST, p["size"], entry=p["entry"], exit=price, exit_reason=more[0])


def mark_panic(account, prices):
    for key, p in account["panic"].items():
        p["mark"] = prices.get(key.split("|")[0], p["mark"])


def pay_financing(account, nights):
    """Interest on US positions for the calendar days until the next session."""
    for block in ("dips", "night"):
        for p in account[block].values():
            fee = p["units"] * p["mark"] * FINANCING * nights / 365
            account["balance"] -= fee
            p["pnl"] -= fee


def pay_coin_funding(account, rates):
    """Longs pay the funding of their perpetuals (or receive it when it is negative)."""
    for coin, p in account["coins"].items():
        fee = rates.get(coin, 0.0) * p["units"] * p["mark"]
        account["balance"] -= fee
        p["pnl"] -= fee


def pay_dividends(account, yields):
    """Dividends of ETFs that went ex over night (prices are not adjusted for them)."""
    for block in ("dips", "night"):
        for symbol, p in account[block].items():
            gain = p["units"] * p["mark"] * yields.get(symbol, 0.0)
            account["balance"] += gain
            p["pnl"] += gain


def open_night(account, ts, prices, shares, reasons):
    base = equity(account, prices)
    for symbol, share in shares.items():
        amount = base * account["weights"]["night"] / len(shares) * share
        if amount > 0:
            fee = amount * ETF_COST
            account["balance"] -= fee
            account["night"][symbol] = {"ts": ts, "units": amount / prices[symbol], "mark": prices[symbol], "size": amount, "pnl": -fee, "reason": reasons[symbol]}


def close_night(account, ts, prices):
    for symbol in [s for s in account["night"] if s in prices]:
        p = account["night"].pop(symbol)
        gain = p["units"] * (prices[symbol] - p["mark"]) - p["units"] * prices[symbol] * ETF_COST
        account["balance"] += gain
        close_trade(account, "night", symbol, p, ts, p["pnl"] + gain, p["size"], entry=p["mark"], exit=prices[symbol])


def add_claude(account, trades):
    """Take over the finished trades of the Claude rule with the size of this account."""
    for t in trades:
        size = equity(account) * account["weights"]["claude"]
        if size <= 0:
            continue
        sign = 1 if t["side"] == "long" else -1
        pnl = size * (sign * (t["exit"] / t["entry"] - 1) - FUTURE_FEE)
        account["balance"] += pnl
        close_trade(account, "claude", "NQ", {"ts": t["entry_ts"], "reason": t["reason"]}, t["exit_ts"], pnl, size,
                    side=t["side"], entry=t["entry"], exit=t["exit"])


def mark_funding(account, quotes, rates):
    """New prices and the funding received since the last run. `rates`: sum of hourly rates per coin."""
    for coin, p in account["funding"].items():
        paid = rates.get(coin, 0.0) * p["units"] * p["perp_mark"]
        account["balance"] += paid
        p["received"] += paid
        if coin in quotes:
            p["spot_mark"], p["perp_mark"] = quotes[coin]


def trade_funding(account, ts, wanted, leave, quotes):
    """`leave`: coin -> why; `wanted`: ordered (coin, reason) list for free places."""
    for coin in [c for c in account["funding"] if c in leave]:
        p = account["funding"].pop(coin)
        size = p["units"] * p["spot"]
        gain = p["units"] * ((p["spot_mark"] - p["spot"]) - (p["perp_mark"] - p["perp"])) - size * FUNDING_COST * (1 if coin in quotes else 3)
        account["balance"] += gain
        close_trade(account, "funding", coin, p, ts, gain + p["received"] - p["fee"], size, received=p["received"], exit_reason=leave[coin])
    notional = equity(account) * account["weights"]["funding"] * FUNDING_NOTIONAL / FUNDING_PLACES
    for coin, reason in wanted:
        if len(account["funding"]) >= FUNDING_PLACES or notional <= 0:
            break
        if coin in account["funding"] or coin in leave or coin not in quotes:
            continue
        spot, perp = quotes[coin]
        fee = notional * FUNDING_COST
        account["balance"] -= fee
        account["funding"][coin] = {"ts": ts, "units": notional / spot, "spot": spot, "perp": perp, "spot_mark": spot, "perp_mark": perp, "received": 0.0, "fee": fee, "reason": reason}
