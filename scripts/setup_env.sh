#!/usr/bin/env bash
# Rebuild the Python environment from pinned requirements (C.6).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m pip install -q -r requirements.txt
python3 -m pip install -q -e .
echo "environment ready"
