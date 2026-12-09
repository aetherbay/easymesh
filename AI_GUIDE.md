# EasyMesh AI Execution Guide

This document is written specifically for AI coding assistants (Claude Code, Codex, Cursor, Antigravity, etc.) helping a user deploy their own EasyMesh stack.

## Execution Workflow

Follow these steps strictly in order. **Never skip verification between phases.**

### Step 0 — Discovery & Topology Interview
Before writing any config or running remote commands, ask the user for:
1. **Cloud Relay**: VPS/ECS public IP, SSH alias/user, OS (Ubuntu/Debian recommended), Docker availability.
2. **Intranet Domain**: Preferred local suffix (recommend `*.home.arpa` or `*.<brand>.arpa` per RFC 8375).
3. **Devices**: Hostnames and OS of computers/NAS for EasyTier (`10.88.0.x`), and mobile devices for WireGuard (`10.88.2.x`).
4. **Internal Services**: Which local web services they want behind Caddy (`service.host.<domain>`).
5. **Proxy Providers** *(Phase 3)*: Number of subscriptions (collect URLs into `.env` ONLY — never echo full tokens in logs or commit them).

Generate a gitignored `topology.yaml` (based on `topology.example.yaml`) and `.env` (based on `templates/phase3-proxy/.env.example`).

---

### Phase 1 — EasyTier Mesh + CoreDNS + Caddy
1. Deploy EasyTier on the cloud relay (`10.88.0.1`) and at least one workstation (`10.88.0.2`) using `templates/phase1-mesh/docker-compose.example.yml`.
2. Deploy CoreDNS (`templates/phase1-mesh/Corefile.example`) bound to `10.88.0.1:53` (and `10.88.2.1:53` after Phase 2) so `*.<intranet_domain>` resolves to `10.88.0.1`.
3. Deploy Caddy (`templates/phase1-mesh/Caddyfile.example`) bound ONLY to mesh/WG interfaces (NOT public `0.0.0.0:80` unless intentionally authenticated).
4. **Verify**: Run `verify/verify-phase1-mesh.sh` to confirm peer ping, DNS resolution, and Caddy HTTP 200.

---

### Phase 2 — WireGuard Mobile Gateway
1. Generate server and peer keypairs on the cloud relay (`wg genkey | tee private | wg pubkey > public`). Store keys with `chmod 600`.
2. Enable IPv4 forwarding (`net.ipv4.ip_forward=1`) and configure NAT/masquerade between `wg0` (`10.88.2.0/24`) and EasyTier (`10.88.0.0/24`) as shown in `templates/phase2-wireguard/wg0-server.example.conf`.
3. Open UDP `51820` on the cloud firewall.
4. Generate mobile `.conf` + QR code (`qrencode -t ansiutf8 < mobile.conf`) with `AllowedIPs = 10.88.0.0/16` (split-tunnel! Do NOT hijack `0.0.0.0/0` so mobile internet stays fast and compatible with proxy apps).
5. **Verify**: Run `verify/verify-phase2-wg.sh` and confirm handshake + `http://<service>.<domain>` loads on mobile over 5G.

---

### Phase 3 — Sub-Store + Unified Mihomo Profiles
1. Deploy Sub-Store via `templates/phase3-proxy/sub-store-compose.example.yml`.
   - Bind container port to `0.0.0.0:3001` internally, published ONLY to `127.0.0.1:13001` on the host.
   - Expose the admin UI ONLY via Caddy on the internal mesh domain (`sub.ecs.<domain>`).
   - Optionally expose a dedicated read-only subscription pull port (`:19787`) protected by two distinct tokens:
     - `SUB_PULL_TOKEN`: Full personal profile (includes intranet DNS & routes).
     - `SUB_SHARE_TOKEN`: Locked strictly to a pure-airport collection with zero internal routes.
2. Generate unified Mihomo configs (`templates/phase3-proxy/mihomo-unified.example.yaml`) with:
   - `nameserver-policy` pointing `+.mymesh.arpa` to `10.88.0.1:53`
   - `DIRECT` rules for `DOMAIN-SUFFIX,mymesh.arpa` and `IP-CIDR,10.88.0.0/16,no-resolve`
   - Clean policy groups (`Daily` vs `AI-Route`)
3. Always validate with `mihomo -t -f <candidate.yaml>` before hot-reloading, and keep an automatic rollback backup.
4. **Verify**: Run `verify/verify-phase3-proxy.sh`.

---

## Hard-Won Gotchas (MANDATORY RULES)

Every item below was hit in real production deployments. Follow them strictly:

1. **Mobile `fake-ip-filter` Trap**:
   - On iOS/Android proxy clients running alongside WireGuard or Fake-IP DNS, **do NOT blindly put `+.mymesh.arpa` in `fake-ip-filter` if the mobile client does not route raw UDP/53 directly to `10.88.0.1`** — test both DNS resolution and HTTP reachability on real mobile 5G before finalizing! Conversely, on desktop Mihomo with EasyTier active, `nameserver-policy: {"+.mymesh.arpa": "10.88.0.1:53"}` + `fake-ip-filter` works cleanly.
2. **Sub-Store Provider User-Agent (`422 NO_COMPATIBLE_NODES`)**:
   - Some proxy providers return empty or incompatible formats for default Sub-Store UA. Explicitly set `ua: "mihomo/2.0.0"` on those subscriptions in Sub-Store.
3. **Avoid 4-Byte Emojis in Mihomo Policy Group Names**:
   - Certain Mihomo API endpoints / broker layers return HTTP `400` when URL-encoding or JSON-parsing 4-byte emoji characters in proxy group names. Use clean ASCII or CJK names (e.g. `Daily`, `AI-Route`, `日常上网`, `AI 专线`).
4. **Caddy Reverse Proxy 403 on Origin/CSRF Checks**:
   - Some internal web apps reject requests when `Host`/`Origin`/`Referer` differ from `localhost`. In Caddy, explicitly rewrite `header_up Host`, `header_up Origin`, and `header_up Referer` when proxying such apps.
5. **Container Loopback Binding**:
   - Inside Docker, services must listen on `0.0.0.0:<port>` (not `127.0.0.1:<port>`) so Docker port publishing `127.0.0.1:13001:3001` works on the host.
6. **Zero Secrets in Git**:
   - Never print full API keys, WireGuard private keys, or subscription URLs with tokens to chat logs or commit them to Git. Always mask secrets when verifying.
