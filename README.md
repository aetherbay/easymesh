# EasyMesh

> **AI-Native Blueprint for Private Mesh Networking + Mobile WireGuard + Sub-Store & Mihomo Unified Proxy Routing.**

[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8.svg)](LICENSE)
[![Docs & Blog](https://img.shields.io/badge/Blog-aetherbay.github.io-818cf8.svg)](https://aetherbay.github.io)

**EasyMesh** is a battle-tested, 100% sanitized reference blueprint for building a seamless personal network where:

1. **All your computers & NAS** form a zero-config encrypted mesh via **EasyTier** (`10.88.0.0/24`) with clean internal domains (`*.mymesh.arpa`) served through **CoreDNS + Caddy** — zero public ports exposed for internal apps.
2. **All your phones & tablets** connect effortlessly via lightweight **WireGuard** (`10.88.2.0/24`) on your cloud relay, bridging straight into the EasyTier mesh without draining battery.
3. **All your proxy subscriptions** are aggregated centrally by **Sub-Store** on the cloud relay and delivered as a single unified **Mihomo (Clash Meta)** profile across macOS, Windows, iOS, and Android — routing internal `*.mymesh.arpa` traffic directly into your mesh, domestic traffic direct, and overseas / AI traffic to dedicated policy groups.
4. **Built for Human + AI collaboration**: Hand this repository to your AI coding assistant (Claude Code, Codex, Cursor, Antigravity, etc.) with `AI_GUIDE.md` or install `SKILL.md`, and let your AI interview you, generate `topology.yaml`, deploy phase by phase, and run the built-in verification scripts.

---

## Architecture Overview

```mermaid
flowchart LR
    subgraph Devices["Client Devices (Mihomo / FlClash / Shadowrocket)"]
        Mac["Mac / Win<br/>EasyTier 10.88.0.x"]
        Phone["iPhone / Android<br/>WireGuard 10.88.2.x"]
    end

    subgraph Cloud["Cloud Relay (VPS / ECS)"]
        WG["WireGuard Gateway<br/>10.88.2.1"]
        ET["EasyTier Node<br/>10.88.0.1"]
        DNS["CoreDNS<br/>*.mymesh.arpa -> 10.88.0.1"]
        Caddy["Caddy Reverse Proxy<br/>Internal HTTP Routing"]
        SS["Sub-Store<br/>Subscription Aggregator"]
    end

    subgraph Home["Home / Lab Services"]
        NAS["NAS / Self-hosted Apps<br/>10.88.0.10"]
    end

    subgraph Internet["Public Internet"]
        Direct["Direct (CN / LAN)"]
        Airports["Proxy Providers<br/>Daily / AI-Route"]
    end

    Mac -- "EasyTier Mesh" --> ET
    Phone -- "WireGuard UDP" --> WG --> ET
    ET <--> DNS
    ET <--> Caddy
    Caddy --> SS
    Caddy -- "Over Mesh" --> NAS
    Devices -- "Internal *.mymesh.arpa" --> Caddy
    Devices -- "Pull Unified Profile" --> SS
    Devices -- "CN Traffic" --> Direct
    Devices -- "Global / AI Traffic" --> Airports
```

---

## Why This Stack?

| Layer | Component | Why not alternatives? |
| :--- | :--- | :--- |
| **Desktop / NAS Mesh** | **EasyTier** | Fast Rust P2P + relay fallback, self-hosted coordination, zero third-party control-plane limits. |
| **Mobile Access** | **WireGuard** | Native OS VPN performance, minimal battery drain on iOS/Android, bridges cleanly into EasyTier on the cloud relay. |
| **Internal Naming** | **CoreDNS + Caddy** | Access everything via memorable `service.host.mymesh.arpa` URLs instead of memorizing IPs and ports, without opening app ports to the public internet. |
| **Subscription Governance** | **Sub-Store** | Aggregates multiple proxy providers in one place, isolates private mesh profiles from shareable pure-proxy profiles via separate tokens. |
| **Client Routing** | **Mihomo (Clash Meta)** | Single YAML profile handles intranet DNS/routing + domestic direct + Daily/AI proxy split across macOS, Windows, iOS, and Android. |

---

## 4-Phase Progressive Roadmap

Deploy one phase at a time and run its verification script before moving on:

| Phase | Goal | Templates | Verification |
| :--- | :--- | :--- | :--- |
| **Phase 1** | EasyTier Mesh + CoreDNS + Caddy internal domains | `templates/phase1-mesh/` | `verify/verify-phase1-mesh.sh` |
| **Phase 2** | Cloud WireGuard gateway + Mobile peer onboarding | `templates/phase2-wireguard/` | `verify/verify-phase2-wg.sh` |
| **Phase 3** | Sub-Store aggregation + Unified Mihomo profiles | `templates/phase3-proxy/` | `verify/verify-phase3-proxy.sh` |
| **Phase 4** | *(Optional)* Dashboard portal (Sun-Panel) & observability | `templates/phase4-portal/` | Visual check on portal URL |

---

## Quickstart with Your AI Assistant

1. **Clone this repository** into a local workspace.
2. **Tell your AI assistant**:
   > "Read `AI_GUIDE.md` and `topology.example.yaml` in this repo. Interview me about my cloud server, devices, internal apps, and proxy setup, generate a gitignored `topology.yaml` and `.env`, and walk me through deploying Phase 1 to Phase 3 with verification at each step."
3. Or install [`SKILL.md`](SKILL.md) into your agent's skills directory to trigger the workflow directly.

Read the full narrative guide & deep-dive articles on **[AetherBay Blog](https://aetherbay.github.io)**.

---

## Security & Privacy Rules

- **Never commit** `topology.yaml`, `.env`, WireGuard private keys (`*.conf`), or raw proxy subscription URLs.
- Keep your personal deployment repo **Private** and enable GitHub Secret Scanning + Push Protection.
- Use separate read-only pull tokens if you ever share pure proxy subscriptions with friends so internal domains/routes never leak.
