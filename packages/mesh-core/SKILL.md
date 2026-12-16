---
name: easymesh-mesh-core
description: Deploy an EasyTier encrypted P2P mesh network across computers, NAS, and a cloud relay, with optional home LAN subnet publishing and RustDesk out-of-band remote desktop.
---

# `mesh-core` Skill

Use this skill when the user wants encrypted private networking between computers/servers/NAS (`10.88.1.0/24`).

## Workflow

1. **Relay Setup (Cloud VPS / ECS)**
   - Ensure firewall/security group allows `11010/TCP` & `11010/UDP` (and optionally `21115-21119/TCP`, `21116/UDP` for RustDesk).
   - Generate a strong random `ET_NETWORK_SECRET` in gitignored `.env` (`chmod 600`).
   - Deploy `docker-compose.example.yml` on the cloud relay (`10.88.1.10/24`).

2. **Client Nodes (Mac / Windows / Linux / NAS)**
   - Assign static mesh IPs (`10.88.1.1`, `10.88.1.2`, `10.88.1.3`, ...) from `topology.yaml`.
   - Point `peers` to `tcp://<relay_ip_or_domain>:11010` and `udp://<relay_ip_or_domain>:11010`.
   - If the user wants access to their home LAN (e.g. `192.168.31.0/24`), add `[[proxy_network]]` on one always-on home node (Mac mini or NAS) — never duplicate the same CIDR on two nodes unless intentional HA.

3. **Safety & Verification**
   - Always keep standard SSH accessible independently of EasyTier.
   - Run `bash packages/mesh-core/verify.sh <ssh_alias>` and verify `cost == p2p`, zero packet loss, and ping across nodes.
