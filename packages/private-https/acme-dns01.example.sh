#!/usr/bin/env bash
# Automated DNS-01 multi-wildcard Let's Encrypt issuance & Caddy reload hook
# Run on your cloud relay after creating /opt/network-infra/.acme.env (chmod 600)
set -euo pipefail

DOMAIN="${1:?Usage: $0 example.com [dns_cf|dns_ali|dns_dp]}"
DNS_PROVIDER="${2:-dns_cf}"
CERT_DIR="${CERT_DIR:-/opt/network-infra/certs}"
CADDY_CONTAINER="${CADDY_CONTAINER:-home-mesh-caddy-1}"

# Load provider API credentials (e.g., CF_Token or Ali_Key/Ali_Secret) from chmod 600 file
source /opt/network-infra/.acme.env

mkdir -p "$CERT_DIR"
~/.acme.sh/acme.sh --set-default-ca --server letsencrypt
~/.acme.sh/acme.sh --issue --dns "$DNS_PROVIDER" --keylength ec-384 \
  -d "$DOMAIN" \
  -d "*.$DOMAIN" \
  -d "*.ecs.$DOMAIN" \
  -d "*.mac.$DOMAIN" \
  -d "*.nas.$DOMAIN"

~/.acme.sh/acme.sh --install-cert -d "$DOMAIN" --ecc \
  --fullchain-file "${CERT_DIR}/domain.fullchain.pem" \
  --key-file "${CERT_DIR}/domain.key.pem" \
  --reloadcmd "docker restart ${CADDY_CONTAINER}"

echo "Wildcard cert installed to ${CERT_DIR} with auto-renewal enabled."
