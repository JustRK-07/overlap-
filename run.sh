#!/bin/bash
# run.sh — start the overlay web app on http://localhost:8000
#
#   ./run.sh                  → http://localhost:8000
#   PORT=8765 ./run.sh        → http://localhost:8765
#   HOST=0.0.0.0 ./run.sh     → reachable from other machines (there is no login)
#
# The README documents the PORT override — it used to be ignored, and the
# port was hard-coded to 8000.
set -e
cd "$(dirname "$0")"
exec python3 -m uvicorn app:app \
    --host "${HOST:-127.0.0.1}" \
    --port "${PORT:-8000}" \
    --reload
