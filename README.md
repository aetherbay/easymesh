# EasyMesh · Modular Personal Network, Remote Dev & AI Proxy Blueprint

> **Pick only the bricks you need — 7 decoupled, AI-native packages covering Proxy Aggregation, Self-Hosted RustDesk, EasyTier Mesh, Mobile Single-Tunnel WireGuard, Private Wildcard HTTPS, Remote T3 Code Workstations, and a Unified Control Portal.**

[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8.svg)](LICENSE)
[![Docs & Blog](https://img.shields.io/badge/Docs-aetherbay.github.io-818cf8.svg)](https://aetherbay.github.io/easymesh/)

Not everyone wants a full homelab stack on day one. Some users only want to **merge 2–4 proxy subscriptions and let AI rewrite their Clash/Mihomo routing rules** (zero VPS needed); others want a **private RustDesk relay**, **encrypted P2P networking**, or **remote mobile/tablet access to T3 Code running on their home Mac**.

EasyMesh v2 decouples the entire stack into **7 independent packages** under [`packages/`](packages/), each with its own `README.md`, `SKILL.md`, sanitized templates, and `verify.sh`.

---

## 7 Packages & Hardware Preconditions Matrix

| Package | Core Capability | Public Cloud VPS | Always-On PC / NAS | Dependencies |
| :--- | :--- | :---: | :---: | :--- |
| [`01 · proxy-hub`](packages/proxy-hub/) | Multi-airport merge, deduplication, AI residential node tiering, QUIC block, **AI-customizable Mihomo rules** | **Not required** (VPS optional for 5G pull) | Optional (local Mac/PC/NAS Docker works) | **None** (100% standalone) |
| [`02 · rustdesk-relay`](packages/rustdesk-relay/) | Private `hbbs/hbbr` remote desktop relay with strict `-k _` key auth (~7 MiB RAM) | **Required** (any tiny VPS) | Only controlled host(s) | **None** (100% standalone) |
| [`03 · mesh-core`](packages/mesh-core/) | EasyTier cross-NAT P2P mesh + home LAN subnet publishing | **Required** (relay/hole-punch) | Recommended (publishes LAN) | **None** (100% standalone) |
| [`04 · mobile-tunnel`](packages/mobile-tunnel/) | Phone/tablet WireGuard + sing-box TCP fallback inside single Clash VPN slot | **Required** (same VPS as `mesh-core`) | Not required | `mesh-core` |
| [`05 · private-https`](packages/private-https/) | Caddy private-bind + `acme.sh` DNS-01 wildcard green-lock HTTPS (zero public app ports) | Same VPS (or LAN host) | Not required | `mesh-core` (+ domain) |
| [`06 · remote-dev`](packages/remote-dev/) | **T3 Code Remote AI Coding Workstation** (zero-conflict `socat` loopback bridge + streaming proxy + optional Code-Server/New API) | Mesh relay only | **Required** (workstation running T3 Code) | Desktop: `mesh-core`; **Phone/Tablet: `mesh-core` + `mobile-tunnel`** (recommend `private-https`) |
| [`07 · control-portal`](packages/control-portal/) | Unified control plane replacing raw EasyTier/Sub-Store UIs: probes, topology, QR distribution, airport CRUD, 2FA | Same VPS (or LAN host) | Not required | `proxy-hub` and/or `mesh-core` |

---

## Desktop vs. Mobile Differences at a Glance

| Dimension | Desktop (Mac / Windows / Linux) | Mobile (iPhone / iPad / Android) |
| :--- | :--- | :--- |
| **Intranet Mesh** | Native **EasyTier** virtual NIC coexists cleanly with Clash/Mihomo (`P2P` direct) | iOS/Android allow **only 1 active VPN slot** → must embed WireGuard inside Clash/Mihomo via **`mobile-tunnel`** |
| **DNS & Hosts** | Clash `hosts` + `fake-ip-filter` sends private domains straight to `10.88.1.10` | Relies on Clash `hosts` (**Clash Mi iOS**: disable DNS Override; **FLClash Android**: disable Bypass Private/LAN) |
| **Remote T3 Code** | Needs only `mesh-core` (plus `private-https` for green lock) | Needs `mesh-core` + **`mobile-tunnel`**; **`private-https`** strongly recommended for mobile clipboard & PWA |
| **RustDesk Rescue** | Controlled host + controller | Emergency out-of-band controller (works even if VPN/EasyTier/Clash breaks completely) |

---

## 6 Ready-to-Use Presets

See [`presets/README.md`](presets/README.md) for wiring details:

1. **Preset 1 · Zero-VPS Proxy Only** (`proxy-hub`): Merge subscriptions & let AI rewrite routing rules locally.
2. **Preset 2 · Standalone Private Remote Desktop** (`rustdesk-relay`): 5-minute private unthrottled RustDesk relay on any cheap VPS.
3. **Preset 3 · Pure Private Intranet** (`mesh-core` + `private-https`, optional `mobile-tunnel`): Green-lock HTTPS for home NAS/apps, zero proxy components.
4. **Preset 4 · Remote AI Coding Workstation** (`mesh-core` + `remote-dev` + `private-https`; add `mobile-tunnel` for iPad/iPhone, optional `rustdesk-relay`): Drive T3 Code on your home Mac from anywhere.
5. **Preset 5 · Unified All-Device Network** (`proxy-hub` + `mesh-core` + `mobile-tunnel` + `private-https`): Single Clash/Mihomo profile handles intranet + global/AI routing.
6. **Preset 6 · Full Aether Infrastructure** (all 7 packages): Complete observability, Control Portal with 2FA, remote dev, and out-of-band rescue.

---

## Quick Start with AI Coding Assistants

Hand this repository to Claude Code, Codex, Gemini CLI, or Cursor and specify your preset:

```text
Read SKILL.md in this repo. I only want Preset 1 (packages/proxy-hub, zero VPS):
merge my 3 subscriptions, filter HK/info nodes for AI-Route, and customize my routing rules.
```

```text
Read SKILL.md in this repo. I want Preset 4 (Remote T3 Code on my home Mac from iPad & laptop):
interview me for my VPS, Mac mesh IP, and mobile devices, generate topology.yaml, and deploy step by step.
```

## Repository Layout

```text
easymesh/
├── SKILL.md                  # Top-level AI Router Skill (loads only selected packages)
├── AI_GUIDE.md               # Cross-package rules, desktop/mobile matrix & categorized gotchas
├── topology.example.yaml     # Modular manifest (fill only enabled_packages)
├── presets/                  # 6 presets & mesh-proxy bridge specification
└── packages/
    ├── proxy-hub/            # [No VPS] Sub-Store + Mihomo AI rule engine
    ├── rustdesk-relay/       # [VPS only] Standalone RustDesk hbbs/hbbr relay (-k _)
    ├── mesh-core/            # [VPS] EasyTier P2P mesh + home LAN subnet routing
    ├── mobile-tunnel/        # [VPS + mesh] WireGuard + sing-box TCP fallback for phones/tablets
    ├── private-https/        # [mesh] Caddy private-bind + acme.sh DNS-01 wildcard HTTPS
    ├── remote-dev/           # [Workstation + mesh] T3 Code zero-conflict remote workspace
    └── control-portal/       # [Modular] Unified system control plane & 2FA portal
```

## License

MIT — 100% sanitized reference blueprints; never commit `.env`, `topology.yaml`, private keys, or subscription URLs.
