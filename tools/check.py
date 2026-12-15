#!/usr/bin/env python3
"""Checks on the built site: internal links and anchors resolve, every page has one h1,
headings do not skip levels, images/ids are sane, banned strings are absent, colour contrast passes.
    python3 tools/check.py"""
import re, sys
from html.parser import HTMLParser
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
pages = [ROOT / "index.html", ROOT / "404.html"] + sorted((ROOT / "work").glob("*/index.html"))
problems = []

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.ids = []; s.hrefs = []; s.heads = []; s.srcs = []
    def handle_starttag(s, tag, attrs):
        a = dict(attrs)
        if "id" in a: s.ids.append(a["id"])
        if tag == "a" and "href" in a: s.hrefs.append(a["href"])
        if tag in ("link", "script", "img") and (a.get("href") or a.get("src")): s.srcs.append(a.get("href") or a.get("src"))
        if re.fullmatch(r"h[1-6]", tag): s.heads.append(int(tag[1]))

parsed = {}
for f in pages:
    p = P(); p.feed(f.read_text(encoding="utf-8")); parsed[f] = p

def target(path):
    path = path.split("?")[0]
    f = ROOT / path.lstrip("/")
    if path.endswith("/"): f = f / "index.html"
    return f

n_links = 0
for f, p in parsed.items():
    rel = f.relative_to(ROOT)
    if len(set(p.ids)) != len(p.ids): problems.append(f"{rel}: duplicate id")
    if p.heads.count(1) != 1: problems.append(f"{rel}: {p.heads.count(1)} h1 elements")
    for a, b in zip(p.heads, p.heads[1:]):
        if b > a + 1: problems.append(f"{rel}: heading level jumps h{a} -> h{b}")
    for h in p.hrefs + p.srcs:
        if h.startswith(("http://", "https://", "mailto:")): continue
        n_links += 1
        path, _, frag = h.partition("#")
        tf = target(path) if path else f
        if path == "/Emma_Zhao_Resume.pdf":
            # The resume is Emma's own file (added 2026-12-14, phone number removed at her request). It must exist and be a PDF.
            if not tf.exists(): problems.append(f"{rel}: resume PDF missing ({path})")
            elif tf.read_bytes()[:5] != b"%PDF-": problems.append(f"{rel}: {path} is not a PDF")
            continue
        if not tf.exists(): problems.append(f"{rel}: broken link {h}"); continue
        if frag and tf.suffix == ".html":
            q = parsed.get(tf)
            if q and frag not in q.ids: problems.append(f"{rel}: missing anchor {h}")

text = "\n".join(f.read_text(encoding="utf-8") for f in pages)
for banned, why in [("Kunshan", "school must be written only as Duke University"), ("GPA", "no GPA"),
                    ("9196415694", "no phone number"), ("919-", "no phone number")]:
    if banned in text: problems.append(f"banned string present: {banned!r} ({why})")
# LinkedIn: only the address Emma confirmed on 2026-12-14 (content/links.json) may appear.
import json
_li = json.loads((ROOT / "content" / "links.json").read_text(encoding="utf-8")).get("linkedin", "")
for m in set(re.findall(r'https?://[a-z.]*linkedin\.com[^"\s<]*', text)):
    if m != _li: problems.append(f"unexpected LinkedIn address: {m}")

def lum(h):
    v = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    v = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in v]
    return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + 0.05) / (y + 0.05)
L = dict(paper="#f1f4ee", surface="#fafbf7", ink="#14221c", muted="#4d5c55", accent="#b3124c", mark="#f3d3df")
D = dict(paper="#14211c", surface="#1b2b25", ink="#e8eee6", muted="#a6b5ac", accent="#ff8fb4", mark="#5a2338")
for name, T in (("light", L), ("dark", D)):
    for fg, bg in [("ink", "paper"), ("ink", "surface"), ("muted", "paper"), ("muted", "surface"), ("accent", "paper"),
                   ("accent", "surface"), ("ink", "mark"), ("paper", "ink"), ("paper", "accent")]:
        r = ratio(T[fg], T[bg])
        print(f"contrast {name:5} {fg:>6} on {bg:<7} {r:5.2f}")
        if r < 4.5: problems.append(f"contrast {name} {fg} on {bg} = {r:.2f} (< 4.5)")

print(f"{len(pages)} pages, {n_links} internal links and assets checked")
if problems:
    print("\n".join("PROBLEM: " + x for x in problems)); sys.exit(1)
print("OK")
