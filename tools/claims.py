#!/usr/bin/env python3
"""Print a Markdown table mapping every sourced statement in content/site.json to its source.
    python3 tools/claims.py > claims.md"""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
site = json.loads((ROOT / "content/site.json").read_text(encoding="utf-8"))
rows = []

def where(path):
    out = []
    for p in path:
        out.append(str(p))
    return ".".join(out)

def walk(node, path):
    if isinstance(node, dict):
        if "src" in node:
            text = node.get("t") or " / ".join(x for x in (node.get("figure"), node.get("measures"), node.get("scope")) if x)
            if node.get("h"): text = node["h"] + " " + text
            if node.get("dates") and "t" in node: text = node["dates"] + ": " + text
            rows.append((where(path), text, node["src"]))
        for k, v in node.items():
            if k not in ("t", "src"): walk(v, path + [k])
    elif isinstance(node, list):
        for i, v in enumerate(node):
            label = v.get("slug") or v.get("title") or v.get("org") or i if isinstance(v, dict) else i
            walk(v, path + [label])

walk(site, [])
print("| # | Where on the site | Statement | Source |")
print("|---|---|---|---|")
for i, (w, text, src) in enumerate(rows, 1):
    text = text.replace("|", "\\|").replace("\u00a0", " ")
    print(f"| {i} | `{w}` | {text} | {src} |")
