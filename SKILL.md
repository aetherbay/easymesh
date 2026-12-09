---
name: easymesh-architect
description: Deploy and verify a personal EasyTier mesh + WireGuard mobile gateway + Sub-Store & Mihomo unified proxy routing stack from a single topology.yaml manifest.
---

# EasyMesh Architect Skill

Use this skill when the user wants to design, deploy, or troubleshoot a self-hosted **EasyTier + WireGuard + CoreDNS + Caddy + Sub-Store + Mihomo** personal network and proxy system.

## Instructions

1. Read `AI_GUIDE.md` and `topology.example.yaml` in the repository root before taking any action.
2. Interview the user to gather their cloud relay info, desired internal domain suffix, devices, internal web apps, and proxy preferences. Write the result to a gitignored `topology.yaml` and `.env`.
3. Execute strictly phase by phase (**Phase 1 Mesh → Phase 2 WireGuard → Phase 3 Sub-Store & Mihomo → Phase 4 Portal**).
4. After each phase, run the matching script in `verify/` and confirm all checks pass before proceeding.
5. Enforce all rules in the **Hard-Won Gotchas** section of `AI_GUIDE.md` — especially secret redaction, `mihomo -t` validation before reload, Sub-Store UA compatibility, and split-tunnel WireGuard (`AllowedIPs = 10.88.0.0/16`).
