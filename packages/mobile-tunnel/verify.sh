#!/usr/bin/env bash
set -euo pipefail

SSH_HOST="${1:-my-cloud}"
WG_CONTAINER="${2:-home-mesh-wireguard-1}"

echo "==> [mobile-tunnel] Checking WireGuard status on ${SSH_HOST} (${WG_CONTAINER})..."
ssh "$SSH_HOST" "docker exec ${WG_CONTAINER} wg show"
echo "==> Confirm 'latest handshake' updates after toggling mobile VPN."
