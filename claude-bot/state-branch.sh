#!/usr/bin/env bash
set -euo pipefail
exec bash "$(dirname "$0")/../scripts/private-state.sh" "$1" "$2" claude-bot 'Claude-Bot' state.json market.json REPORT.md
