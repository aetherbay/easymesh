---
name: easymesh-remote-dev
description: Expose a workstation's T3 Code backend privately over EasyTier mesh (and optionally WireGuard + green-lock HTTPS) without conflicting with the desktop app.
---

# `remote-dev` Package Skill

Use this package when the user wants to remotely access their home workstation's **T3 Code** (and optionally Code-Server / New API) from laptops, tablets, or phones.

## Mandatory Dependency Checks
1. **Workstation**: Confirm the user has an always-on Mac or Linux workstation running T3 Code locally on `127.0.0.1:3773`.
2. **Desktop-only remote access**: Verify `packages/mesh-core` is deployed and healthy.
3. **Phone / Tablet remote access**: Verify BOTH `packages/mesh-core` AND `packages/mobile-tunnel` are deployed (mobile devices need WireGuard inside Clash/Mihomo).
4. **HTTPS Recommendation**: Strongly recommend `packages/private-https` so mobile Safari/Chrome can use clipboard copy, WebSockets, and PWA install without self-signed cert warnings.

## Steps
1. Verify `127.0.0.1:3773` is listening on the workstation.
2. Install `socat` and deploy `t3-proxy.launchd.example.plist` (macOS) or `t3-proxy.systemd.example.service` (Linux), binding **strictly** to `bind=<WORKSTATION_MESH_IP>` — NEVER `0.0.0.0`.
3. If `private-https` is enabled, append `caddy-remote-dev.example` to Caddyfile with `flush_interval -1` and reload Caddy.
4. Run `bash verify.sh` to confirm loopback backend, mesh-interface forwarder, and HTTPS reachability.
5. Remind the user to keep T3 Connect (if used) as an out-of-band fallback, or `packages/rustdesk-relay` to restart the desktop app remotely if needed.
