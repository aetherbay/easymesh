---
name: easymesh-control-portal
description: Deploy a unified, lightweight system control plane replacing raw EasyTier/Sub-Store Web UIs with live probes, topology visualization, QR subscription management, and anti-bombing 2FA login.
---

# `control-portal` Skill

## Workflow

1. **Determine Active Modules**
   - Inspect `topology.yaml -> enabled_packages`.
   - Enable only the collectors that match installed packages (`proxy-hub` -> Sub-Store API; `mesh-core` -> `easytier-cli -o json`; `mobile-tunnel` -> `wg show all dump`; `private-https` -> cert expiry).

2. **Configure Security (`portal-config.example.env`)**
   - Bind backend strictly to loopback / Docker bridge (`127.0.0.1,172.18.0.1:9788`), exposed exclusively via Caddy HTTPS.
   - Store PBKDF2-SHA256 password hash (`PORTAL_PASS_HASH`) and email API keys in a `chmod 600` env file.
   - Enforce anti-bombing 2FA: validate master passphrase + per-IP rate limit **before** calling email OTP API; apply 60s cooldown and hourly send limit; issue `HttpOnly; Secure; SameSite=Strict` session cookies.

3. **Retire Redundant Native UIs (Optional)**
   - Stop `easytier-web` container to reclaim ~40+ MiB RAM.
   - In Caddy, keep `/sub/*` API routes active for subscription pulls while redirecting browser visits on `sub.*` and `mesh.*` roots to the Control Portal.

4. **Verify**
   - Run `bash packages/control-portal/verify.sh https://portal.ecs.example.com` and verify `/healthz` returns `200`, unauthenticated `/api/overview` returns `401`, and security headers (`CSP`, `X-Frame-Options: DENY`) are present.
