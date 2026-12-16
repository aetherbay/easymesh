#!/usr/bin/env python3
"""Standalone Sub-Store seeder: merges multiple airports and applies AI-customizable Mihomo rules.

Zero mesh dependency. Reads provider URLs from environment variables or a local `.env` file.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent


def load_dotenv(path: Path) -> dict[str, str]:
    env = dict(os.environ)
    if not path.exists():
        return env
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env.setdefault(k.strip(), v.strip().strip("'" + '"'))
    return env


BASE_YAML = """mixed-port: 7890
allow-lan: false
mode: rule
log-level: info
ipv6: false
unified-delay: true
tcp-concurrent: true
find-process-mode: strict
proxies: []
proxy-groups: []
rules: []
"""

# AI agents can edit this JavaScript operator to customize groups, node filters, or split rules.
RULE_SCRIPT_TEMPLATE = r"""const PLATFORM = __PLATFORM__;

function main(config) {
  const rawProxies = (config.proxies || []).filter(p => p && p.name);
  config.proxies = rawProxies;

  const allNames = rawProxies.map(p => p.name);
  const infoRegex = /(剩余|流量|到期|官网|官網|重置|套餐|网址|網址|群组|频道|备用|邀请|返利|更新订阅|Expire|Traffic|Official)/i;
  const hkCnRegex = /(香港|港|\bHK\b|Hong\s*Kong|澳门|澳|\bMO\b|Macau|中国|大陆|\bCN\b|China|回国)/i;
  const aiTier1Regex = /(家宽|住宅|Residential|ISP|IIJ|HiNet|AI专用|原生)/i;
  const aiRegionRegex = /(日本|东京|大阪|\bJP\b|新加坡|狮城|\bSG\b|美国|洛杉矶|硅谷|\bUS\b|台湾|台北|\bTW\b)/i;

  const realNames = allNames.filter(n => !infoRegex.test(n));
  const dailyPool = realNames.length ? realNames : allNames;
  const nonHkPool = realNames.filter(n => !hkCnRegex.test(n));
  const tier1 = nonHkPool.filter(n => aiTier1Regex.test(n));
  const tier2 = nonHkPool.filter(n => !tier1.includes(n) && aiRegionRegex.test(n));
  const aiPool = tier1.length ? [...tier1, ...tier2] : (nonHkPool.length ? nonHkPool : dailyPool);

  config["proxy-groups"] = [
    { name: "Daily", type: "select", proxies: ["Auto-Fast", "Fallback-Daily", "DIRECT", ...dailyPool] },
    { name: "AI-Route", type: "select", proxies: ["AI-Auto", "AI-Fallback", ...aiPool, "Daily"] },
    { name: "AI-Auto", type: "url-test", url: "https://www.gstatic.com/generate_204", interval: 300, tolerance: 80, proxies: tier1.length ? tier1 : aiPool },
    { name: "AI-Fallback", type: "fallback", url: "https://www.gstatic.com/generate_204", interval: 300, proxies: aiPool },
    { name: "Auto-Fast", type: "url-test", url: "https://www.gstatic.com/generate_204", interval: 300, tolerance: 50, proxies: dailyPool },
    { name: "Fallback-Daily", type: "fallback", url: "https://www.gstatic.com/generate_204", interval: 300, proxies: dailyPool },
  ];

  config.dns = {
    enable: true,
    ipv6: false,
    "enhanced-mode": "fake-ip",
    "fake-ip-range": "198.18.0.1/16",
    "fake-ip-filter": ["+.lan", "+.local", "+.localhost", "time.*.com", "ntp.*.com"],
    "default-nameserver": ["223.5.5.5", "119.29.29.29"],
    nameserver: ["https://dns.alidns.com/dns-query", "https://doh.pub/dns-query"],
  };

  config.rules = [
    // 1. Block QUIC (UDP/443) to prevent streaming stalls on AI endpoints
    "AND,((NETWORK,UDP),(DST-PORT,443)),REJECT",
    // 2. Local / LAN always direct
    "IP-CIDR,127.0.0.0/8,DIRECT,no-resolve",
    "IP-CIDR,10.0.0.0/8,DIRECT,no-resolve",
    "IP-CIDR,172.16.0.0/12,DIRECT,no-resolve",
    "IP-CIDR,192.168.0.0/16,DIRECT,no-resolve",
    // 3. Dedicated AI Route (avoids HK region locks)
    "DOMAIN-SUFFIX,openai.com,AI-Route",
    "DOMAIN-SUFFIX,chatgpt.com,AI-Route",
    "DOMAIN-SUFFIX,oaistatic.com,AI-Route",
    "DOMAIN-SUFFIX,oaiusercontent.com,AI-Route",
    "DOMAIN-SUFFIX,gemini.google.com,AI-Route",
    "DOMAIN-SUFFIX,aistudio.google.com,AI-Route",
    "DOMAIN-SUFFIX,notebooklm.google.com,AI-Route",
    "DOMAIN-SUFFIX,googleapis.com,AI-Route",
    "DOMAIN-SUFFIX,clients6.google.com,AI-Route",
    "DOMAIN-SUFFIX,anthropic.com,AI-Route",
    "DOMAIN-SUFFIX,claude.ai,AI-Route",
    "DOMAIN-SUFFIX,perplexity.ai,AI-Route",
    "DOMAIN-SUFFIX,cursor.com,AI-Route",
    "DOMAIN-SUFFIX,x.ai,AI-Route",
    // 4. Domestic Direct & Global Fallback
    "GEOSITE,cn,DIRECT",
    "GEOIP,CN,DIRECT,no-resolve",
    "MATCH,Daily",
  ];
  return config;
}
"""


def api(base: str, method: str, path: str, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        f"{base}{path}",
        data=data,
        headers={"Content-Type": "application/json"} if data else {},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def upsert(base: str, plural: str, singular: str, name: str, payload: dict) -> None:
    try:
        api(base, "PATCH", f"/{singular}/{name}", payload)
    except urllib.error.HTTPError as exc:
        if exc.code in (404, 500):
            api(base, "POST", f"/{plural}", payload)
        else:
            raise


def main() -> None:
    env = load_dotenv(ROOT / ".env")
    base = env.get("SUB_STORE_API_BASE", "http://127.0.0.1:13001/sub/api").rstrip("/")

    # Collect SUB_1_*, SUB_2_*, ...
    sub_names = []
    for i in range(1, 20):
        url = env.get(f"SUB_{i}_URL", "").strip()
        if not url or "REPLACE_ME" in url:
            continue
        sid = f"sub-{i}"
        dname = env.get(f"SUB_{i}_NAME", sid).strip()
        ua = env.get(f"SUB_{i}_UA", "clash.meta/Sub-Store").strip()
        upsert(
            base,
            "subs",
            "sub",
            sid,
            {
                "name": sid,
                "displayName": dname,
                "source": "remote",
                "url": url,
                "ua": ua,
                "tag": ["airport"],
                "ignoreFailedRemoteSub": "enabled",
                "process": [{"type": "Regex Rename Operator", "args": [{"expr": "^", "now": f"[{dname}] "}]}],
            },
        )
        sub_names.append(sid)

    if not sub_names:
        raise SystemExit("No valid SUB_N_URL entries found in .env; copy .env.example to .env first.")

    upsert(
        base,
        "collections",
        "collection",
        "all-airports",
        {
            "name": "all-airports",
            "displayName": "All Merged Airports",
            "subscriptions": sub_names,
            "subscriptionTags": ["airport"],
            "ignoreFailedRemoteSub": "enabled",
            "process": [{"type": "Handle Duplicate Operator", "args": {"action": "rename", "position": "back", "template": "0 1 2 3 4 5 6 7 8 9", "link": "-"}}],
        },
    )

    for fname, disp, plat in (
        ("desktop", "Desktop Unified Profile (Mac / Windows)", "desktop"),
        ("mobile", "Mobile Unified Profile (iOS / Android)", "mobile"),
        ("share-airports", "Pure Airport Share Profile", "share"),
    ):
        script = RULE_SCRIPT_TEMPLATE.replace("__PLATFORM__", json.dumps(plat))
        upsert(
            base,
            "files",
            "file",
            fname,
            {
                "name": fname,
                "displayName": disp,
                "type": "mihomoProfile",
                "source": "local",
                "sourceType": "collection",
                "sourceName": "all-airports",
                "content": BASE_YAML,
                "process": [{"type": "Script Operator", "args": {"mode": "script", "content": script}}],
            },
        )

    print(f"Seeded {len(sub_names)} providers and 3 Mihomo profiles to {base}")
    for fname in ("desktop", "mobile", "share-airports"):
        print(f"  - {base}/file/{fname}")


if __name__ == "__main__":
    main()
