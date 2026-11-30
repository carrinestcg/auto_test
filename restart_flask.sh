#!/usr/bin/env bash
# 在機器上執行：./restart_flask.sh
# 會 pull main、停掉舊 Flask、再用 nohup 開起來。
# 只要重開、不要 pull：./restart_flask.sh --no-pull
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
PORT="${FLASK_PORT:-9831}"
PY="${PYTHON:-python3}"

if [[ "${1:-}" != "--no-pull" ]]; then
  git pull --ff-only origin main
fi

if command -v lsof >/dev/null 2>&1; then
  lsof -ti "tcp:${PORT}" | xargs kill 2>/dev/null || true
fi
pkill -f "[p]ython.*python_flask.py" 2>/dev/null || true
sleep 1

nohup "$PY" python_flask.py >> flask.log 2>&1 &
echo "Flask pid=$!  port=${PORT}  log=${ROOT}/flask.log"
