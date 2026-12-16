---
name: easymesh-proxy-hub
description: Standalone skill for deploying Sub-Store multi-subscription aggregation and letting AI customize Mihomo (Clash Meta) routing rules and AI-grade node tiering without requiring any mesh network.
---

# `proxy-hub` Skill

Use this skill when the user wants to aggregate multiple proxy subscriptions, build a clean Mihomo/Clash profile, optimize AI service routing (ChatGPT / Gemini / Claude / Antigravity), or rewrite split-routing rules.

## Workflow

1. **Gather User Preferences**
   - Where to run Sub-Store? (Local Mac/PC Docker, NAS, or VPS; or skip Sub-Store and generate a standalone `mihomo.yaml`).
   - How many upstream subscriptions? Store real URLs ONLY in gitignored `.env` (`SUB_1_URL`, `SUB_2_URL`, ...).
   - Custom routing needs: Which domains/apps should go `AI-Route`, `DIRECT`, `REJECT`, or region-specific groups?
   - Does the user want a pure-airport shareable profile isolated from personal settings?

2. **Deploy Sub-Store**
   - Use `docker-compose.example.yml` (bind `127.0.0.1:13001:3001` by default).
   - Test each upstream subscription with `clash.meta/Sub-Store` UA first; switch to `mihomo/2.0.0` if a provider blocks default UAs.

3. **Customize `seed.example.py` Rules & Policy Groups**
   - Keep policy group names free of 4-byte emojis for cross-client compatibility.
   - Always filter out info/traffic/expiry pseudo-nodes from `url-test` and `AI-Route` groups.
   - Exclude HK/MO/CN nodes from `AI-Route` to avoid AI region locks; prioritize verified residential/ISP nodes in `AI-Auto`.
   - Include `AND,((NETWORK,UDP),(DST-PORT,443)),REJECT` by default when the user uses AI streaming (Gemini / AI Studio / ChatGPT) to prevent QUIC stalls.
   - If the user also enabled `mesh-core` / `mobile-tunnel`, apply the 4 injection points in `presets/mesh-proxy-bridge.md`.

4. **Verify**
   - Run `bash packages/proxy-hub/verify.sh` and confirm `mihomo -t` passes with zero warnings/errors and generated profiles contain non-empty `Daily` and `AI-Route` pools.
