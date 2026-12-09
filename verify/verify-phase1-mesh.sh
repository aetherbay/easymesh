#!/usr/bin/env bash
set -euo pipefail

DOMAIN="${1:-mymesh.arpa}"
GATEWAY="${2:-10.88.0.1}"

echo "==> [Phase 1] Checking EasyTier gateway ping ($GATEWAY)..."
ping -c 2 -W 2 "$GATEWAY" >/dev/null
echo "  [OK] Gateway reachable"

echo "==> [Phase 1] Checking CoreDNS resolution for $DOMAIN via $GATEWAY..."
RESOLVED=$(dig +short @"$GATEWAY" "$DOMAIN" | head -n1)
if [[ "$RESOLVED" != "$GATEWAY" ]]; then
  echo "  [FAIL] Expected $GATEWAY, got '$RESOLVED'"
  exit 1
fi
echo "  [OK] $DOMAIN -> $RESOLVED"

echo "==> [Phase 1] Checking Caddy HTTP response on http://$DOMAIN..."
CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 5 "http://$DOMAIN" || true)
echo "  [INFO] HTTP status: $CODE"
echo "==> Phase 1 verification complete."
