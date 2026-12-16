# Glue Specification: Bridging `mesh-core` / `mobile-tunnel` with `proxy-hub`

When a user enables **both** `proxy-hub` and `mesh-core` (with or without `mobile-tunnel`), the two layers stay cleanly decoupled and connect through **4 exact injection points** inside `proxy-hub`'s Sub-Store Script Operator (`seed.example.py`):

## 1. Mobile Tunnel Proxy Injection (`mobile` platform only)
Inject the device's dedicated WireGuard node (`Aether-Mesh-WG`) and optional sing-box Shadowsocks TCP node (`Aether-Mesh-TCP`) into `config.proxies`, wrapped in a `fallback` group:

```yaml
proxy-groups:
  - name: Intranet-Mesh
    type: fallback
    url: http://10.88.1.10/healthz
    interval: 60
    proxies:
      - Aether-Mesh-WG
      - Aether-Mesh-TCP
```

## 2. Intranet Domain `hosts` Mapping
Map your private domains directly to the relay's mesh IP inside Mihomo (`dns.use-hosts: true`) so private names resolve even without public DNS:

```yaml
hosts:
  "home.example.internal": "10.88.1.10"
  "+.ecs.example.internal": "10.88.1.10"
  "+.mac.example.internal": "10.88.1.10"
  "+.nas.example.internal": "10.88.1.10"
```

## 3. Anti-Loop Direct Rules (Top of `rules`)
Prevent proxy loops by forcing the cloud relay's public IP/tunnel domains to `DIRECT`, then routing private domains & CIDRs to `DIRECT` (on desktop running EasyTier) or `Intranet-Mesh` (on mobile running WireGuard inside Mihomo):

```yaml
rules:
  - IP-CIDR,203.0.113.10/32,DIRECT,no-resolve
  - DOMAIN-SUFFIX,example.internal,DIRECT   # Mobile: Intranet-Mesh
  - IP-CIDR,10.88.1.0/24,DIRECT,no-resolve  # Mobile: Intranet-Mesh
  - IP-CIDR,192.168.31.0/24,DIRECT,no-resolve
```

## 4. TUN Route Exclusion (Desktop vs Mobile)
- **Desktop (EasyTier runs alongside Clash)**: Add `10.88.1.0/24`, `192.168.31.0/24`, and `<relay_public_ip>/32` to `tun.route-exclude-address` so EasyTier handles mesh packets directly.
- **Mobile (WireGuard runs inside Clash)**: **Remove** `10.88.1.0/24` and `192.168.31.0/24` from `tun.route-exclude-address` so mobile apps send intranet traffic into Mihomo's `Intranet-Mesh` group.
