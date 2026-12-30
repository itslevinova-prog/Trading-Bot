#!/usr/bin/env bash
set -euo pipefail

command=$1
worktree=$2
branch=claude-bot-state
ref="refs/heads/$branch"

case "$command" in
  prepare)
    if git ls-remote --exit-code --heads origin "$ref" >/dev/null; then
      git fetch --no-tags --depth=1 origin "$ref"
      git worktree add --detach "$worktree" FETCH_HEAD
      test -s "$worktree/claude-bot/state.json"
    else
      status=$?
      if [[ $status != 2 ]]; then
        exit "$status"
      fi
      git worktree add --detach --no-checkout "$worktree" HEAD
      git -C "$worktree" switch --orphan "$branch"
    fi
    ;;
  publish)
    cd "$worktree"
    git add -- claude-bot/state.json claude-bot/market.json claude-bot/REPORT.md
    if git diff --cached --quiet; then
      exit 0
    fi
    git config user.name "itslevinova-prog"
    git config user.email "353031426+itslevinova-prog@users.noreply.github.com"
    git commit -qm 'Claude-Bot: Paper-Stand sichern'
    for attempt in 1 2 3; do
      if git push -q origin "HEAD:$ref"; then
        exit 0
      fi
      sleep "$((attempt * 5))"
    done
    exit 1
    ;;
  *)
    exit 2
    ;;
esac
