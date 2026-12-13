#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
command -v uv >/dev/null || { echo 'Install uv first.' >&2; exit 1; }
uv python install 3.12
uv sync
uv run --no-sync python -c 'import sys; print(sys.version); print(sys.executable)'
