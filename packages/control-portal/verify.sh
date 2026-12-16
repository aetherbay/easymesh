#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-https://portal.ecs.example.com}"

echo "==> [control-portal] 1. Checking /healthz on ${BASE_URL}..."
curl -fsS --max-time 6 "${BASE_URL}/healthz" && echo ""

echo "==> [control-portal] 2. Confirming unauthenticated /api/overview returns 401..."
CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 6 "${BASE_URL}/api/overview")
if [[ "$CODE" != "401" ]]; then
  echo "  [FAIL] Expected 401 Unauthorized, got ${CODE}"
  exit 1
fi
echo "  [OK] Auth gate strictly enforced (HTTP 401)"
echo "==> control-portal verification complete."
