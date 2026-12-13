#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
uv run solutions/sql_lab.py "${1:-all}"
