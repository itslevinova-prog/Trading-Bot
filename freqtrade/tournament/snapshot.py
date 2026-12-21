"""Push live snapshots of running dry-run bots to the branch daytrading-forward.

Called from run_group.py every few minutes while the bots run. Only the bots'
own SQLite files are pushed, and only when their trades changed, so the
separate report workflow can show trades within minutes instead of hours.
Outside GitHub Actions (no GITHUB_ACTIONS env) this does nothing.
"""

import hashlib
import os
import sqlite3
import subprocess
from pathlib import Path

BRANCH = "daytrading-forward"


def _git(*args, cwd, check=True):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, check=check)


def _copy_db(src: Path, dst: Path) -> None:
    """Consistent single-file copy of a database another process may be writing to.

    Freqtrade keeps its database in WAL mode, so recent trades live in the
    ``-wal`` side file until a checkpoint. The SQLite backup API reads through
    the WAL; the copy is switched to rollback journal mode and closed before
    anyone reads its bytes, so ``dst`` alone holds every trade.
    """
    dst.unlink(missing_ok=True)
    source = sqlite3.connect(src)
    target = sqlite3.connect(dst)
    try:
        source.backup(target)
        target.execute("PRAGMA journal_mode=DELETE")
    finally:
        target.close()
        source.close()


def _trades_digest(db: Path) -> str:
    conn = sqlite3.connect(db)
    try:
        rows = conn.execute("SELECT id, is_open, close_date, close_profit_abs FROM trades ORDER BY id").fetchall()
    finally:
        conn.close()
    return hashlib.sha256(repr(rows).encode()).hexdigest()


def consolidate(db: Path) -> int:
    """Fold the WAL side file into the database file itself and return the trade count.

    Without this, only the main ``.sqlite`` file is saved after a run and every
    trade still sitting in ``-wal`` is lost, so each run restarted empty.
    """
    tmp = db.with_name(db.name + ".tmp")
    _copy_db(db, tmp)
    tmp.replace(db)
    for side in ("-wal", "-shm"):
        db.with_name(db.name + side).unlink(missing_ok=True)
    conn = sqlite3.connect(db)
    try:
        return conn.execute("SELECT count(*) FROM trades").fetchone()[0]
    finally:
        conn.close()


class Snapshot:
    def __init__(self, group: str, names: list[str], state: Path):
        self.enabled = os.environ.get("GITHUB_ACTIONS") == "true"
        self.group, self.names, self.state = group, names, state
        self.repo = Path(os.environ.get("GITHUB_WORKSPACE", "."))
        self.tree = Path(f"/tmp/forward-{group}")
        self.digests: dict[str, str] = {}

    def push(self) -> None:
        if not self.enabled:
            return
        try:
            changed = []
            tmp = Path(f"/tmp/snap-{self.group}")
            tmp.mkdir(exist_ok=True)
            for name in self.names:
                src = self.state / f"{name}.sqlite"
                if not src.exists():
                    continue
                # The container user owns the database and its -wal/-shm files.
                subprocess.run(["sudo", "-n", "chmod", "-R", "a+rwX", str(self.state)], capture_output=True)
                copy = tmp / f"{name}.sqlite"
                _copy_db(src, copy)
                digest = _trades_digest(copy)
                if self.digests.get(name) == digest:
                    continue
                self.digests[name] = digest
                changed.append(name)
            if not changed:
                return
            for attempt in range(5):
                _git("fetch", "--depth=1", "origin", BRANCH, cwd=self.repo)
                if self.tree.exists():
                    _git("worktree", "remove", "--force", str(self.tree), cwd=self.repo, check=False)
                _git("worktree", "add", "--detach", str(self.tree), "FETCH_HEAD", cwd=self.repo)
                (self.tree / "state").mkdir(exist_ok=True)
                for name in changed:
                    (self.tree / "state" / f"{name}.sqlite").write_bytes((tmp / f"{name}.sqlite").read_bytes())
                _git("config", "user.name", "github-actions[bot]", cwd=self.tree)
                _git("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com", cwd=self.tree)
                _git("add", "state", cwd=self.tree)
                if _git("diff", "--cached", "--quiet", cwd=self.tree, check=False).returncode == 0:
                    return
                _git("commit", "-qm", f"Live-Stand {self.group}: {', '.join(changed)}", cwd=self.tree)
                if _git("push", "origin", f"HEAD:refs/heads/{BRANCH}", cwd=self.tree, check=False).returncode == 0:
                    print(f"Live-Stand gepusht: {changed}", flush=True)
                    # Rewrite the report now instead of waiting for a schedule.
                    subprocess.run(["gh", "workflow", "run", "freqtrade-report.yml", "--ref", "main",
                                    "-R", os.environ.get("GITHUB_REPOSITORY", "")], capture_output=True)
                    return
            print("::warning::Live-Stand konnte nicht gepusht werden (5 Versuche).", flush=True)
        except Exception as error:  # never stop the bots because of a snapshot
            print(f"::warning::Live-Stand fehlgeschlagen: {error}", flush=True)
