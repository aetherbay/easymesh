#!/usr/bin/env bash
set -euo pipefail

TARGET_URL="${1:-https://home.example.com}"
CERT_FILE="${2:-/opt/network-infra/certs/domain.fullchain.pem}"

echo "==> [private-https] 1. Strict TLS check (no -k) on ${TARGET_URL}..."
CODE=$(curl -s -o /dev/null -w "%{http_code}" --max-time 6 "$TARGET_URL")
echo "  [OK] Strict TLS succeeded (HTTP ${CODE})"

if [[ -f "$CERT_FILE" ]]; then
  echo "==> [private-https] 2. Certificate expiry & SANs:"
  openssl x509 -in "$CERT_FILE" -noout -dates -ext subjectAltName | head -n 8
fi
echo "==> private-https verification complete."
