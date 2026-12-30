#!/usr/bin/env bash
set -euo pipefail

echo "Starting EcoVision AI backend on :8000..."
uvicorn backend.app.main:app --reload --port 8000 &
BACKEND_PID=$!

echo "Starting EcoVision AI frontend on :5173..."
(cd frontend && npm run dev) &
FRONTEND_PID=$!

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null || true" EXIT
wait
