#!/usr/bin/env bash
set -euo pipefail

SSH_HOST="${1:-my-cloud}"
RELAY_MESH_IP="${2:-10.88.1.10}"

echo "==> [mesh-core] 1. Checking EasyTier peers on ${SSH_HOST}..."
ssh "$SSH_HOST" 'docker exec easymesh-core-easytier-1 easytier-cli -p 127.0.0.1:15888 peer'

echo "==> [mesh-core] 2. Checking EasyTier routes on ${SSH_HOST}..."
ssh "$SSH_HOST" 'docker exec easymesh-core-easytier-1 easytier-cli -p 127.0.0.1:15888 route'

echo "==> [mesh-core] 3. Pinging relay mesh IP (${RELAY_MESH_IP})..."
ping -c 2 -W 2 "$RELAY_MESH_IP" >/dev/null && echo "  [OK] Relay ${RELAY_MESH_IP} reachable"
echo "==> mesh-core verification complete."
