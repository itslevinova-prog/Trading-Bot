#!/usr/bin/env bash
set -euo pipefail
exec bash "$(dirname "$0")/../scripts/private-state.sh" "$1" "$2" trend-bot 'Trend-Bot' state.json REPORT.md
