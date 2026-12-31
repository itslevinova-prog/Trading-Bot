import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from engine import new_state
from run import load, save

SCRIPT = Path(__file__).resolve().parents[1] / "state-branch.sh"


def command(directory, *args, **env):
    return subprocess.run(args, cwd=directory, check=True, capture_output=True, text=True,
                          env=os.environ | env).stdout.strip()


class StateBranchTests(unittest.TestCase):
    def test_worktree_creates_and_restores_a_separate_state_branch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            remote = root / "remote.git"
            source = root / "source"
            source.mkdir()
            private = root / "private.git"
            store = {"RESULTS_REMOTE": str(private), "RESULTS_TOKEN": "test-token-not-real"}
            command(root, "git", "init", "--bare", str(remote))
            command(root, "git", "init", "--bare", str(private))
            command(source, "git", "init", "-b", "main")
            command(source, "git", "remote", "add", "origin", str(remote))
            (source / "source.txt").write_text("Source code")
            command(source, "git", "add", "source.txt")
            command(
                source, "git", "-c", "user.name=Example Bot", "-c", "user.email=bot@example.com",
                "commit", "-m", "Source",
            )
            head = command(source, "git", "rev-parse", "HEAD")
            state = new_state()
            state["last_check"] = 1_800_000_000

            first = root / "first"
            command(source, "bash", str(SCRIPT), "prepare", str(first), **store)
            save(first / "copy-bot", state)
            command(source, "bash", str(SCRIPT), "publish", str(first), **store)
            self.assertEqual(command(source, "git", "rev-parse", "HEAD"), head)
            self.assertEqual(command(
                private, "git", "ls-tree", "-r", "--name-only", "copy-bot-state",
            ).splitlines(), ["copy-bot/REPORT.md", "copy-bot/state.json"])

            second = root / "second"
            command(source, "bash", str(SCRIPT), "prepare", str(second), **store)
            self.assertEqual(load(second / "copy-bot"), state)
            state["last_check"] += 300
            save(second / "copy-bot", state)
            command(source, "bash", str(SCRIPT), "publish", str(second), **store)
            self.assertEqual(command(private, "git", "rev-list", "--count", "copy-bot-state"), "2")
