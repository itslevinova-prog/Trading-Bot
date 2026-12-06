import json
import math
import os
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tradingbot import analysis, data, paper  # noqa: E402
from tradingbot.backtest import Prepared, prepare, run_backtest, simulate  # noqa: E402
from tradingbot.config import Config, make_config, tf_seconds  # noqa: E402
from tradingbot.indicators import add_indicators  # noqa: E402
from tradingbot.portfolio import Account, Rules, check_daily_limit  # noqa: E402

T0 = 1_640_995_200_000  # 2022-01-01 UTC
SMALL = dict(fast=5, slow=15, trend_period=30, atr_period=10, adx_period=7, adx_min=15.0, atr_mult=2.0)
ONE = dict(symbols="BTC/USDT")


def make_df(n, seed=1, start=20000.0, drift=0.0002, vol=0.008, t0=T0):
    rng = np.random.default_rng(seed)
    close = start * np.exp(np.cumsum(rng.normal(drift, vol, n)))
    op = np.r_[start, close[:-1]]
    hi = np.maximum(op, close) * (1 + rng.uniform(0, 0.003, n))
    lo = np.minimum(op, close) * (1 - rng.uniform(0, 0.003, n))
    idx = pd.to_datetime(t0 + np.arange(n) * 3_600_000, unit="ms", utc=True).astype("datetime64[ns, UTC]")
    return pd.DataFrame({"open": op, "high": hi, "low": lo, "close": close, "volume": 1.0}, index=idx)


def make_dfs(syms=("BTC/USDT", "ETH/USDT", "SOL/USDT"), n=3000, drift=0.0003, **kw):
    return {s: make_df(n, seed=10 + i, start=100.0 * (i + 1), drift=drift, **kw) for i, s in enumerate(syms)}


def cfg_multi(**kw):
    return Config(**{**SMALL, "symbols": "BTC/USDT,ETH/USDT,SOL/USDT", **kw})


# ---------------- Config ----------------
def test_tf_seconds():
    assert tf_seconds("15m") == 900 and tf_seconds("4h") == 14400 and tf_seconds("1d") == 86400
    with pytest.raises(ValueError):
        tf_seconds("xyz")


@pytest.mark.parametrize("bad", [
    dict(fast=50, slow=20), dict(risk_per_trade=0.5), dict(max_position_pct=2), dict(poll_seconds=1),
    dict(fee=-1), dict(symbols="BTC/USDT,ETH/EUR"), dict(symbols="BTC/USDT,BTC/USDT"), dict(symbols="BTCUSDT"),
    dict(max_portfolio_risk=0.005), dict(max_open_positions=0), dict(symbols=",".join(f"A{i}/USDT" for i in range(11)))])
def test_config_validation(bad):
    with pytest.raises(ValueError):
        Config(**bad)


def test_symbols_parsing_and_aliases(tmp_path):
    assert Config(symbols=" btc/usdt , eth/usdt ").symbol_list == ["BTC/USDT", "ETH/USDT"]
    assert Config(symbols=["BTC/USDT", "ETH/USDT"]).symbol_list == ["BTC/USDT", "ETH/USDT"]
    p = tmp_path / "c.json"
    p.write_text(json.dumps({"symbol": "ETH/USDT", "risk_per_trade": 0.005}))   # Alias aus v3
    c = make_config(str(p), {"risk_per_trade": 0.002})                          # CLI schlägt Datei
    assert c.symbol_list == ["ETH/USDT"] and c.risk_per_trade == 0.002
    with pytest.raises(SystemExit):
        make_config(None, {"gibtsnicht": 1})


# ---------------- Account: Buchhaltung & Risiko ----------------
def acct(**kw):
    return Account(Config(**{"slippage": 0.0, "fee": 0.0, **ONE, **kw}))


def test_fee_roundtrip():
    a = Account(Config(slippage=0.0, fee=0.001, **ONE))
    P = {"BTC/USDT": 100}
    assert a.open_long("BTC/USDT", 100, 90, P)                  # qty = 1000*1%/10 = 1
    t = a.close_long("BTC/USDT", 100, "t", "signal")
    assert t["pnl"] == pytest.approx(-(100.1 - 99.9))           # nur Gebühren verloren


def test_risk_per_trade_is_respected():
    a = acct(risk_per_trade=0.01)
    a.open_long("BTC/USDT", 100, 95, {"BTC/USDT": 100})
    t = a.close_long("BTC/USDT", 95, "t", "stop")
    assert t["ret_on_equity"] == pytest.approx(-0.01)


def test_position_cap_and_no_leverage():
    a = acct(risk_per_trade=0.1, max_portfolio_risk=0.2, max_position_pct=0.5)
    a.open_long("BTC/USDT", 100, 99.9, {"BTC/USDT": 100})       # winziger Stop -> riesige Wunschgröße
    assert a.positions["BTC/USDT"].qty * 100 <= 500 + 1e-9 and a.cash >= 0


def test_exchange_rules_rounding_and_min_notional():
    a = acct()
    a.rules["BTC/USDT"] = Rules(min_notional=10.0, round_qty=lambda q: math.floor(q * 1000) / 1000)
    assert a.open_long("BTC/USDT", 100, 90, {"BTC/USDT": 100})
    q = a.positions["BTC/USDT"].qty
    assert q * 1000 == pytest.approx(round(q * 1000))           # Vielfaches von 0.001
    small = acct(start_cash=100.0)
    small.rules["BTC/USDT"] = Rules(min_notional=10.0)
    assert not small.open_long("BTC/USDT", 100, 50, {"BTC/USDT": 100})   # qty 0.02 -> 2 USDT
    assert small.skipped["too_small"] == 1


def test_trailing_stop_only_moves_up():
    a = acct(atr_mult=2.0)
    a.open_long("BTC/USDT", 100, 90, {"BTC/USDT": 100})
    stops = []
    for px, atr in [(105, 2.0), (110, 2.0), (110, 8.0), (104, 8.0), (112, 3.0), (90, 9.0)]:
        a.update_trail("BTC/USDT", px, atr)     # ATR steigt zwischendurch stark -> Stop darf NICHT fallen
        stops.append(a.positions["BTC/USDT"].stop)
    assert stops == sorted(stops) and stops[-1] == pytest.approx(112 - 2.0 * 3.0)


def test_trailing_disabled_keeps_fixed_stop():
    a = acct(trailing=0)
    a.open_long("BTC/USDT", 100, 90, {"BTC/USDT": 100})
    a.update_trail("BTC/USDT", 150, 2.0)
    assert a.positions["BTC/USDT"].stop == 90


def test_daily_limit_triggers_once_on_total_account():
    cfg = Config(slippage=0.0, fee=0.0, max_daily_loss=0.03, risk_per_trade=0.1, max_portfolio_risk=0.2, **ONE)
    a, ds = Account(cfg), {}
    now = datetime(2024, 1, 1, 12, tzinfo=timezone.utc)
    P = {"BTC/USDT": 100}
    assert not check_daily_limit(a, P, ds, now, cfg)
    a.open_long("BTC/USDT", 100, 90, P)
    assert check_daily_limit(a, {"BTC/USDT": 90}, ds, now, cfg) and ds["halted"]
    assert not check_daily_limit(a, {"BTC/USDT": 85}, ds, now, cfg)           # nicht erneut
    check_daily_limit(a, {"BTC/USDT": 85}, ds, datetime(2024, 1, 2, 0, 1, tzinfo=timezone.utc), cfg)
    assert not ds["halted"]                                                   # neuer Tag -> Reset


def test_state_roundtrip_and_legacy_migration():
    cfg = Config(**ONE)
    a = Account(cfg)
    a.open_long("BTC/USDT", 100, 90, {"BTC/USDT": 100}, "2024-01-01")
    b = Account(cfg)
    b.load_dict(json.loads(json.dumps(a.to_dict())))
    assert b.to_dict() == a.to_dict()
    legacy = {"cash": 900.0, "qty": 1.5, "entry_price": 100.0, "entry_cost": 150.0, "stop": 90.0, "hw": 110.0}
    c = Account(cfg)
    c.load_dict(legacy, legacy_symbol="BTC/USDT")                            # State aus v2/v3
    assert c.positions["BTC/USDT"].qty == 1.5 and c.cash == 900.0


# ---------------- Account: gemeinsames Risikobudget ----------------
def test_portfolio_risk_budget_scales_and_exhausts():
    a = Account(Config(slippage=0.0, fee=0.0, risk_per_trade=0.01, max_portfolio_risk=0.015,
                       symbols="A/USDT,B/USDT,C/USDT"))
    P = {"A/USDT": 100, "B/USDT": 50, "C/USDT": 20}
    assert a.open_long("A/USDT", 100, 95, P)                   # riskiert 10 USDT (1 %)
    assert a.open_risk(P) == pytest.approx(10.0)
    assert a.open_long("B/USDT", 50, 45, P)                    # nur noch 5 USDT Restbudget
    tb = a.close_long("B/USDT", 45, "t", "stop")
    assert tb["ret_on_equity"] == pytest.approx(-0.005)
    assert a.open_long("B/USDT", 50, 45, P) and not a.open_long("C/USDT", 20, 18, P)
    assert a.skipped["risk_budget"] == 1                       # Budget aufgebraucht


def test_trailing_profit_frees_risk_budget():
    a = Account(Config(slippage=0.0, fee=0.0, risk_per_trade=0.01, max_portfolio_risk=0.01,
                       atr_mult=1.0, symbols="A/USDT,B/USDT"))
    P = {"A/USDT": 100, "B/USDT": 50}
    a.open_long("A/USDT", 100, 95, P)
    assert not a.open_long("B/USDT", 50, 45, P)                # Budget voll
    a.update_trail("A/USDT", 120, 1.0)                         # Stop 119 -> Gewinn weitgehend gesichert
    P["A/USDT"] = 120
    assert a.open_risk(P) == pytest.approx(2.0)                # nur noch 2 USDT bis zum Stop
    assert a.open_long("B/USDT", 50, 45, P)                    # Platz im Budget


def test_max_open_positions_and_cash_never_negative():
    a = Account(Config(slippage=0.0, fee=0.001, risk_per_trade=0.1, max_portfolio_risk=0.2,
                       max_position_pct=0.4, max_open_positions=2, symbols="A/USDT,B/USDT,C/USDT"))
    P = {"A/USDT": 100, "B/USDT": 100, "C/USDT": 100}
    for s in P:
        a.open_long(s, 100, 99.9, P)                           # winzige Stops -> Riesenwunschgrößen
        assert a.cash >= -1e-9
    assert len(a.positions) == 2 and a.skipped["max_positions"] == 1
    assert all(p.qty * 100 <= 0.4 * 1000 + 1e-6 for p in a.positions.values())


def test_cash_limits_size_when_cap_is_loose():
    a = Account(Config(slippage=0.0, fee=0.001, risk_per_trade=0.1, max_portfolio_risk=0.2,
                       max_position_pct=1.0, symbols="A/USDT,B/USDT"))
    P = {"A/USDT": 100, "B/USDT": 100}
    a.open_long("A/USDT", 100, 99.9, P)                        # verbraucht (fast) die ganze Kasse
    assert a.cash >= -1e-9 and not a.open_long("B/USDT", 100, 99.9, P)   # nichts mehr übrig


# ---------------- Backtest: Priorität, Lücken, Lookahead ----------------
def hand_frames(symbols, adx, n=30, signal_bar=5):
    idx = pd.date_range("2024-01-01", periods=n, freq="h", tz="UTC")
    frames = {}
    for s in symbols:
        f = pd.DataFrame({"open": 100.0, "high": 100.5, "low": 99.5, "close": 100.0, "volume": 1.0,
                          "atr": 1.0, "adx": adx[s], "cross_up": False, "cross_dn": False,
                          "entry_ok": False, "ok": True}, index=idx)
        f.loc[idx[signal_bar], ["cross_up", "entry_ok"]] = True
        frames[s] = f
    return frames


def test_strongest_trend_gets_the_scarce_slot():
    syms = ["AAA/USDT", "BBB/USDT"]                            # AAA steht zuerst, BBB hat höheren ADX
    cfg = Config(symbols=",".join(syms), max_open_positions=1, slippage=0.0, fee=0.0)
    res = simulate(Prepared.from_frames(hand_frames(syms, {"AAA/USDT": 20.0, "BBB/USDT": 40.0})), cfg, 1)
    assert [t["symbol"] for t in res.pf.trades] == ["BBB/USDT"]
    assert res.pf.skipped["max_positions"] == 1


def test_priority_flips_with_adx():
    syms = ["AAA/USDT", "BBB/USDT"]
    cfg = Config(symbols=",".join(syms), max_open_positions=1, slippage=0.0, fee=0.0)
    res = simulate(Prepared.from_frames(hand_frames(syms, {"AAA/USDT": 55.0, "BBB/USDT": 40.0})), cfg, 1)
    assert [t["symbol"] for t in res.pf.trades] == ["AAA/USDT"]


def test_backtest_no_lookahead_single_and_multi():
    """Ändert man die ZUKUNFT eines Symbols, darf sich die Equity-Kurve der Vergangenheit nicht ändern."""
    cfg = cfg_multi()
    base = make_dfs(n=2500)
    cut = 1800
    alt = make_df(700, seed=99, start=base["ETH/USDT"]["close"].iloc[cut - 1], drift=-0.001, vol=0.02)
    changed = dict(base)
    changed["ETH/USDT"] = pd.concat([base["ETH/USDT"].iloc[:cut], alt.set_axis(base["ETH/USDT"].index[cut:])])
    ra, rb = run_backtest(base, cfg), run_backtest(changed, cfg)
    upto = base["BTC/USDT"].index[cut - 1]
    pd.testing.assert_series_equal(ra.curve.loc[:upto], rb.curve.loc[:upto])
    assert len(ra.pf.trades) > 0


def test_indicators_are_causal():
    cfg = Config(**SMALL, **ONE)
    a = make_df(1200, seed=1)
    cut = 800
    alt = make_df(400, seed=42, start=a["close"].iloc[cut - 1], drift=-0.002, vol=0.03)
    b = pd.concat([a.iloc[:cut], alt.set_axis(a.index[cut:])])
    pd.testing.assert_frame_equal(add_indicators(a, cfg).iloc[:cut], add_indicators(b, cfg).iloc[:cut])


def test_entries_execute_after_signal_candle_multi():
    cfg = cfg_multi()
    res = run_backtest(make_dfs(n=4000), cfg)
    assert res.pf.trades
    for t in res.pf.trades:
        f = res.prep.frames[t["symbol"]]
        i = f.index.get_loc(pd.Timestamp(t["opened_at"]))
        assert bool(f["entry_ok"].iloc[i - 1])                                       # Signal auf Vorkerze
        assert t["entry"] == pytest.approx(f["open"].iloc[i] * (1 + cfg.slippage))   # Fill = Open + Slippage


def test_backtest_accounting_and_limits_multi():
    cfg = cfg_multi(max_open_positions=2)
    res = run_backtest(make_dfs(n=4000), cfg)
    assert not res.pf.positions
    assert res.pf.cash == pytest.approx(res.curve.iloc[-1])
    assert res.pf.max_open_seen <= 2 and (res.exposure <= 1.0 + 1e-9).all()
    assert all(t["reason"] in {"stop", "signal", "daily_limit", "end_of_test"} for t in res.pf.trades)


def test_gaps_in_one_symbol_do_not_break_backtest():
    dfs = make_dfs(("BTC/USDT", "ETH/USDT"), n=3000)
    dfs["ETH/USDT"] = dfs["ETH/USDT"].drop(dfs["ETH/USDT"].index[1500:1510])
    cfg = cfg_multi(symbols="BTC/USDT,ETH/USDT")
    prep = prepare(dfs, cfg)
    assert (~prep.frames["ETH/USDT"]["ok"]).sum() == 10
    res = run_backtest(dfs, cfg)
    assert not res.pf.positions and res.pf.cash == pytest.approx(res.curve.iloc[-1])


def test_trim_to_common_uses_shortest_history():
    dfs = {"A/USDT": make_df(1000), "B/USDT": make_df(600, t0=T0 + 400 * 3_600_000)}
    out = data.trim_to_common(dfs)
    assert out["A/USDT"].index[0] == out["B/USDT"].index[0] == dfs["B/USDT"].index[0]
    assert out["A/USDT"].index[-1] == out["B/USDT"].index[-1]


def test_single_dataframe_still_works():
    res = run_backtest(make_df(2000, seed=3), Config(**SMALL, **ONE))
    assert res.prep.symbols == ["BTC/USDT"] and not res.pf.positions
    with pytest.raises(ValueError):
        run_backtest(make_df(50), Config(**ONE))


def test_filters_reduce_trades_on_noise():
    df = make_df(4000, seed=5, drift=0.0, vol=0.01)
    base = run_backtest(df, Config(**{**SMALL, "trend_period": 0, "adx_min": 0.0, "trailing": 0}, **ONE))
    filt = run_backtest(df, Config(**{**SMALL, "adx_min": 25.0}, **ONE))
    assert len(filt.pf.trades) < len(base.pf.trades)


# ---------------- Analyse ----------------
def test_stats_by_symbol_correlation_and_monte_carlo():
    cfg = cfg_multi()
    res = run_backtest(make_dfs(n=5000), cfg)
    s = analysis.compute_stats(res, cfg)
    for k in ("ret", "cagr", "dd", "sharpe", "sortino", "exposure", "trades", "dd_days", "avg_corr", "max_open"):
        assert k in s
    assert sum(v["trades"] for v in s["by_symbol"].values()) == s["trades"]
    assert -1 <= s["avg_corr"] <= 1
    mc = analysis.monte_carlo([t["ret_on_equity"] for t in res.pf.trades])
    assert mc is not None and mc["ret_p5"] <= mc["ret_p50"] <= mc["ret_p95"] and mc["dd_worst5"] <= mc["dd_median"] <= 0
    assert analysis.monte_carlo([0.01] * 3) is None


def test_compare_variants_includes_single_symbol_rows():
    rows = analysis.compare_variants(make_dfs(n=3000), cfg_multi())
    assert len(rows) == 5 + 3 and rows[-1]["name"].startswith("Nur ")
    assert len({r["start"] for r in rows}) == 1          # fairer Vergleich: identischer Startzeitpunkt
    assert len({round(r["bh"], 10) for r in rows[:5]}) == 1   # und damit identische Buy-&-Hold-Referenz


def test_export_and_plot(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    cfg = cfg_multi()
    res = run_backtest(make_dfs(n=3000), cfg)
    analysis.export_results(res)
    t = pd.read_csv("backtest_trades.csv")
    assert list(t.columns)[0] == "symbol" and len(t) == len(res.pf.trades)
    assert len(pd.read_csv("backtest_equity.csv")) == len(res.curve)


def test_walk_forward_smoke_multi(monkeypatch):
    monkeypatch.setattr(analysis, "GRID", {"fast": [5, 10], "slow": [20], "atr_mult": [2.0]})
    cfg = cfg_multi(symbols="BTC/USDT,ETH/USDT")
    res = analysis.walk_forward(make_dfs(("BTC/USDT", "ETH/USDT"), n=24 * 400), cfg, train_days=100, test_days=60)
    assert len(res) >= 3 and all("oos" in r for r in res)


def test_walk_forward_test_window_matches_plain_backtest():
    """Zuschneiden vorberechneter Indikatoren muss dasselbe liefern wie ein normaler Lauf."""
    cfg = cfg_multi(symbols="BTC/USDT,ETH/USDT")
    dfs = make_dfs(("BTC/USDT", "ETH/USDT"), n=2500)
    full = prepare(dfs, cfg)
    a = simulate(full, cfg, start=300)
    b = simulate(full.slice(299, len(full.idx)), cfg, start=1)
    pd.testing.assert_series_equal(a.curve, b.curve)


# ---------------- Daten ----------------
def test_find_gaps_and_drop_unclosed():
    df = make_df(100)
    g = data.find_gaps(df.drop(df.index[40:45]), 3600)
    assert len(g) == 1 and g.iloc[0] == pd.Timedelta(hours=6)
    now = df.index[50] + pd.Timedelta(minutes=30)                # Kerze 50 läuft noch
    out = data.drop_unclosed(df, 3600, now)
    assert out.index[-1] == df.index[49]
    assert data.drop_unclosed(df, 3600, df.index[50] + pd.Timedelta(hours=1)).index[-1] == df.index[50]


class FakeData:
    def __init__(self, df, now_ms):
        self.rows = [[int(t.timestamp() * 1000), *r] for t, r in
                     zip(df.index, df[["open", "high", "low", "close", "volume"]].values)]
        self.now_ms, self.calls = now_ms, 0
    parse_timeframe = staticmethod(lambda tf: 3600)
    def milliseconds(self): return self.now_ms
    def fetch_ohlcv(self, s, tf, since=None, limit=1000):
        self.calls += 1
        return [r for r in self.rows if r[0] >= since][:limit]


def test_fetch_history_cache_and_forming_candle(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    df = make_df(3000)
    fake = FakeData(df, T0 + 3000 * 3_600_000 - 1_800_000)
    monkeypatch.setattr(data, "make_exchange", lambda: fake)
    cfg = Config(**ONE)
    out = data.fetch_history(cfg, 100, "BTC/USDT")
    assert out.index[-1] == df.index[-2]
    calls = fake.calls
    out2 = data.fetch_history(cfg, 100, "BTC/USDT")
    assert fake.calls == calls + 1
    pd.testing.assert_frame_equal(out, out2, check_freq=False, rtol=1e-9)
    assert (tmp_path / "data" / "BTC_USDT_1h.csv").exists()


# ---------------- Paper-Trading ----------------
class FakeLive:
    """Mehrere Symbole; Uhr steht immer 30 Min. nach Öffnung der gerade 'laufenden' Kerze k-1."""
    def __init__(self, dfs, k=150):
        self.dfs, self.k = dfs, k
        self.rows = {s: [[int(t.timestamp() * 1000), *r] for t, r in
                         zip(d.index, d[["open", "high", "low", "close", "volume"]].values)] for s, d in dfs.items()}
    def advance(self, *_): self.k += 1
    def clock(self):
        return next(iter(self.dfs.values())).index[self.k - 1].to_pydatetime() + pd.Timedelta(minutes=30)
    def load_markets(self): pass
    def market(self, s): return {"limits": {"cost": {"min": 10.0}, "amount": {"min": 0.001}}}
    def amount_to_precision(self, s, q): return f"{math.floor(q * 1000) / 1000:.3f}"
    def fetch_ohlcv(self, s, tf, limit=0, **kw): return self.rows[s][:self.k][-limit:]
    def fetch_ticker(self, s):
        px = float(self.dfs[s]["close"].iloc[self.k - 1])
        return {"last": px, "bid": px * 0.9995, "ask": px * 1.0005}


def paper_cfg(tmp_path, **kw):
    return cfg_multi(**{"state_file": str(tmp_path / "s.json"), "trades_file": str(tmp_path / "t.csv"),
                        "stop_file": str(tmp_path / "STOP"), "max_open_positions": 2, **kw})


def run_fake(cfg, dfs, iterations):
    fake = FakeLive(dfs)
    acct, state = paper.run_paper(cfg, ex=fake, sleep=fake.advance, max_iterations=iterations, clock=fake.clock)
    return fake, acct, state


def test_paper_multi_symbol_trades_limits_persistence(tmp_path):
    cfg = paper_cfg(tmp_path)
    dfs = make_dfs(n=1600, drift=0.0005)
    fake, acct, state = run_fake(cfg, dfs, 1400)
    assert len(acct.trades) >= 2 and acct.max_open_seen <= 2
    assert {t["symbol"] for t in acct.trades} <= set(cfg.symbol_list)
    for t in acct.trades:                                                # Börsen-Schrittweite eingehalten
        assert t["qty"] * 1000 == pytest.approx(round(t["qty"] * 1000), abs=1e-6)
    hdr = (tmp_path / "t.csv").read_text().splitlines()[0]
    assert hdr.startswith("symbol,")
    assert (tmp_path / "s.json.bak").exists()
    b, st = paper.load_state(cfg)                                        # Neustart: identischer Zustand
    assert b.to_dict() == acct.to_dict() and st["last_candle"] == state["last_candle"]


def test_paper_ignores_forming_candle(tmp_path):
    """Die laufende Kerze darf nie als Signal genutzt werden."""
    cfg = paper_cfg(tmp_path)
    dfs = make_dfs(n=500)
    fake, acct, state = run_fake(cfg, dfs, 3)                  # in der letzten Runde war k = fake.k - 1
    idx = next(iter(dfs.values())).index
    for s in cfg.symbol_list:
        assert state["last_candle"][s] == str(idx[fake.k - 3])     # letzte ABGESCHLOSSENE Kerze
        assert state["last_candle"][s] != str(idx[fake.k - 2])     # laufende Kerze: nicht verarbeitet


def test_paper_stop_file_ends_loop(tmp_path):
    cfg = paper_cfg(tmp_path)
    fake = FakeLive(make_dfs(n=400))
    (tmp_path / "STOP").write_text("")
    paper.run_paper(cfg, ex=fake, sleep=fake.advance, max_iterations=50, clock=fake.clock)
    assert fake.k == 150


def test_paper_migrates_v3_state(tmp_path):
    cfg = paper_cfg(tmp_path, symbols="BTC/USDT")
    (tmp_path / "s.json").write_text(json.dumps({
        "portfolio": {"cash": 800.0, "qty": 0.01, "entry_price": 100.0, "entry_cost": 200.0, "stop": 90.0, "hw": 100.0},
        "state": {"last_candle": "2022-01-05 10:00:00+00:00", "day": {}}}))
    a, st = paper.load_state(cfg)
    assert a.positions["BTC/USDT"].qty == 0.01 and st["last_candle"] == {"BTC/USDT": "2022-01-05 10:00:00+00:00"}


def test_corrupt_state_is_not_silently_reset(tmp_path):
    cfg = paper_cfg(tmp_path)
    (tmp_path / "s.json").write_text("{kaputt")
    with pytest.raises(RuntimeError):
        paper.load_state(cfg)


def test_corrupt_state_falls_back_to_backup(tmp_path):
    cfg = paper_cfg(tmp_path)
    a = Account(cfg)
    a.cash = 777.0
    blank = {"last_candle": {}, "day": {}, "report_day": None}
    paper.save_state(a, blank, cfg)
    paper.save_state(a, blank, cfg)                                      # erzeugt .bak
    (tmp_path / "s.json").write_text("{kaputt")
    b, _ = paper.load_state(cfg)
    assert b.cash == 777.0


def test_paper_strongest_trend_gets_the_scarce_slot(tmp_path, monkeypatch):
    """Paper-Modus: bei knapper Positionszahl bekommt das Symbol mit dem höchsten ADX den Platz."""
    def fake_indicators(df, cfg):
        out = df.copy()
        out["atr"] = out["close"] * 0.02
        out["adx"] = out["close"] / 10          # teuerstes Symbol (SOL) = höchster 'ADX', steht aber zuletzt
        out["cross_dn"] = False
        out["entry_ok"] = True
        return out
    monkeypatch.setattr(paper, "add_indicators", fake_indicators)
    cfg = paper_cfg(tmp_path, max_open_positions=1)
    fake, acct, _ = run_fake(cfg, make_dfs(n=400), 1)
    assert list(acct.positions) == ["SOL/USDT"]
    assert acct.skipped["max_positions"] == 2


def test_paper_keeps_managing_position_in_symbol_removed_from_config(tmp_path):
    """Paar aus der Config entfernt, Position noch offen: weiter verwalten (Stop/Exit), nicht abstürzen."""
    cfg = paper_cfg(tmp_path, symbols="BTC/USDT")
    dfs = make_dfs(n=400)
    px = float(dfs["ETH/USDT"]["close"].iloc[149])
    (tmp_path / "s.json").write_text(json.dumps({
        "portfolio": {"cash": 900.0, "positions": {"ETH/USDT": {
            "symbol": "ETH/USDT", "qty": 1.0, "entry_price": px, "entry_cost": px, "stop": px * 1.5,
            "hw": px, "equity_at_entry": 1000.0, "opened_at": None}}},
        "state": {"last_candle": {}, "day": {}, "report_day": None}}))
    fake, acct, _ = run_fake(cfg, dfs, 5)
    assert acct.trades and acct.trades[0]["symbol"] == "ETH/USDT" and acct.trades[0]["reason"] == "stop"
    assert "ETH/USDT" not in acct.positions
    assert all(t["symbol"] == "BTC/USDT" for t in acct.trades[1:])      # ETH wird nicht neu eröffnet
