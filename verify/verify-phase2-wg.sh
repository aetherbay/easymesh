#!/usr/bin/env bash
set -euo pipefail

SSH_HOST="${1:-my-cloud}"
echo "==> [Phase 2] Checking WireGuard interface & IP forwarding on $SSH_HOST..."
ssh "$SSH_HOST" '
  set -e
  echo "ip_forward = $(sysctl -n net.ipv4.ip_forward)"
  wg show wg0
'
echo "==> Phase 2 verification complete. Confirm latest handshake > 0 after toggling WireGuard on mobile."
