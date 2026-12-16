#!/usr/bin/env bash
set -euo pipefail

MESH_IP="${WORKSTATION_MESH_IP:-10.88.1.2}"
PORT="${T3_PORT:-3773}"
HTTPS_URL="${T3_HTTPS_URL:-}"

echo "[1/3] Checking local T3 Code backend (127.0.0.1:${PORT})..."
curl -fsS -o /dev/null --max-time 3 "http://127.0.0.1:${PORT}/"
echo "  OK: local T3 Code backend responded."

echo "[2/3] Checking mesh-bound socat forwarder (${MESH_IP}:${PORT})..."
curl -fsS -o /dev/null --max-time 3 "http://${MESH_IP}:${PORT}/"
echo "  OK: mesh forwarder reachable on ${MESH_IP}:${PORT}."

if [ -n "$HTTPS_URL" ]; then
  echo "[3/3] Checking private HTTPS endpoint (${HTTPS_URL})..."
  curl -fsS -o /dev/null --max-time 5 "${HTTPS_URL}"
  echo "  OK: private green-lock HTTPS responded."
else
  echo "[3/3] Skipping HTTPS check (set T3_HTTPS_URL=https://t3.mac.example.com to verify)."
fi

echo "PASS: remote-dev verification succeeded."
