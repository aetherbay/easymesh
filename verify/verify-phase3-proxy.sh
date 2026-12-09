#!/usr/bin/env bash
set -euo pipefail

MIHOMO_BIN="${MIHOMO_BIN:-mihomo}"
CONFIG_PATH="${1:-./templates/phase3-proxy/mihomo-unified.example.yaml}"

echo "==> [Phase 3] Validating Mihomo config syntax..."
if command -v "$MIHOMO_BIN" >/dev/null 2>&1; then
  "$MIHOMO_BIN" -t -f "$CONFIG_PATH"
  echo "  [OK] Mihomo config syntax valid"
else
  echo "  [WARN] mihomo binary not found in PATH; skipping syntax check"
fi

echo "==> [Phase 3] Testing outbound connectivity via http://www.gstatic.com/generate_204..."
CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 6 "http://www.gstatic.com/generate_204" || true)
if [[ "$CODE" == "204" ]]; then
  echo "  [OK] Outbound proxy healthy (HTTP 204)"
else
  echo "  [FAIL] Expected HTTP 204, got '$CODE'"
  exit 1
fi
