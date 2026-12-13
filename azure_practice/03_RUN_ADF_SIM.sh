#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p reports
uv run solutions/adf_sim.py | tee reports/adf_sim.log
