# Package 05 · `control-portal` (Unified System Control Plane & Observability)

> **Modular**: Attach to `proxy-hub`, `mesh-core`, or the full stack — automatically hides tabs for unenabled packages.

Native web UIs like **EasyTier Web** (~43 MiB extra container) and **Sub-Store Frontend** are separate, cluttered, and not designed as a unified system dashboard. `control-portal` replaces both with a single lightweight control plane (~15 MiB Python stdlib):

- **Global Overview & Service Health Matrix**: Parallel TCP probes across relay, workstation, and NAS services + TLS cert expiry + container stats.
- **Mesh Topology Center** *(when `mesh-core` / `mobile-tunnel` enabled)*: Interactive SVG topology + EasyTier P2P/latency/subnet table + WireGuard mobile handshake status (lets you retire `easytier-web`).
- **Subscription & Airport Center** *(when `proxy-hub` enabled)*: One-click copy & self-hosted SVG QR codes for public/intranet profiles, live profile pull tests (`AI-Auto` tier inspection), and full upstream airport CRUD.
- **Zero-Trust Security**: Anti-bombing 2FA (master passphrase checked *before* sending a 6-digit email OTP with 60s cooldown & hourly cap), session management, and audit logs.
