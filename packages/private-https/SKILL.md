---
name: easymesh-private-https
description: Configure Caddy private-interface reverse proxy and automated acme.sh DNS-01 wildcard Let's Encrypt certificates for zero-exposure intranet green-lock HTTPS.
---

# `private-https` Skill

## Workflow

1. **Choose Domain Mode**
   - **Recommended (`wildcard-dns01`)**: User owns a domain (e.g. `example.com`) with DNS API access (Cloudflare / Aliyun DNS / DNSPod). Point intranet wildcard A records (`*.ecs`, `*.mac`, `*.nas`) to the relay's mesh IP (`10.88.1.10`) and/or map them in Mihomo `hosts`.
   - **No-domain (`local-arpa`)**: Use `Corefile.example` (`*.mymesh.arpa -> 10.88.1.10`) bound strictly to the mesh IP.

2. **Issue & Auto-Renew Wildcard Cert (`acme-dns01.example.sh`)**
   - Store DNS API keys strictly in a `chmod 600` `.acme.env` file on the relay (never in Git).
   - Install fullchain + key into `./certs/` mounted read-only into Caddy, with `--reloadcmd "docker restart <caddy_container>"`.

3. **Configure Caddy (`Caddyfile.example`)**
   - Enforce `bind 10.88.1.10` on ALL internal site blocks.
   - **Reverse-Proxy WebSocket/Origin Gotcha**: For backends that validate `same_origin` while listening on plain HTTP behind HTTPS Caddy, explicitly set `header_up Origin http://{host}` so WebSocket terminals and POST requests are not rejected with `403` / `4401`.
   - For SSE / streaming apps (AI proxies, IDEs), set `flush_interval -1`.

4. **Verify**
   - Run `bash packages/private-https/verify.sh https://home.example.com` and verify strict TLS chain (`curl` without `-k`), HTTP→HTTPS redirect, and zero public port 80/443 exposure.
