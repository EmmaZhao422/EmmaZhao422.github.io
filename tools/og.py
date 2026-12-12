#!/usr/bin/env python3
"""Render assets/og.png (1200x630 link-preview image) from the home headline."""
import html, json, os, shutil
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent.parent
site = json.loads((ROOT / "content/site.json").read_text(encoding="utf-8"))
headline = site["home"]["headline"]["t"]
import base64
font = "data:font/woff2;base64," + base64.b64encode((ROOT / "assets/fonts/archivo-latin-wdth-normal.woff2").read_bytes()).decode()
doc = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:A;src:url({font});font-weight:100 900;font-stretch:62% 125%}}
body{{margin:0;width:1200px;height:630px;background:#f1f4ee;color:#14221c;font-family:A;display:flex;flex-direction:column;justify-content:space-between;padding:64px 72px;box-sizing:border-box}}
h1{{margin:0;font-weight:680;font-stretch:76%;font-size:92px;line-height:.98;letter-spacing:-.012em;max-width:1000px}}
p{{margin:0;font-size:30px;font-weight:620;font-stretch:84%;display:flex;justify-content:space-between;border-top:3px solid #14221c;padding-top:22px}}
span{{color:#b3124c}}</style>
<h1>{html.escape(headline)}</h1><p>Emma Zhao <span>emmazhao422.github.io</span></p>"""
exe = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    page = b.new_page(viewport={"width": 1200, "height": 630})
    page.set_content(doc); page.evaluate("document.fonts.ready"); page.wait_for_timeout(300)
    page.screenshot(path=str(ROOT / "assets/og.png")); b.close()
print("wrote assets/og.png")
