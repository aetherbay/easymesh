# EasyMesh · 从一台电脑开始搭建个人网络

[中文部署手册](https://aetherbay.github.io/easymesh/) · [五条路线](https://aetherbay.github.io/easymesh/start) · [迁移与恢复](https://aetherbay.github.io/easymesh/operations)

EasyMesh is a capability-based personal network blueprint. Start locally and add a reachable node only when needed. The offline planner checks placement and generates a static launch page. Package deployment remains a separate, operator-controlled step.

一台设备可以承担多项服务。云主机、家庭服务器、NAS 都是可选节点。先决定谁需要从哪里访问，再选择入口。原有七个技术包和六套组合仍可使用。

## 五分钟内可以验证什么

在仓库根目录使用 Python 3.9+，无需额外依赖。

```sh
python3 plan.py examples/solo.json --home home.html
python3 plan.py examples/lan.json
python3 -m unittest
```

直接打开 home.html。将示例复制到 private/site.json，调整 links 中的普通地址与名称，使用 --home private/index.html 生成新文件。不要填入凭据、订阅链接或带令牌的路径。静态导航无需后端，不包含实时监控或管理接口。生成器拒绝覆盖现有文件。

| 环境 | 示例 | 可以先做什么 |
|---|---|---|
| 单机 | [solo](examples/solo.json) | 导航、离线配置。只需主页可删掉 airport |
| 常开主机 | [lan](examples/lan.json) | 家庭应用和私网订阅，不对公网开放 |
| 无公网入口 | [overlay](examples/overlay.json) | 借助托管私网异地访问，另行安装和授权客户端 |
| 家庭公网 | [public-home](examples/public-home.json) | 核实外部可达性后自建入口 |
| 云端与家庭 | [hybrid](examples/hybrid.json) | 将网关与计算、存储分开 |

## 角色与约束

nodes 将自定义节点名映射到能力列表。always 表示常开，compute、storage、desktop、docker、subnet 分别表示计算、存储、桌面、容器和子网能力。reachable 表示已从外网确认目标协议可达，https 表示已具备安全的 HTTPS 入口。规划器只能检查声明，无法替你验证 NAT、证书或权限。

services 将服务名映射到节点名。按需求删除不需要的项目。下列约束适用于这些示例，尤其是常驻服务和自建入口。

| 功能 | 服务名与最低条件 | 实现路径 |
|---|---|---|
| Core | 节点与角色校验 | plan.py |
| Home | home，无额外能力 | 静态导航或 control-portal 动态门户 |
| Airport | airport 可单机运行，public-pull 另需常开、可达、HTTPS 和 airport | proxy-hub |
| Mesh | overlay 需要常开目标，mesh 需要常开可达的自建入口，mobile 另需 mesh | 托管私网或 mesh-core、mobile-tunnel |
| Gateway | gateway 常开，可仅供私网使用 | private-https |
| Remote | remote 需要常开计算节点，relay 需要常开可达节点 | remote-dev、rustdesk-relay |
| Integrations | storage 需要存储能力，其他应用按实际地址加入 links | 保留应用自己的登录和升级方式 |

JSON 清单只用于离线选型。进入技术包后，根据选定方案把需要的参数写入 topology.yaml。两者不会自动同步。跨节点服务要另行配置路由、权限和健康检查。默认仅私网访问，公网下载与管理接口隔离。先验证备用管理通道，再变更工作中的网络。迁移时保留旧入口，停旧写入后再切换，失败则先核对增量数据再回退。

## 原有自建技术包参考

以下 VPS 要求描述原有模板的示例部署位置。具备同等协议可达性和运行条件的家庭节点也可以承担入口。托管组网、纯局域网和静态导航不需要照搬这些前置条件。

## 7 Packages & Hardware Preconditions Matrix

| Package | Core Capability | Public Cloud VPS | Always-On PC / NAS | Dependencies |
| :--- | :--- | :---: | :---: | :--- |
| [`01 · proxy-hub`](packages/proxy-hub/) | Multi-airport merge, deduplication, AI residential node tiering, QUIC block, **AI-customizable Mihomo rules** | **Not required** (VPS optional for 5G pull) | Optional (local Mac/PC/NAS Docker works) | **None** (100% standalone) |
| [`02 · rustdesk-relay`](packages/rustdesk-relay/) | Private `hbbs/hbbr` remote desktop relay with strict `-k _` key auth (~7 MiB RAM) | **Required** (any tiny VPS) | Only controlled host(s) | **None** (100% standalone) |
| [`03 · mesh-core`](packages/mesh-core/) | EasyTier cross-NAT P2P mesh + home LAN subnet publishing | **Required** (relay/hole-punch) | Recommended (publishes LAN) | **None** (100% standalone) |
| [`04 · mobile-tunnel`](packages/mobile-tunnel/) | Phone/tablet WireGuard + sing-box TCP fallback inside single Clash VPN slot | **Required** (same VPS as `mesh-core`) | Not required | `mesh-core` |
| [`05 · private-https`](packages/private-https/) | Caddy private-bind + `acme.sh` DNS-01 wildcard green-lock HTTPS (zero public app ports) | Same VPS (or LAN host) | Not required | `mesh-core` (+ domain) |
| [`06 · remote-dev`](packages/remote-dev/) | **T3 Code Remote AI Coding Workstation** (zero-conflict `socat` loopback bridge + streaming proxy + optional Code-Server/New API) | Mesh relay only | **Required** (workstation running T3 Code) | Desktop: `mesh-core`; **Phone/Tablet: `mesh-core` + `mobile-tunnel`** (recommend `private-https`) |
| [`07 · control-portal`](packages/control-portal/) | Unified control plane replacing raw EasyTier/Sub-Store UIs: probes, topology, QR distribution, airport CRUD, 2FA | Same VPS (or LAN host) | Not required | `proxy-hub` and/or `mesh-core` |

---

## Desktop vs. Mobile Differences at a Glance

| Dimension | Desktop (Mac / Windows / Linux) | Mobile (iPhone / iPad / Android) |
| :--- | :--- | :--- |
| **Intranet Mesh** | Native **EasyTier** virtual NIC coexists cleanly with Clash/Mihomo (`P2P` direct) | iOS/Android allow **only 1 active VPN slot** → must embed WireGuard inside Clash/Mihomo via **`mobile-tunnel`** |
| **DNS & Hosts** | Clash `hosts` + `fake-ip-filter` sends private domains straight to `10.88.1.10` | Relies on Clash `hosts` (**Clash Mi iOS**: disable DNS Override; **FLClash Android**: disable Bypass Private/LAN) |
| **Remote T3 Code** | Needs only `mesh-core` (plus `private-https` for green lock) | Needs `mesh-core` + **`mobile-tunnel`**; **`private-https`** strongly recommended for mobile clipboard & PWA |
| **RustDesk Rescue** | Controlled host + controller | Emergency out-of-band controller (works even if VPN/EasyTier/Clash breaks completely) |

---

## 6 Ready-to-Use Presets

See [`presets/README.md`](presets/README.md) for wiring details:

1. **Preset 1 · Zero-VPS Proxy Only** (`proxy-hub`): Merge subscriptions & let AI rewrite routing rules locally.
2. **Preset 2 · Standalone Private Remote Desktop** (`rustdesk-relay`): 5-minute private unthrottled RustDesk relay on any cheap VPS.
3. **Preset 3 · Pure Private Intranet** (`mesh-core` + `private-https`, optional `mobile-tunnel`): Green-lock HTTPS for home NAS/apps, zero proxy components.
4. **Preset 4 · Remote AI Coding Workstation** (`mesh-core` + `remote-dev` + `private-https`; add `mobile-tunnel` for iPad/iPhone, optional `rustdesk-relay`): Drive T3 Code on your home Mac from anywhere.
5. **Preset 5 · Unified All-Device Network** (`proxy-hub` + `mesh-core` + `mobile-tunnel` + `private-https`): Single Clash/Mihomo profile handles intranet + global/AI routing.
6. **Preset 6 · Full Aether Infrastructure** (all 7 packages): Complete observability, Control Portal with 2FA, remote dev, and out-of-band rescue.

---

## Quick Start with AI Coding Assistants

Hand this repository to Claude Code, Codex, Gemini CLI, or Cursor and specify your preset:

```text
Read SKILL.md in this repo. I only want Preset 1 (packages/proxy-hub, zero VPS):
merge my 3 subscriptions, filter HK/info nodes for AI-Route, and customize my routing rules.
```

```text
Read SKILL.md in this repo. I want Preset 4 (Remote T3 Code on my home Mac from iPad & laptop):
interview me for my VPS, Mac mesh IP, and mobile devices, generate topology.yaml, and deploy step by step.
```

## Repository Layout

```text
easymesh/
├── SKILL.md                  # Top-level AI Router Skill (loads only selected packages)
├── AI_GUIDE.md               # Cross-package rules, desktop/mobile matrix & categorized gotchas
├── topology.example.yaml     # Modular manifest (fill only enabled_packages)
├── presets/                  # 6 presets & mesh-proxy bridge specification
└── packages/
    ├── proxy-hub/            # [No VPS] Sub-Store + Mihomo AI rule engine
    ├── rustdesk-relay/       # [VPS only] Standalone RustDesk hbbs/hbbr relay (-k _)
    ├── mesh-core/            # [VPS] EasyTier P2P mesh + home LAN subnet routing
    ├── mobile-tunnel/        # [VPS + mesh] WireGuard + sing-box TCP fallback for phones/tablets
    ├── private-https/        # [mesh] Caddy private-bind + acme.sh DNS-01 wildcard HTTPS
    ├── remote-dev/           # [Workstation + mesh] T3 Code zero-conflict remote workspace
    └── control-portal/       # [Modular] Unified system control plane & 2FA portal
```

## License

MIT — 100% sanitized reference blueprints; never commit `.env`, `topology.yaml`, private keys, or subscription URLs.
