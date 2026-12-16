# Package · `rustdesk-relay` (Standalone Self-Hosted Remote Desktop Relay)

> **Zero VPN or mesh dependency.** Deploy your own private RustDesk ID + Relay server (`hbbs` / `hbbr`) with mandatory public-key authentication (`-k _`) in 5 minutes — fast, unthrottled remote desktop and your ultimate out-of-band rescue channel when VPN/mesh goes down.

## Requirements & Platform Matrix

| Dimension | Requirement / Behavior |
| :--- | :--- |
| **Public Cloud VPS** | **Required** (any 1C512M+ VPS works; total RAM footprint is only ~7 MiB) |
| **Always-On Home PC** | Only the target machine(s) you want to control need to be powered on |
| **Domain Name** | Optional (`rd.example.com` decouples clients from VPS IP changes; no ICP filing needed since RustDesk is non-HTTP) |
| **Dependencies** | **None** — 100% standalone |
| **Desktop Clients** | Can act as both **controlled host** (install service + unattended password) and **controller** |
| **Mobile Clients** | Primarily act as **controller** for emergency out-of-band rescue on 5G/Wi-Fi (works even if Clash/WireGuard/EasyTier is completely broken) |

## Required Firewall Ports (Cloud Security Group)

| Port | Protocol | Purpose |
| :--- | :--- | :--- |
| `21115` | TCP | NAT type test |
| `21116` | TCP + UDP | ID registration, heartbeat, TCP hole punching |
| `21117` | TCP | Relay traffic (`hbbr`) |
| `21118-21119` | TCP | Optional Web client support |

## Quick Deploy

```bash
export RELAY_PUBLIC_HOST="203.0.113.10"   # Or rd.example.com
docker compose -f docker-compose.example.yml up -d
cat ./rustdesk-data/id_ed25519.pub
```

## Client Configuration (Desktop & Mobile)

In RustDesk **Settings → Network → ID/Relay Server**:
- **ID Server**: `<RELAY_PUBLIC_HOST>` (e.g. `203.0.113.10` or `rd.example.com`)
- **Relay Server**: `<RELAY_PUBLIC_HOST>`
- **Key**: paste the full string from `./rustdesk-data/id_ed25519.pub`

> Because `-k _` is enabled on both `hbbs` and `hbbr`, anyone without your `id_ed25519.pub` key is rejected immediately — your relay cannot be abused by public scanners.

## Verify

```bash
bash verify.sh
```
