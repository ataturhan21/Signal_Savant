#!/usr/bin/env bash
# 1-command start: calculates the signal and draws the chart on made-up prices. No Telegram token, no exchange.
# Needs uv (https://docs.astral.sh/uv/), which fetches Python and the pinned packages itself.
set -euo pipefail
cd "$(dirname "$0")"
command -v uv >/dev/null || { echo "Install uv first: https://docs.astral.sh/uv/getting-started/installation/" >&2; exit 1; }
exec uv run --no-project --python 3.10 --with numpy==1.26.4 --with pandas==2.2.3 --with addict==2.4.0 --with plotly==5.18.0 \
  --with kaleido==0.2.1 python demo.py "$@"
