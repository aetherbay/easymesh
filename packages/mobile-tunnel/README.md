# Package 03 · `mobile-tunnel` (Single-VPN Mobile Intranet Access)

> **Requires**: `packages/mesh-core` · **Pairs cleanly with**: `packages/proxy-hub`

Phones and tablets only allow **one active VPN tunnel** at a time. Running a standalone WireGuard app prevents you from running Clash/Mihomo simultaneously.

`mobile-tunnel` solves this by deploying:
1. **WireGuard (`51820/UDP`)** inside the cloud relay's `easytier` network namespace, bridging `10.88.2.0/24` ↔ `10.88.1.0/24` & `192.168.31.0/24`.
2. **sing-box Shadowsocks TCP fallback (`51820/TCP`)** strictly restricted to your mesh CIDRs — automatically taking over when cellular/campus networks drop UDP.

You can either import `mobile-peer.example.conf` into the official WireGuard app (**Preset B · Private Mesh Only**) or embed the peer inside Clash Mi / FLClash (**Preset C/D · Unified Network** via [`../../presets/mesh-proxy-bridge.md`](../../presets/mesh-proxy-bridge.md)).
