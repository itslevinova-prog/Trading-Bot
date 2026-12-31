import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

BOT = Path(__file__).resolve().parents[1]
SCRIPT = BOT / "state-branch.sh"
TOKEN = "test-token-not-real"


def git(cwd, *args):
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


class PrivateStateTest(unittest.TestCase):
    """Results go to the private repository only and carry on with the former public state."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.public, self.private, self.code = (self.root / name for name in ("public.git", "private.git", "code"))
        for bare in (self.public, self.private):
            git(self.root, "init", "-q", "--bare", str(bare))
        git(self.root, "init", "-q", str(self.code))
        git(self.code, "remote", "add", "origin", str(self.public))
        git(self.code, "config", "user.name", "test")
        git(self.code, "config", "user.email", "test@example.invalid")
        git(self.code, "checkout", "-q", "--orphan", "ldn-nq-state")
        (self.code / "ldn-nq").mkdir()
        (self.code / "ldn-nq/state.json").write_text('{"n": 1}')
        (self.code / "ldn-nq/REPORT.md").write_text("old")
        git(self.code, "add", ".")
        git(self.code, "commit", "-qm", "public state")
        self.before = git(self.code, "rev-parse", "HEAD")

    def script(self, command, target, token=TOKEN):
        env = {k: v for k, v in os.environ.items() if k != "RESULTS_TOKEN"} | {"RESULTS_REMOTE": str(self.private)}
        if token:
            env["RESULTS_TOKEN"] = token
        return subprocess.run(["bash", str(SCRIPT), command, str(target)], cwd=self.code, env=env,
                              capture_output=True, text=True)

    def test_state_moves_to_the_private_repository(self):
        git(self.code, "push", "-q", "origin", "HEAD:refs/heads/ldn-nq-state")
        first, second = self.root / "first", self.root / "second"
        self.assertEqual(self.script("prepare", first).returncode, 0)
        self.assertEqual(json.loads((first / "ldn-nq/state.json").read_text()), {"n": 1})
        (first / "ldn-nq/state.json").write_text('{"n": 2}')
        done = self.script("publish", first)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertNotIn(TOKEN, done.stdout + done.stderr)
        self.assertNotIn(TOKEN, (first / ".git/config").read_text())
        self.assertEqual(self.script("prepare", second).returncode, 0)
        self.assertEqual(json.loads((second / "ldn-nq/state.json").read_text()), {"n": 2})
        self.assertEqual(git(self.public, "rev-parse", "ldn-nq-state"), self.before)   # public branch untouched

    def test_without_token_nothing_is_stored(self):
        result = self.script("prepare", self.root / "state", token=None)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("RESULTS_TOKEN fehlt", result.stderr)

    def test_unreachable_private_repository_is_an_error_not_a_fresh_start(self):
        git(self.code, "push", "-q", "origin", "HEAD:refs/heads/ldn-nq-state")
        self.private.rename(self.root / "gone")
        self.assertNotEqual(self.script("prepare", self.root / "state").returncode, 0)


if __name__ == "__main__":
    unittest.main()
