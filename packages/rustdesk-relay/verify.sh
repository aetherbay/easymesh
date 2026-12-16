#!/usr/bin/env bash
set -euo pipefail

echo "[1/3] Checking RustDesk containers..."
docker ps --format '{{.Names}} {{.Status}}' | grep -E 'hbbs|hbbr'

echo "[2/3] Checking listening ports (21116/21117)..."
if command -v ss >/dev/null 2>&1; then
  ss -tulnp | grep -E ':21116|:21117'
else
  netstat -tuln | grep -E ':21116|:21117'
fi

echo "[3/3] Checking mandatory public key (./rustdesk-data/id_ed25519.pub)..."
test -s ./rustdesk-data/id_ed25519.pub
echo "Public Key: $(cat ./rustdesk-data/id_ed25519.pub)"
echo "PASS: rustdesk-relay verification succeeded."
