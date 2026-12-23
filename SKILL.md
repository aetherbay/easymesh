---
name: easymesh-architect
description: Modular AI-native blueprint with 7 decoupled packages (proxy-hub, rustdesk-relay, mesh-core, mobile-tunnel, private-https, remote-dev for T3 Code, and control-portal). Interviews hardware & device needs first and loads only selected packages.
---

# EasyMesh Modular Architect Skill (Router)

## Placement first

Start with README.md and choose solo, lan, overlay, public-home or hybrid from examples/. Record only selected services in private/site.json and run python3 plan.py private/site.json. The planner makes no network changes. For static navigation alone, generate --home private/index.html and stop. For LAN or managed overlay access, verify the actual service from an authorized client and deny an unauthorized client. Do not install a public gateway or require a VPS for these paths. Check reachability per protocol and IP family before assigning a self-hosted public role. Keep management private. For migrations, back up, test a separate endpoint, switch once, and document rollback.

The remaining package-specific rules apply only to the original self-hosted recipes. VPS means a suitable reachable host. Mobile single-tunnel requirements apply to combined proxy and private access in those recipes.


This repository is organized into **7 decoupled packages** under `packages/` so users adopt **only what matches their hardware and devices**.

## Mandatory Routing Workflow

1. **Interview Hardware, Devices & Goal First (Never assume full stack!)**
   Confirm three things before touching any template:
   - **Goal / Preset**:
     - **Preset 1 · Zero-VPS Proxy Only** → `proxy-hub` (no VPS/mesh needed)
     - **Preset 2 · Private RustDesk Relay** → `rustdesk-relay` (VPS only, no mesh/proxy)
     - **Preset 3 · Pure Private Intranet** → `mesh-core` + `private-https` (+ `mobile-tunnel` if phones/tablets need access)
     - **Preset 4 · Remote AI Coding (T3 Code)** → `mesh-core` + `remote-dev` (+ `mobile-tunnel` if phones/tablets need access; recommend `private-https` & `rustdesk-relay`)
     - **Preset 5 · Unified All-Device Network** → `proxy-hub` + `mesh-core` + `mobile-tunnel` + `private-https` (+ `presets/mesh-proxy-bridge.md`)
     - **Preset 6 · Full Infrastructure** → all 7 packages
   - **Available Hardware**: Does the user have a public cloud VPS? An always-on home PC/Mac/NAS? A domain name?
   - **Client Platforms**: Desktop only (Mac/Win/Linux), or also Mobile (iPhone/iPad/Android)?
     - Remember: Desktop runs native EasyTier alongside Clash; **Mobile has only 1 VPN slot** and MUST use `mobile-tunnel` (WireGuard embedded in Clash/Mihomo) for intranet & remote T3 Code!

2. **Load Only Selected Package Skills**
   - Read `packages/<pkg>/SKILL.md` ONLY for packages in `enabled_packages`.
   - If combining `proxy-hub` with `mesh-core` / `mobile-tunnel`, also read `presets/mesh-proxy-bridge.md`.
   - Never install EasyTier, WireGuard, or RustDesk when a user only asked for `proxy-hub`.

3. **Generate Modular Manifest & Secrets**
   - Write gitignored `topology.yaml` (from `topology.example.yaml`) with only the selected `enabled_packages` populated.
   - Store ALL secrets (subscription URLs, WireGuard/EasyTier/RustDesk private keys, DNS/mail API keys) strictly in gitignored `.env` files (`chmod 600`).

4. **Deploy & Verify Package by Package**
   - After deploying each package, run its `packages/<pkg>/verify.sh` and confirm all checks pass.
   - Check `AI_GUIDE.md` gotchas before touching live networking, Clash configs, or Caddy.
