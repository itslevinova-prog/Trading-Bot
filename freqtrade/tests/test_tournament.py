"""Offline checks for the tournament bot list and report."""

import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tournament"))

import bots as tournament_bots  # noqa: E402
import report  # noqa: E402


def test_all_hypotheses_run_in_all_profiles():
    entries = tournament_bots.bots()
    assert len(entries) == 21
    assert {b["strategy"] for b in entries} == {"H_032", "H_033", "H_035", "H_036", "H_037", "H_040", "H_041"}
    assert {b["profile"] for b in entries if b["strategy"] == "H_036"} == {"normal", "aggressiv", "fix2"}
    for b in entries:
        assert "api_server" not in b["overlay"]  # base config has no API server
        assert b["shadow"] == (b["status"] != "passed")
    assert all(b["paused_reason"] for b in entries if b["strategy"] == "H_035")


def test_h040_uses_three_score_profiles_and_the_spot_blacklist():
    h040 = [bot for bot in tournament_bots.bots() if bot["strategy"] == "H_040"]
    assert {bot["profile"] for bot in h040} == {"vorsichtig", "normal", "aggressiv"}
    assert "H_039" in tournament_bots.DISABLED
    for bot in h040:
        overlay = bot["overlay"]
        assert bot["group"] == "h040"
        assert bot["title"] == "US-Session-Momentum"
        assert (bot["variant"], bot["sizing"]) == ("v1", "score")
        assert overlay["timeframe"] == "1h"
        assert overlay["pairlists"][0]["number_assets"] == 10
        assert overlay["pairlists"][0]["sort_key"] == "quoteVolume"
        blacklist = overlay["exchange"]["pair_blacklist"]
        assert any("USDC|" in line for line in blacklist)
        assert any("WBTC|" in line for line in blacklist)
    assert report.EXIT_REASONS["h040_session_end_20"] == "Feierabend 20 Uhr UTC"


def test_report_marks_shadow_bots_and_eliminates(tmp_path, monkeypatch):
    monkeypatch.setattr(report, "price", lambda pair: None)
    db = tmp_path / "H_033-normal.sqlite"
    with sqlite3.connect(db) as conn:
        conn.execute("create table trades(id,pair,is_open,open_rate,close_rate,amount,stake_amount,"
                     "open_date,close_date,close_profit_abs,exit_reason,enter_tag)")
        conn.execute("insert into trades values(1,'SOL/USDT',0,100,80,20,2000,'2026-01-01 00:00:00',"
                     "'2026-01-01 01:00:00',-1600,'stop_loss','x')")
    monkeypatch.setattr(sys, "argv", ["report.py", str(tmp_path), str(tmp_path / "out")])
    report.main()
    text = (tmp_path / "out" / "README.md").read_text()
    assert "👻" in text and "ausgeschieden" in text
    assert "H_033-normal" in (tmp_path / "eliminated.json").read_text()
    journal = (tmp_path / "out" / "journal.md").read_text()
    assert "SOL/USDT" in journal and "Trade vor Einführung des Journals" in journal


def test_strategies_explain_their_entries():
    import importlib
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "user_data" / "strategies"))
    for name in ("H_032", "H_033", "H_034", "H_035", "H_036", "H_037", "H_038", "H_039", "H_040", "H_041"):
        strategy = getattr(importlib.import_module(name), name)
        assert strategy.explain_entry is not importlib.import_module("lab_common").LabStrategy.explain_entry


def test_snapshot_is_noop_outside_github(tmp_path, monkeypatch):
    from snapshot import Snapshot

    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    snap = Snapshot("h037", ["H_037-normal"], tmp_path)
    snap.push()  # must not touch git or fail without a database
    assert snap.digests == {}


def test_ki_bot_runs_freqai_in_own_image():
    entries = [b for b in tournament_bots.bots() if b["strategy"] == "H_041"]
    assert {b["profile"] for b in entries} == {"vorsichtig", "normal", "aggressiv"}
    for b in entries:
        assert b["service"] == "lab-ai"
        assert b["overlay"]["freqai"]["identifier"] == f"h041-{b['profile']}"
        assert len(b["overlay"]["exchange"]["pair_whitelist"]) == 20
