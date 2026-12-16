# Package · `remote-dev` (T3 Code Remote AI Coding Workstation over Private Mesh)

> **Code with T3 Code on your home Mac/Linux workstation from your laptop, iPad, or iPhone anywhere — zero public ports, zero conflict with the desktop app.**

## Requirements & Dependency Matrix

| Dimension | Requirement / Behavior |
| :--- | :--- |
| **Always-On Workstation** | **Required** — the Mac or Linux machine running `T3 Code` (all AI compute, repos, and local tools stay on your own machine) |
| **Public Cloud VPS** | Used only for mesh relay (`mesh-core`), NOT for running code |
| **Desktop Remote Access** | Requires **`mesh-core`** only (browse `http://<mesh-ip>:3773` or `https://t3.mac.<domain>`) |
| **Phone / Tablet Remote Access** | Requires **`mesh-core` + `mobile-tunnel`** (WireGuard + TCP fallback inside your mobile Clash/Mihomo single VPN slot) |
| **Green-Lock HTTPS (`private-https`)** | **Strongly Recommended** — unlocks mobile Safari/Chrome Clipboard API (one-tap copy code), PWA full-screen mode, and stable WSS/SSE |

## Architecture: Zero-Conflict Desktop Sharing

T3 Code's desktop app binds its local server to `127.0.0.1:3773`. Launching a second headless instance would fight over ports or state. Instead, `remote-dev` runs a tiny `socat` forwarder bound **strictly to your EasyTier mesh IP** (`10.88.1.2:3773` → `127.0.0.1:3773`):

```text
Phone/iPad (5G) ──► WireGuard/TCP (mobile-tunnel) ──► ECS Caddy (10.88.1.10:443, flush_interval -1)
Laptop (Any Wi-Fi) ──► EasyTier P2P (mesh-core) ────┘
                                                        │ (Encrypted Mesh)
                                                        ▼
                                       Workstation socat (10.88.1.2:3773)
                                                        │ (Loopback)
                                                        ▼
                                       T3 Code Desktop Backend (127.0.0.1:3773)
```

- Start a coding thread on your Mac at home → walk out the door → continue the exact same live thread on your iPad or iPhone.
- **Zero exposure to LAN or public internet** (`socat` binds ONLY to `10.88.1.2`, not `0.0.0.0`).
- Optionally add **Code-Server** (`:18080`) or **New API** (`:18095`) to the same Caddy snippet (`caddy-remote-dev.example`).

## Quick Setup

### 1. On Your Workstation (macOS or Linux)
- **macOS**: Install `socat` (`brew install socat`), replace `<WORKSTATION_MESH_IP>` in `t3-proxy.launchd.example.plist`, copy to `~/Library/LaunchAgents/local.easymesh.t3-proxy.plist`, and run:
  ```bash
  launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/local.easymesh.t3-proxy.plist
  ```
- **Linux**: Install `socat`, adapt `t3-proxy.systemd.example.service`, copy to `/etc/systemd/system/easymesh-t3-proxy.service`, and run:
  ```bash
  sudo systemctl enable --now easymesh-t3-proxy.service
  ```

### 2. In Caddy (`private-https`)
Add the streaming-friendly reverse proxy block from `caddy-remote-dev.example` (critical: keep `flush_interval -1` so SSE/WebSocket AI streaming never buffers or stalls).

### 3. Verify
```bash
WORKSTATION_MESH_IP=10.88.1.2 T3_HTTPS_URL=https://t3.mac.example.com bash verify.sh
```
