# Package 02 · `mesh-core` (Cross-Device Encrypted P2P Mesh + Out-of-Band Rescue)

> **Standalone — Zero proxy/airport components required.**

Connects your computers, home servers, and NAS across NAT/firewalls into a single private encrypted subnet (`10.88.1.0/24`) with automatic P2P hole-punching via **EasyTier**, optional home LAN subnet publishing (`192.168.31.0/24`), and optional **RustDesk** (`hbbs/hbbr`) self-hosted remote desktop for out-of-band rescue.

## Files

| File | Purpose |
| :--- | :--- |
| `SKILL.md` | AI guide for deploying EasyTier relay + client nodes + LAN subnet routing |
| `docker-compose.example.yml` | Cloud relay EasyTier coordinator + optional RustDesk server |
| `easytier-client.example.toml` | Client template for Mac / Windows / Linux / NAS |
| `verify.sh` | Verifies P2P connectivity, RTT latency, and subnet routing via `easytier-cli` |
