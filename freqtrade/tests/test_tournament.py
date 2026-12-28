"""Offline checks for the tournament bot list and report."""

import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tournament"))

import bots as tournament_bots  # noqa: E402
import report  # noqa: E402


OFF = ("H_032", "H_033", "H_036", "H_037", "H_040", "H_041")  # switched off on 22. and 28.12.2026


def switch_on(monkeypatch, *names):
    for name in names:
        monkeypatch.delitem(tournament_bots.DISABLED, name)


def test_no_bot_is_active():
    assert tournament_bots.bots() == []
    assert set(OFF) <= set(tournament_bots.DISABLED)
    workflow = Path(__file__).resolve().parents[2] / ".github/workflows/freqtrade-tournament.yml"
    if workflow.exists():
        text = workflow.read_text()
        assert "schedule:" not in text and "gh workflow run" not in text  # nothing restarts it


def test_report_works_without_active_bots(tmp_path, monkeypatch):
    monkeypatch.setattr(report, "price", lambda pair: None)
    monkeypatch.setattr(sys, "argv", ["report.py", str(tmp_path), str(tmp_path / "out")])
    report.main()
    text = (tmp_path / "out" / "README.md").read_text()
    assert "H_041: Am 28.12.2026 abgeschaltet" in text


def test_all_hypotheses_run_in_all_profiles(monkeypatch):
    switch_on(monkeypatch, *OFF)
    entries = tournament_bots.bots()
    assert len(entries) == 18
    assert {b["strategy"] for b in entries} == {"H_032", "H_033", "H_036", "H_037", "H_040", "H_041"}
    assert {b["profile"] for b in entries if b["strategy"] == "H_036"} == {"normal", "aggressiv", "fix2"}
    for b in entries:
        assert "api_server" not in b["overlay"]  # base config has no API server
        assert b["shadow"] == (b["status"] != "passed")
    assert "H_035" in tournament_bots.DISABLED  # no free live funding source


def test_h040_uses_three_score_profiles_and_the_spot_blacklist(monkeypatch):
    switch_on(monkeypatch, "H_040")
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
    switch_on(monkeypatch, "H_033")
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


def test_ki_bot_runs_freqai_in_own_image(monkeypatch):
    switch_on(monkeypatch, "H_041")
    entries = [b for b in tournament_bots.bots() if b["strategy"] == "H_041"]
    assert {b["profile"] for b in entries} == {"vorsichtig", "normal", "aggressiv"}
    for b in entries:
        assert b["service"] == "lab-ai"
        assert b["overlay"]["freqai"]["identifier"] == f"h041-{b['profile']}"
        assert len(b["overlay"]["exchange"]["pair_whitelist"]) == 20


def test_coverage_counts_from_each_bots_first_run(tmp_path):
    import json
    from datetime import UTC, datetime, timedelta

    since = datetime(2026, 12, 2, tzinfo=UTC)
    now = datetime(2026, 12, 7, 6, tzinfo=UTC)
    runs = [  # bot added on 06.12. 00:00, ran 24 h with a 6 h gap
        (datetime(2026, 12, 6, 0, tzinfo=UTC), datetime(2026, 12, 6, 12, tzinfo=UTC)),
        (datetime(2026, 12, 6, 18, tzinfo=UTC), datetime(2026, 12, 7, 6, tzinfo=UTC)),
    ]
    (tmp_path / "coverage-h099.jsonl").write_text(
        "".join(json.dumps({"start": a.isoformat(), "end": b.isoformat(), "bots": []}) + "\n" for a, b in runs))
    # 24 h of 30 h since its first run, not 24 h of 4.25 days since the tournament start.
    assert abs(report.coverage(tmp_path, "h099", since, now) - 24 / 30) < 1e-9
    # Last 24 h window: 06.12. 06:00 to 07.12. 06:00 → 6 h + 12 h ran.
    assert abs(report.coverage(tmp_path, "h099", now - timedelta(hours=24), now) - 18 / 24) < 1e-9
    assert report.coverage(tmp_path, "h100", since, now) is None


def _wal_db_with_uncheckpointed_trade(path):
    """Open a WAL database like Freqtrade does and leave a trade only in the -wal file."""
    writer = sqlite3.connect(path)
    writer.execute("PRAGMA journal_mode=WAL")
    writer.execute("PRAGMA wal_autocheckpoint=0")
    writer.execute("create table trades(id, is_open, close_date, close_profit_abs)")
    writer.execute("insert into trades values(1, 1, null, null)")
    writer.commit()
    return writer  # still open: the trade has not reached the main file yet


def test_consolidate_keeps_trades_that_only_live_in_the_wal(tmp_path):
    from snapshot import consolidate

    db = tmp_path / "H_041-normal.sqlite"
    writer = _wal_db_with_uncheckpointed_trade(db)
    assert (tmp_path / "H_041-normal.sqlite-wal").stat().st_size > 0
    # Copy only the main file, as the old upload did: the trade is missing.
    lost = tmp_path / "lost.sqlite"
    lost.write_bytes(db.read_bytes())
    check = sqlite3.connect(lost)
    assert check.execute("select count(*) from sqlite_master where name='trades'").fetchone()[0] == 0
    check.close()
    writer.close()
    # A fresh database with the trade only in the WAL, consolidated.
    db2 = tmp_path / "H_041-aggressiv.sqlite"
    writer2 = _wal_db_with_uncheckpointed_trade(db2)
    assert consolidate(db2) == 1
    writer2.close()
    assert not (tmp_path / "H_041-aggressiv.sqlite-wal").exists()
    saved = tmp_path / "saved.sqlite"
    saved.write_bytes(db2.read_bytes())
    check = sqlite3.connect(saved)
    assert check.execute("select count(*) from trades").fetchone()[0] == 1
    check.close()


def test_snapshot_copy_contains_trades_from_the_wal(tmp_path):
    from snapshot import _copy_db, _trades_digest

    db = tmp_path / "H_040-normal.sqlite"
    writer = _wal_db_with_uncheckpointed_trade(db)
    copy = tmp_path / "copy.sqlite"
    _copy_db(db, copy)
    writer.close()
    detached = tmp_path / "detached.sqlite"
    detached.write_bytes(copy.read_bytes())  # what gets committed to the branch
    check = sqlite3.connect(detached)
    assert check.execute("select count(*) from trades").fetchone()[0] == 1
    check.close()
    assert _trades_digest(copy) == _trades_digest(detached)
