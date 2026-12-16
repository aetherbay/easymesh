# Package 01 · `proxy-hub` (Standalone Multi-Airport Aggregation & AI Rule Engine)

> **100% Standalone — Zero VPS, Zero EasyTier, Zero WireGuard required.**

Use this package if you simply want to:
1. **Merge multiple proxy subscriptions** (airports) into a single clean Mihomo / Clash Meta URL across macOS, Windows, iOS, and Android.
2. **Automatically clean & rank nodes**: add `[Provider]` prefixes, strip expired/traffic info rows, exclude HK/CN nodes from AI policy groups, and prioritize residential / ISP / dedicated AI nodes.
3. **Let AI rewrite your routing rules anytime** in plain language (e.g., *"Route Steam downloads direct, pin Claude/Gemini to JP residential nodes, block QUIC UDP/443 to prevent streaming stalls"*).
4. **Optionally share a pure-airport profile** with friends using an isolated read-only token.

## Files

| File | Purpose |
| :--- | :--- |
| `SKILL.md` | Dedicated AI skill for deploying Sub-Store & customizing Mihomo routing rules |
| `docker-compose.example.yml` | Single-container Sub-Store (runs on Mac, Linux, NAS, or VPS) |
| `.env.example` | Sanitized template for upstream subscription URLs & optional share tokens |
| `seed.example.py` | Declarative Python seeder: creates providers, merged collection, and multi-platform Mihomo profiles |
| `mihomo-standalone.example.yaml` | Direct Mihomo config template if you don't even want Sub-Store |
| `verify.sh` | Verifies Sub-Store API, generated YAML syntax (`mihomo -t`), and outbound HTTP 204 |

## Quick Start (5 Minutes)

```bash
cp .env.example .env           # Fill in your real subscription URLs (gitignored!)
docker compose -f docker-compose.example.yml up -d
python3 seed.example.py        # Seeds Sub-Store with merged collection & profiles
bash verify.sh                 # Validates generated profile & outbound connectivity
```

### Want Mesh Integration Later?
When you later adopt `mesh-core` / `mobile-tunnel`, follow [`../../presets/mesh-proxy-bridge.md`](../../presets/mesh-proxy-bridge.md) to inject mobile WireGuard nodes and intranet rules without rewriting your airport setup.
