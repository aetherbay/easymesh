---
name: easymesh-rustdesk-relay
description: Deploy a standalone self-hosted RustDesk hbbs/hbbr relay with mandatory key authentication (-k _) on a public VPS.
---

# `rustdesk-relay` Package Skill

Use this package when the user wants a private, unthrottled remote desktop relay or an out-of-band rescue channel independent of EasyTier/WireGuard.

## Hardware Check
- **Requires**: 1 public VPS/ECS with Docker and firewall ports `21115-21117/tcp` + `21116/udp` open.
- **Does NOT require**: EasyTier, WireGuard, Sub-Store, or ICP domain filing.

## Steps
1. Ask the user for `RELAY_PUBLIC_HOST` (their VPS public IP or DNS A record like `rd.example.com`).
2. Deploy `docker-compose.example.yml` on the VPS (with `RELAY_PUBLIC_HOST` set in `.env`).
3. Confirm both `hbbs` and `hbbr` run with `-k _` (strict key mode) and read `./rustdesk-data/id_ed25519.pub` (safe to share with the user for client setup; never leak `id_ed25519` private key).
4. Guide client setup:
   - **Desktop (Mac/Win/Linux)**: configure ID Server, Relay Server, Key, and enable unattended access password.
   - **Mobile (iOS/Android)**: configure the same ID/Relay/Key as an emergency controller.
5. Run `bash verify.sh` on the VPS to confirm container health, open ports, and public key generation.
