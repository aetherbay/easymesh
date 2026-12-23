"""Offline EasyMesh placement planner. No network or system changes."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

REQUIRES = {
    "home": set(), "airport": set(), "gateway": {"always"},
    "overlay": {"always"}, "mesh": {"always", "reachable"},
    "mobile": {"always", "reachable"}, "relay": {"always", "reachable"},
    "remote": {"always", "compute"}, "storage": {"storage"},
    "public-pull": {"always", "reachable", "https"},
}
CAPS = set().union(*REQUIRES.values()) | {"desktop", "subnet", "docker"}


def plan(data):
    nodes, services = data["nodes"], data["services"]
    if not isinstance(nodes, dict) or not isinstance(services, dict) or not services:
        raise ValueError("expected nodes and nonempty services maps")
    for node, caps in nodes.items():
        if not re.fullmatch(r"[a-z][a-z0-9-]*", node) or not isinstance(caps, list) or set(caps) - CAPS:
            raise ValueError("invalid node or capabilities: " + node)
    lines = []
    for name, node in services.items():
        if name not in REQUIRES or node not in nodes:
            raise ValueError("unknown service or node: " + name)
        missing = REQUIRES[name] - set(nodes[node])
        if missing:
            raise ValueError(f"{name} on {node} needs {sorted(missing)}")
        lines.append(f"{node:16} {name}")
    for child, parent in [("mobile", "mesh"), ("public-pull", "airport")]:
        if child in services and parent not in services:
            raise ValueError(f"{child} needs {parent}")
    return lines


def homepage(data):
    if "home" not in data["services"]:
        raise ValueError("enable home first")
    cards = []
    for label, url in data.get("links", {}).items():
        u = urlsplit(url)
        if u.scheme not in ("http", "https") or not u.hostname or u.username is not None or u.query or u.fragment:
            raise ValueError("use plain HTTP(S) service links without credentials")
        cards.append(f'<a rel="noreferrer" href="{html.escape(url)}">{html.escape(label)}</a>')
    return """<!doctype html><html lang="zh"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EasyMesh Home</title><style>
body{background:#101825;color:#eff6ff;font:17px system-ui;margin:12vh auto;width:min(90%,900px)}
h1{letter-spacing:-.04em;font-size:clamp(32px,6vw,64px)}
main{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}
a{padding:24px;border:1px solid #38516e;border-radius:18px;background:#19283c;color:inherit;text-decoration:none}
a:hover,a:focus{border-color:#6ee7d6;color:#6ee7d6}small{color:#6ee7d6}
</style><small>PERSONAL NETWORK</small><h1>EasyMesh Home</h1><main>""" + "".join(cards) + "</main></html>"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("file", type=Path)
    cli.add_argument("--home", type=Path, help="create a new standalone HTML file")
    args = cli.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        print(*plan(data), sep="\n")
        if args.home:
            page = homepage(data)
            with args.home.open("x", encoding="utf-8") as out:
                out.write(page)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        cli.error(str(error))
