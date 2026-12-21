"""Run one tournament group (all profiles of one strategy) as Freqtrade dry-run bots.

Usage: python3 tournament/run_group.py <group> <seconds>
Runs on the host (GitHub runner or local machine) and starts one container per
bot from the pinned image. State lives in user_data/tournament/state/.
"""

import json
import subprocess
import sys
import time
from datetime import UTC, datetime
from pathlib import Path

from bots import ROOT, bots
from snapshot import Snapshot, consolidate

STATE = ROOT / "user_data" / "tournament" / "state"
CONFIGS = ROOT / "user_data" / "tournament" / "configs"


def eliminated() -> set[str]:
    path = STATE / "eliminated.json"
    return set(json.loads(path.read_text())) if path.exists() else set()


def main() -> None:
    group, seconds = sys.argv[1], int(sys.argv[2])
    STATE.mkdir(parents=True, exist_ok=True)
    CONFIGS.mkdir(parents=True, exist_ok=True)
    members = [b for b in bots() if b["group"] == group and b["name"] not in eliminated()]
    # Write every config before the first container starts: the container user
    # may take over files in the shared volume.
    for bot in members:
        (CONFIGS / f"{bot['name']}.json").write_text(json.dumps(bot["overlay"], indent=1))
    for path in (STATE, CONFIGS, *CONFIGS.iterdir(), *STATE.iterdir()):
        path.chmod(0o777 if path.is_dir() else 0o666)
    started = []
    for bot in members:
        container = f"lab-{bot['name'].lower().replace('_', '')}"
        subprocess.run(["docker", "rm", "-f", container], capture_output=True)
        cmd = ["docker", "compose", "run", "-d", "--no-deps", "--name", container,
               "--entrypoint", "freqtrade", bot.get("service", "lab"), "trade",
               "--userdir", "/freqtrade/user_data",
               "--config", "/freqtrade/user_data/config.base.json",
               "--config", f"/freqtrade/user_data/tournament/configs/{bot['name']}.json",
               "--strategy", bot["strategy"],
               "--db-url", f"sqlite:////freqtrade/user_data/tournament/state/{bot['name']}.sqlite",
               "--logfile", f"/freqtrade/user_data/tournament/state/{bot['name']}.log"]
        subprocess.run(cmd, cwd=ROOT, check=True)
        started.append(container)
        time.sleep(20)  # stagger startup downloads
    start = datetime.now(UTC)
    print(f"{len(started)} Bots gestartet: {started}", flush=True)
    time.sleep(min(120, seconds))
    alive = subprocess.run(["docker", "ps", "--format", "{{.Names}}"], capture_output=True, text=True).stdout.split()
    if started and not any(c in alive for c in started):
        for container in started:
            logs = subprocess.run(["docker", "logs", "--tail", "30", container], capture_output=True, text=True)
            print(f"--- {container}\n{logs.stdout[-3000:]}{logs.stderr[-3000:]}", flush=True)
        raise SystemExit("Alle Bots sind direkt nach dem Start beendet worden.")
    snapshot = Snapshot(group, [b["name"] for b in members], STATE)
    deadline = time.time() + seconds
    while time.time() < deadline:
        time.sleep(min(300, max(1, deadline - time.time())))
        snapshot.push()  # new trades reach the live report within minutes
        running = subprocess.run(["docker", "ps", "--format", "{{.Names}}"], capture_output=True, text=True).stdout.split()
        missing = [c for c in started if c not in running]
        if missing:
            print(f"::warning::Bots beendet: {missing}", flush=True)
    for container in started:
        subprocess.run(["docker", "stop", "-t", "90", container], capture_output=True)
        logs = subprocess.run(["docker", "logs", "--tail", "15", container], capture_output=True, text=True)
        print(f"--- {container}\n{logs.stdout[-2000:]}{logs.stderr[-2000:]}", flush=True)
    # The container user may own the state files now; on GitHub runners sudo is
    # passwordless, locally this silently does nothing.
    subprocess.run(["sudo", "-n", "chmod", "-R", "a+rwX", str(STATE)], capture_output=True)
    # Freqtrade writes in WAL mode: fold the -wal file into each database, or
    # the next run starts from an empty database and every trade is lost.
    for bot in members:
        db = STATE / f"{bot['name']}.sqlite"
        if db.exists():
            print(f"{bot['name']}: {consolidate(db)} Trades gesichert", flush=True)
    with (STATE / f"coverage-{group}.jsonl").open("a") as handle:
        handle.write(json.dumps({"start": start.isoformat(), "end": datetime.now(UTC).isoformat(),
                                 "bots": [b["name"] for b in members]}) + "\n")


if __name__ == "__main__":
    main()
