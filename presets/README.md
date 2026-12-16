# EasyMesh Presets & Platform Matrix

Pick the preset that matches your real hardware and device set — no wasted components.

## 6 Ready-to-Use Presets

| Preset | Enabled Packages | Best For | Hardware Needed |
| :--- | :--- | :--- | :--- |
| **Preset 1 · Zero-VPS Proxy Only** | `proxy-hub` | Multi-airport aggregation, AI residential tiering, AI-customized Mihomo rules | **No VPS required** — any Mac / PC / NAS with Docker |
| **Preset 2 · Private RustDesk** | `rustdesk-relay` | Fast, key-locked self-hosted remote desktop & out-of-band rescue | 1 tiny VPS (~7 MiB RAM) |
| **Preset 3 · Pure Private Intranet** | `mesh-core` + `private-https` (+ `mobile-tunnel` for phones) | Encrypted access to home NAS / self-hosted web apps with green-lock HTTPS, zero proxy | 1 low-cost VPS + home device(s) |
| **Preset 4 · Remote AI Coding (T3 Code)** | `mesh-core` + `remote-dev` + `private-https` (+ `mobile-tunnel` for phone/tablet; optional `rustdesk-relay`) | Coding on your home Mac's T3 Code from laptops, iPads, and phones anywhere without conflicting with the desktop app | 1 low-cost VPS + always-on workstation (Mac/Linux) |
| **Preset 5 · Unified Network** | `proxy-hub` + `mesh-core` + `mobile-tunnel` + `private-https` | Single Clash/Mihomo profile handles intranet + CN direct + Daily + AI routing | 1 low-cost VPS + devices |
| **Preset 6 · Full Aether Stack** | All 7 packages | Unified Control Portal, 2FA login, remote dev, proxy hub, mesh, and out-of-band rescue | 1 low-cost VPS + workstation + optional domain |

## Desktop vs. Mobile Architecture Differences

- **Desktop (Mac / Windows / Linux)**:
  - Runs native **EasyTier** virtual NIC (`10.88.1.x`) simultaneously alongside Clash/Mihomo — no VPN slot conflict.
  - Accessing remote T3 Code (`remote-dev`) only requires `mesh-core`.
  - Can serve as both controlled host and controller in `rustdesk-relay`.
- **Mobile (iPhone / iPad / Android)**:
  - OS enforces **1 active VPN tunnel** — cannot run EasyTier App and Clash simultaneously.
  - Must use `mobile-tunnel` (WireGuard + sing-box TCP fallback embedded directly inside Clash Mi / FLClash) to reach intranet services and remote T3 Code.
  - Needs `private-https` (browser-trusted TLS) for Safari/Chrome clipboard copy & PWA install.
  - Uses `rustdesk-relay` as an independent emergency controller when mobile VPN/Clash fails.

## Combining Packages

- **Standalone `proxy-hub` (Preset 1)** or **Standalone `rustdesk-relay` (Preset 2)**: Zero glue required.
- **`proxy-hub` + `mesh-core` / `mobile-tunnel` (Presets 4/5/6)**: Follow [`mesh-proxy-bridge.md`](mesh-proxy-bridge.md) to inject mobile WG/TCP nodes, local `hosts`, and intranet routing rules into Mihomo profiles.
- **`control-portal`**: Dynamically exposes only the tabs matching your enabled packages.
