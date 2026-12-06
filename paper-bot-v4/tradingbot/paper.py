"""Paper-Trading mit mehreren Paaren: gemeinsame Kasse, Orders zu Bid/Ask, Binance-Ordergrößen,
sauberes Beenden. Nutzt dieselbe Account-Klasse wie der Backtest."""
import csv
import json
import logging
import os
import shutil
import signal
import threading
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import NamedTuple

import ccxt

from .config import Config, tf_seconds
from .data import drop_unclosed, make_exchange, rows_to_df
from .indicators import add_indicators, warmup
from .portfolio import TRADE_FIELDS, Account, Rules, check_daily_limit

log = logging.getLogger("bot")
CANDLE_GRACE_S = 3        # Sekunden Wartezeit nach Kerzenschluss
ALERT_AFTER_FAILS = 5     # so viele Fehler in Folge -> Benachrichtigung


class Tick(NamedTuple):
    bid: float
    ask: float
    last: float


# --------------------------------------------------------------------------
# Benachrichtigung, State, Trade-Log
# --------------------------------------------------------------------------
def notify(msg: str):
    log.info(msg)
    tok, chat = os.getenv("TELEGRAM_TOKEN"), os.getenv("TELEGRAM_CHAT_ID")
    if not (tok and chat):
        return
    try:
        data = urllib.parse.urlencode({"chat_id": chat, "text": "[PAPER] " + msg}).encode()
        urllib.request.urlopen(f"https://api.telegram.org/bot{tok}/sendMessage", data=data, timeout=10)
    except Exception as e:  # Benachrichtigung darf den Bot nie stoppen
        log.warning("Telegram fehlgeschlagen: %s", e)


def load_state(cfg: Config):
    acct = Account(cfg, on_event=notify)
    state = {"last_candle": {}, "day": {}, "report_day": None}
    for path in (cfg.state_file, cfg.state_file + ".bak"):
        if not os.path.exists(path):
            continue
        try:
            with open(path) as f:
                saved = json.load(f)
            acct.load_dict(saved["portfolio"], legacy_symbol=cfg.symbol_list[0])
            state.update(saved["state"])
            log.info("State geladen (%s): Cash %.2f, Positionen %s", path, acct.cash, list(acct.positions))
            break
        except (json.JSONDecodeError, KeyError, TypeError, OSError) as e:
            log.error("State-Datei %s unlesbar: %s", path, e)
    else:
        if os.path.exists(cfg.state_file):
            raise RuntimeError(f"{cfg.state_file} ist defekt und es gibt kein lesbares Backup. "
                               "Bitte manuell prüfen - der Bot setzt das Konto nicht automatisch zurück.")
    lc = state.get("last_candle")
    if not isinstance(lc, dict):                       # Format aus Version 2/3 (ein Symbol)
        state["last_candle"] = {cfg.symbol_list[0]: lc} if lc else {}
    return acct, state


def save_state(acct: Account, state: dict, cfg: Config):
    tmp = cfg.state_file + ".tmp"
    with open(tmp, "w") as f:
        json.dump({"portfolio": acct.to_dict(), "state": state}, f, indent=2)
    if os.path.exists(cfg.state_file):
        shutil.copy2(cfg.state_file, cfg.state_file + ".bak")
    os.replace(tmp, cfg.state_file)


def log_trade(trade: dict, cfg: Config):
    path, header = cfg.trades_file, ",".join(TRADE_FIELDS)
    if os.path.exists(path):
        with open(path) as f:
            if f.readline().strip() != header:  # altes Format -> nicht vermischen
                os.replace(path, path + ".old")
    new = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=TRADE_FIELDS, extrasaction="ignore")
        if new:
            w.writeheader()
        w.writerow(trade)


def apply_market_rules(acct: Account, ex, cfg: Config, symbols=None):
    """Lot-Size, Mindestmenge und Mindest-Ordervolumen je Symbol von Binance übernehmen."""
    try:
        ex.load_markets()
    except Exception as e:
        log.warning("Märkte nicht ladbar (%s) - nutze Standardwerte.", e)
        return
    for sym in symbols or cfg.symbol_list:
        try:
            limits = ex.market(sym).get("limits") or {}
            min_cost = (limits.get("cost") or {}).get("min")
            min_amt = (limits.get("amount") or {}).get("min")
            acct.rules[sym] = Rules(
                min_notional=float(min_cost) if min_cost else cfg.min_notional,
                min_qty=float(min_amt) if min_amt else 0.0,
                round_qty=lambda q, s=sym: float(ex.amount_to_precision(s, q)))
            log.info("Marktregeln %s: min. Volumen %.2f, min. Menge %s", sym,
                     acct.rules[sym].min_notional, acct.rules[sym].min_qty)
        except Exception as e:
            log.warning("Marktregeln für %s nicht verfügbar (%s) - Standardwerte.", sym, e)


def fetch_ticks(ex, symbols) -> dict:
    raw = None
    if hasattr(ex, "fetch_tickers"):
        try:
            raw = ex.fetch_tickers(symbols)       # ein einziger API-Aufruf für alle Paare
        except ccxt.NotSupported:
            raw = None
    if raw is None:
        raw = {s: ex.fetch_ticker(s) for s in symbols}
    ticks = {}
    for s in symbols:
        t = raw[s]
        last = float(t["last"])
        ticks[s] = Tick(float(t.get("bid") or last), float(t.get("ask") or last), last)
    return ticks


def status_line(acct: Account, last: dict, cfg: Config) -> str:
    eq = acct.equity(last)
    pos = ", ".join(f"{s} {p.qty:.5f} (Stop {p.stop:.2f})" for s, p in acct.positions.items()) or "keine"
    return (f"Equity {eq:.2f} USDT ({(eq / cfg.start_cash - 1) * 100:+.2f} %) | "
            f"Heat {acct.open_risk(last) / eq * 100:.1f} % | Positionen: {pos}")


# --------------------------------------------------------------------------
# Hauptschleife
# --------------------------------------------------------------------------
def run_paper(cfg: Config, ex=None, sleep=None, max_iterations=None, stop_event=None, clock=None):
    """Läuft bis STOP-Datei, Strg+C/SIGTERM oder max_iterations (für Tests).

    ex / sleep / clock / max_iterations sind injizierbar, damit die Schleife ohne Netzwerk testbar ist.
    """
    ex = ex or make_exchange()
    clock = clock or (lambda: datetime.now(timezone.utc))
    stop_event = stop_event or threading.Event()
    wait = sleep or stop_event.wait
    tf_s, syms = tf_seconds(cfg.timeframe), cfg.symbol_list

    old_handlers = {}
    if threading.current_thread() is threading.main_thread():
        for sig in (signal.SIGINT, signal.SIGTERM):
            old_handlers[sig] = signal.signal(sig, lambda *_: stop_event.set())

    acct, state = load_state(cfg)
    extra = [s for s in acct.positions if s not in syms]   # Paar aus der Config entfernt, Position noch offen
    watch = syms + extra
    if extra:
        notify(f"Offene Position(en) in {', '.join(extra)} (nicht mehr in der Config): "
               "werden weiter verwaltet (Stop/Exit), aber nicht neu eröffnet.")
    apply_market_rules(acct, ex, cfg, watch)
    notify(f"Paper-Trading gestartet: {', '.join(syms)} {cfg.timeframe}, Cash {acct.cash:.2f} USDT "
           f"(Beenden: Strg+C oder Datei '{cfg.stop_file}' anlegen)")

    next_fetch, fails, it = 0.0, 0, 0
    try:
        while not stop_event.is_set():
            if max_iterations is not None and it >= max_iterations:
                break
            it += 1
            if os.path.exists(cfg.stop_file):
                notify(f"{cfg.stop_file}-Datei gefunden, Bot beendet sich.")
                break
            delay = cfg.poll_seconds
            try:
                now = clock()
                ticks = fetch_ticks(ex, watch)
                last = {s: t.last for s, t in ticks.items()}

                def sell(sym, reason):
                    t = acct.close_long(sym, ticks[sym].bid, now, reason)   # verkaufen zum Bid
                    if t:
                        log_trade(t, cfg)

                for s in list(acct.positions):                              # Stops bei jedem Poll
                    if ticks[s].bid <= acct.positions[s].stop:
                        sell(s, "stop")
                if check_daily_limit(acct, last, state["day"], now, cfg):
                    notify("Tagesverlust-Limit erreicht -> Handel pausiert bis morgen (UTC)")
                    for s in list(acct.positions):
                        sell(s, "daily_limit")

                if now.timestamp() >= next_fetch:                           # neue Kerzen erwartet
                    closed = {}
                    for s in watch:
                        raw = drop_unclosed(rows_to_df(ex.fetch_ohlcv(s, cfg.timeframe, limit=warmup(cfg) + 100)),
                                            tf_s, now)
                        if len(raw):
                            closed[s] = add_indicators(raw, cfg)
                    new = [s for s, c in closed.items() if str(c.index[-1]) != state["last_candle"].get(s)]
                    if new:
                        rows = {s: closed[s].iloc[-1] for s in new}
                        was_open = set(acct.positions)
                        for s in new:
                            state["last_candle"][s] = str(closed[s].index[-1])
                            if s in acct.positions and rows[s]["cross_dn"]:
                                sell(s, "signal")
                        if not state["day"].get("halted"):                  # stärkster Trend (ADX) zuerst
                            cands = [s for s in new if s in syms and s not in acct.positions and rows[s]["entry_ok"]]
                            cands.sort(key=lambda s: -(rows[s]["adx"] if rows[s]["adx"] == rows[s]["adx"] else 0.0))
                            for s in cands:
                                ask = ticks[s].ask                          # kaufen zum Ask
                                acct.open_long(s, ask, ask - cfg.atr_mult * rows[s]["atr"], last, now)
                        for s in new:
                            if s in was_open and s in acct.positions:
                                acct.update_trail(s, rows[s]["close"], rows[s]["atr"])
                        log.info("Neue Kerze(n) %s | %s", ", ".join(new), status_line(acct, last, cfg))
                        next_fetch = max(c.index[-1].timestamp() for c in closed.values()) + 2 * tf_s + CANDLE_GRACE_S

                today = now.strftime("%Y-%m-%d")
                if state["report_day"] != today:
                    if state["report_day"] is not None:
                        notify("Tagesbericht: " + status_line(acct, last, cfg) + f" | Trades gesamt {len(acct.trades)}")
                    state["report_day"] = today

                save_state(acct, state, cfg)
                if fails >= ALERT_AFTER_FAILS:
                    notify("Verbindung zur Börse wiederhergestellt.")
                fails = 0
            except (ccxt.NetworkError, ccxt.ExchangeError) as e:
                fails += 1
                delay = min(300, cfg.poll_seconds * 2 ** min(fails, 4))      # exponentielles Backoff
                log.warning("Börsenfehler #%d (%s), neuer Versuch in %ds", fails, e, delay)
                if fails == ALERT_AFTER_FAILS:
                    notify(f"Börse seit {fails} Versuchen nicht erreichbar - Bot läuft weiter und versucht es erneut.")
            wait(delay)
    except Exception:
        log.exception("Unerwarteter Fehler - Bot wird beendet")
        notify("Bot wegen unerwartetem Fehler beendet - bitte Log prüfen.")
        raise
    finally:
        save_state(acct, state, cfg)
        for sig, h in old_handlers.items():
            signal.signal(sig, h)
        log.info("Bot beendet. Zustand gespeichert.")
    return acct, state
