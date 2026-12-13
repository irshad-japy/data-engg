#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export SPARK_LOCAL_IP=127.0.0.1
mkdir -p reports
if [[ ${1:-all} == all ]]; then
 for n in $(seq 1 45); do uv run solutions/pyspark_lab.py "$n" 2>&1 | tee "reports/pyspark_${n}.log"; done
else uv run solutions/pyspark_lab.py "$1" 2>&1 | tee "reports/pyspark_$1.log"; fi
