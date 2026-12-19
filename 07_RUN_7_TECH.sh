#!/usr/bin/env bash
set -eu
cd -- "$(dirname -- "$0")"
uv run 7_tech_solns/practice.py "${1:-131}" "${2:-all}"
