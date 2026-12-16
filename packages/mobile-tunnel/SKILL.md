---
name: easymesh-mobile-tunnel
description: Deploy WireGuard + sing-box TCP fallback on the EasyTier cloud relay for lightweight iOS/Android intranet access without occupying a second VPN slot.
---

# `mobile-tunnel` Skill

## Workflow

1. **Relay Deployment**
   - Share network namespace with the `easytier` container (`network_mode: "service:easytier"`) so WireGuard and sing-box automatically see `et-home` routes.
   - Open `51820/UDP` (WireGuard) and `51820/TCP` (sing-box TCP fallback) on the relay firewall.
   - Restrict sing-box outbound routing strictly to your private mesh & LAN CIDRs (`10.88.1.0/24`, `192.168.31.0/24`) with an explicit `reject` rule for all public internet traffic.

2. **Client Integration**
   - **Standalone Mesh (Preset B)**: Import `mobile-peer.example.conf` into the official WireGuard app (`AllowedIPs = 10.88.1.0/24, 192.168.31.0/24`).
   - **Unified with Proxy (Preset C/D)**: Follow `presets/mesh-proxy-bridge.md` to embed WireGuard + sing-box TCP inside Mihomo's `Intranet-Mesh` fallback group.
   - **Critical Mobile Client Settings**:
     - FLClash (Android): Turn OFF *"Bypass Private Network / Bypass LAN"*.
     - Clash Mi (iOS): Keep *"TUN Override"* and *"DNS Override"* OFF so profile `hosts` and private routes are not overwritten.

3. **Verify**
   - Run `bash packages/mobile-tunnel/verify.sh <ssh_alias>` and verify `wg show` displays a fresh `latest handshake` after toggling mobile VPN.
