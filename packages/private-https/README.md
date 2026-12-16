# Package 04 · `private-https` (Zero-Exposure Green-Lock Intranet HTTPS)

> **Requires**: `packages/mesh-core` · **Optional**: Your own domain (for real browser-trusted wildcard TLS)

Gives every self-hosted internal app (`home`, `t3.mac`, `api.mac`, `ui.nas`, ...) a clean domain with **browser-native green-lock HTTPS** across all devices — **without installing any self-signed root CA** and **without opening public ports 80/443**.

## How It Works
1. **`acme.sh` + DNS-01** issues a multi-wildcard Let's Encrypt EC-384 certificate (`example.com`, `*.example.com`, `*.mac.example.com`, `*.nas.example.com`) using DNS API tokens — zero public HTTP challenge required.
2. **Caddy** uses `bind 10.88.1.10` on every intranet site block so internal services are physically unreachable from the public internet.
3. **Zero-domain fallback**: If you don't own a domain, pair `Corefile.example` (`*.mymesh.arpa`) with Caddy's HTTP/local-CA blocks.

> **Mainland China Cloud Note**: Pure intranet traffic inside EasyTier/WireGuard tunnels never hits the datacenter's public HTTP/HTTPS ICP filter. However, if you point any subdomain directly to a mainland VPS public IP for public HTTP/HTTPS access, complete ICP filing first so datacenter SNI inspection does not TCP-reset connections.
