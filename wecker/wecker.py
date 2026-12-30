"""Start the paper bots on time. GitHub delays or drops cron events of this repo by hours.

Every minute: start a bot whose latest planned time has passed without a run, and
restart a self-chaining bot whose chain broke. Paper only, standard library only.
"""
import argparse
import json
import os
import subprocess
import time
from datetime import datetime, timedelta, timezone

WEEKDAYS = range(5)
DAILY = range(7)
# workflow -> planned times in UTC (hour, minute, weekdays)
PLAN = {
    "mix-bot.yml": [(0, 19, DAILY), (6, 19, DAILY), (12, 19, DAILY), (17, 19, DAILY), (21, 37, WEEKDAYS)],
    "trend-bot.yml": [(2, 6, DAILY), (10, 6, DAILY), (18, 6, DAILY), (21, 47, WEEKDAYS)],
    "claude-bot.yml": [(8, 7, DAILY), (9, 7, DAILY), (9, 47, DAILY), (15, 7, DAILY)],
    "tiktok-strategy.yml": [(8, 7, WEEKDAYS), (9, 7, WEEKDAYS), (12, 17, WEEKDAYS)],
    "ldn-nq.yml": [(6, 41, WEEKDAYS), (21, 23, WEEKDAYS)],
}
# These start their own next run; only a broken chain needs help.
CHAINS = ("stock-bot.yml", "copy-bot.yml")
LOOKBACK = timedelta(hours=12)
COOLDOWN = timedelta(minutes=10)
CHAIN_GAP = timedelta(minutes=10)
ATTEMPTS = 3


def when(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def latest_target(times, now):
    """Latest planned time that has passed within the lookback, else None."""
    found = []
    for back in (0, 1):
        day = now - timedelta(days=back)
        for hour, minute, weekdays in times:
            target = day.replace(hour=hour, minute=minute, second=0, microsecond=0)
            if target.weekday() in weekdays and now - LOOKBACK <= target <= now:
                found.append(target)
    return max(found, default=None)


def planned_run_missing(times, runs, now):
    target = latest_target(times, now)
    if target is None:
        return False
    # A run that is still going counts: it covers the time or is followed by the next check.
    if any(run["status"] != "completed" for run in runs):
        return False
    since = [run for run in runs if when(run["createdAt"]) >= target]
    if any(run["conclusion"] == "success" for run in since):
        return False
    return len(since) < ATTEMPTS


def chain_broken(runs, now):
    if not runs or any(run["status"] != "completed" for run in runs):
        return False
    last = max(runs, key=lambda run: when(run["createdAt"]))
    if last["conclusion"] == "cancelled":  # stopped by hand: leave it stopped
        return False
    recent = [run for run in runs if now - when(run["createdAt"]) < timedelta(hours=1)]
    ended = max(when(run["updatedAt"]) for run in runs)
    return now - ended >= CHAIN_GAP and len(recent) < ATTEMPTS


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, timeout=60).stdout


def list_runs(repo, workflow):
    fields = "createdAt,updatedAt,status,conclusion,event"
    runs = json.loads(gh("run", "list", "-R", repo, "-w", workflow, "-b", "main", "-L", "20", "--json", fields))
    return [run for run in runs if run["event"] != "pull_request"]


def start(repo, workflow):
    gh("workflow", "run", workflow, "-R", repo, "--ref", "main")


def check(repo, now, started, runs_of=list_runs, launch=start):
    for workflow in (*PLAN, *CHAINS):
        if workflow in started and now - started[workflow] < COOLDOWN:
            continue
        try:
            runs = runs_of(repo, workflow)
            due = planned_run_missing(PLAN[workflow], runs, now) if workflow in PLAN else chain_broken(runs, now)
            if due:
                started[workflow] = now
                launch(repo, workflow)
                print(f"{now:%d.%m. %H:%M} UTC: {workflow} gestartet", flush=True)
        except (subprocess.SubprocessError, OSError, ValueError, KeyError) as error:
            detail = (getattr(error, "stderr", "") or str(error)).strip()[:200]
            print(f"{now:%d.%m. %H:%M} UTC: {workflow} nicht geprüft: {detail}", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--duration", type=int, default=0, help="seconds to keep checking; 0 = once")
    args = parser.parse_args()
    repo, started, stop = os.environ["GITHUB_REPOSITORY"], {}, time.monotonic() + args.duration
    while True:
        check(repo, datetime.now(timezone.utc), started)
        if time.monotonic() >= stop:
            return
        time.sleep(60)


if __name__ == "__main__":
    main()
