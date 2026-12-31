#!/usr/bin/env bash
# Keeps the paper state and report of one bot on a branch of the owner's private results repository.
# Usage: private-state.sh prepare|publish <dir> <bot dir> <commit label> <file>...
# RESULTS_TOKEN may only reach that repository. It is never written to disk or printed.
# Without it nothing is stored: results must not fall back to this public repository.
set -euo pipefail

command=$1
target=$2
bot=$3
label=$4
shift 4
branch=$bot-state
ref="refs/heads/$branch"
remote=${RESULTS_REMOTE:-https://github.com/itslevinova-prog/lab-results.git}

if [[ -z ${RESULTS_TOKEN:-} ]]; then
  echo "RESULTS_TOKEN fehlt: Ergebnisse werden nicht öffentlich gespeichert, Abbruch." >&2
  exit 1
fi
export RESULTS_TOKEN GIT_TERMINAL_PROMPT=0

private_git() {
  # shellcheck disable=SC2016  # the helper reads the variable itself, so the token is no argument
  git -c credential.helper= \
    -c credential.helper='!f() { test "$1" = get && echo username=x-access-token && echo "password=$RESULTS_TOKEN"; }; f' "$@"
}

case "$command" in
  prepare)
    git init -q "$target"
    git -C "$target" remote add origin "$remote"
    # Always inside $target: the checkout of this repository adds its own login header for github.com.
    if private_git -C "$target" ls-remote --exit-code --heads origin "$ref" >/dev/null; then
      private_git -C "$target" fetch -q --no-tags --depth=1 origin "$ref"
      git -C "$target" checkout -q --detach FETCH_HEAD
      test -s "$target/$bot/state.json"
    else
      status=$?
      if [[ $status != 2 ]]; then
        exit "$status"
      fi
      git -C "$target" checkout -q --orphan "$branch"
      # First run only: carry on with the state of the former public branch.
      if git ls-remote --exit-code --heads origin "$ref" >/dev/null; then
        git fetch -q --no-tags --depth=1 origin "$ref"
        git archive FETCH_HEAD "$bot" | tar -x -C "$target"
        test -s "$target/$bot/state.json"
      else
        status=$?
        if [[ $status != 2 ]]; then
          exit "$status"
        fi
      fi
    fi
    ;;
  publish)
    cd "$target"
    git add -- "${@/#/$bot/}"
    if ! git diff --cached --quiet; then
      git config user.name "itslevinova-prog"
      git config user.email "353031426+itslevinova-prog@users.noreply.github.com"
      git commit -qm "$label: Paper-Stand sichern"
    fi
    for attempt in 1 2 3; do
      if private_git push -q origin "HEAD:$ref"; then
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
