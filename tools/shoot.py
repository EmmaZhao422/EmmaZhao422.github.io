#!/usr/bin/env python3
"""Screenshot the built site.  python3 tools/shoot.py <round-name>
Serves the repo root on a local port, then captures desktop, mobile and dark views
into design-notes/screens/<round-name>-*.png. Needs: pip install playwright, and Chrome/Chromium."""
import functools, http.server, os, shutil, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "design-notes" / "screens"
name = sys.argv[1] if len(sys.argv) > 1 else "shot"
full = "--viewport" not in sys.argv

class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def send_error(self, code, message=None, explain=None):
        if code == 404:  # mimic GitHub Pages
            body = (ROOT / "404.html").read_bytes()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)
        else:
            super().send_error(code, message, explain)

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(ROOT)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_address[1]}"
exe = os.environ.get("CHROME") or shutil.which("google-chrome") or shutil.which("chromium")

PAGES = [("home", "/"), ("case", "/work/trial-watch/"), ("case-ob", "/work/openbayes-pipelines/"), ("404", "/nope")]
VIEWS = [("desktop", 1440, 900, "light"), ("mobile", 390, 844, "light"), ("desktop-dark", 1440, 900, "dark"),
         ("mobile-dark", 390, 844, "dark"), ("tablet", 900, 1100, "light")]
only = [a for a in sys.argv[2:] if not a.startswith("--")]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
    for vname, w, h, scheme in VIEWS:
        ctx = b.new_context(viewport={"width": w, "height": h}, color_scheme=scheme, device_scale_factor=1, reduced_motion="reduce")
        page = ctx.new_page()
        for pname, path in PAGES:
            if only and f"{pname}-{vname}" not in only and pname not in only: continue
            if vname in ("mobile-dark", "tablet") and pname not in ("home", "case"): continue
            page.goto(base + path); page.wait_for_load_state("networkidle"); page.evaluate("document.fonts.ready")
            overflow = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
            anchor = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--at=")), None)
            if anchor:
                page.evaluate("s => document.querySelector(s).scrollIntoView({block: 'start', behavior: 'instant'})", anchor)
            f = OUT / f"{name}-{pname}-{vname}.png"
            page.screenshot(path=str(f), full_page=full)
            print(f.name, "h-overflow:", overflow)
        ctx.close()
    b.close()
