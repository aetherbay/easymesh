# AI Collaboration Protocol, Platform Rules & Categorized Gotchas

## Placement first

Start with README.md and choose solo, lan, overlay, public-home or hybrid from examples/. Record only selected services in private/site.json and run python3 plan.py private/site.json. The planner makes no network changes. For static navigation alone, generate --home private/index.html and stop. For LAN or managed overlay access, verify the actual service from an authorized client and deny an unauthorized client. Do not install a public gateway or require a VPS for these paths. Check reachability per protocol and IP family before assigning a self-hosted public role. Keep management private. For migrations, back up, test a separate endpoint, switch once, and document rollback.

The remaining package-specific rules apply only to the original self-hosted recipes. VPS means a suitable reachable host. Mobile single-tunnel requirements apply to combined proxy and private access in those recipes.


This document defines safety rules, hardware/platform boundaries, and battle-tested gotchas that any AI assistant MUST enforce when deploying EasyMesh packages.

## 1. Golden Rules for AI Agents

1. **Respect Hardware & Package Boundaries**:
   - Check whether the user has a **public VPS** and/or an **always-on workstation**.
   - Only deploy packages explicitly enabled in `topology.yaml -> enabled_packages`.
   - Never install EasyTier, WireGuard, or RustDesk for a user who only requested `proxy-hub`.
2. **Distinguish Desktop vs. Mobile Requirements**:
   - Desktops run native EasyTier alongside Clash/Mihomo (`route-exclude-address` excludes mesh CIDRs).
   - Mobile devices (iOS/Android) have **only 1 VPN slot** — they require `mobile-tunnel` (WireGuard + TCP fallback inside Clash) to access intranet services or remote T3 Code, and must **NOT** exclude private mesh CIDRs from TUN.
3. **Zero Secrets in Git**: Keep subscription URLs, WireGuard/EasyTier/RustDesk private keys, API tokens, and mail credentials strictly in gitignored `.env` files (`chmod 600`).
4. **Validate Before Reload & Verify Every Package**:
   - Run `mihomo -t -f <config>` before applying proxy configs; validate Caddy before reload; never restart `easytier` remotely without an out-of-band SSH or RustDesk path.
   - Always run `packages/<pkg>/verify.sh` and report pass/fail output.

---

## 2. Hard-Won Gotchas (By Package)

### `01 · proxy-hub`
- **Airport User-Agent traps**: Some providers return empty/HTML for default `curl` or `Sub-Store` UAs. Try `clash.meta/Sub-Store` first; fall back to `mihomo/2.0.0`.
- **Avoid 4-byte Emojis in policy group names**: Keep group names plain text (Chinese/ASCII) to avoid serializer issues on older Mihomo/FLClash builds.
- **QUIC (UDP/443) stalls on residential proxies**: Adding `AND,((NETWORK,UDP),(DST-PORT,443)),REJECT` forces HTTP/2 over TCP and eliminates AI streaming freezes.
- **Dual-Token share isolation**: Give friends a separate `SUB_SHARE_TOKEN` restricted in Caddy strictly to `/file/share-airports`, isolated from personal `SUB_PULL_TOKEN`.

### `02 · rustdesk-relay`
- **Always enforce `-k _`**: Running `hbbs`/`hbbr` without `-k _` allows anyone on the internet to abuse your VPS bandwidth as a free relay.
- **Keep completely independent of EasyTier/WireGuard**: Bind to the host network directly so RustDesk remains your out-of-band rescue path even if your VPN/mesh is down.

### `03 · mesh-core`
- **Never lock yourself out**: Keep public SSH (and `rustdesk-relay`) outside EasyTier.
- **Linux `ip_forward`**: Subnet routing and WireGuard bridging require `net.ipv4.ip_forward = 1`.

### `04 · mobile-tunnel`
- **Disable "Bypass Private/LAN" in mobile Clash clients**: Both FLClash and Clash Mi default to bypassing `10.0.0.0/8` and `192.168.0.0/16` in TUN mode, breaking intranet access.
- **Clash Mi (iOS) DNS Override**: If Clash Mi's app-level DNS override is turned on, it can ignore profile `hosts` and `use-hosts: true`. Keep DNS override off (or explicitly enable `use-hosts`).
- **Carrier UDP throttling**: Pair `sing-box` Shadowsocks TCP on `51820/TCP` (strictly restricted to mesh CIDRs) alongside WireGuard UDP inside a Mihomo `fallback` group.

### `05 · private-https`
- **Strict private bind**: Always `bind <mesh_ip>` in Caddy so internal services stay physically unreachable from the public internet.
- **Mainland China Cloud ICP Boundary**: On mainland China VPS/ECS (Aliyun/Tencent), ANY public HTTP/HTTPS traffic carrying an unfiled domain `Host` or TLS `SNI` (even on non-standard ports like `:19787`) gets TCP-reset by the datacenter ICP firewall. Intranet traffic inside EasyTier/WireGuard tunnels is unaffected; for public subscription pulls before ICP approval, use bare IP or an overseas VPS.
- **Reverse-Proxy `Origin` Mismatch on WebSockets**: Backends serving plain HTTP behind an HTTPS Caddy proxy see `scheme=http`. If the backend enforces strict `same_origin` on WebSockets/POST (`403` / WS `4401`), pass `header_up Origin http://{host}` in Caddy.

### `06 · remote-dev`
- **Never bind `socat` to `0.0.0.0`**: Bind strictly to `bind=<workstation_mesh_ip>` (e.g., `10.88.1.2:3773`) so T3 Code is reachable only over the encrypted mesh and never exposed to untrusted café/office LANs.
- **Streaming requires `flush_interval -1`**: Always set `flush_interval -1` in Caddy's `reverse_proxy` block for T3 Code and New API so SSE/WebSocket token streaming never buffers or drops.
- **Why HTTPS matters on mobile**: Mobile Safari/Chrome blocks `navigator.clipboard` and PWA features on plain HTTP — pair `remote-dev` with `private-https` for smooth mobile coding.

### `07 · control-portal`
- **Anti-bombing 2FA order**: Verify the master passphrase (with per-IP throttling) **before** calling any email API to send an OTP, plus enforce a 60s cooldown and hourly cap.
- **Zero external CDNs**: Keep QR generation (SVG) and SPA assets 100% self-hosted under a strict CSP.
