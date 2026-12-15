#!/usr/bin/env python3
"""Build the site from content/site.json and content/links.json.

    python3 build.py

Standard library only. Writes index.html, work/<slug>/index.html, 404.html,
sitemap.xml and robots.txt into the repository root, which GitHub Pages serves.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = json.loads((ROOT / "content" / "site.json").read_text(encoding="utf-8"))
LINKS = json.loads((ROOT / "content" / "links.json").read_text(encoding="utf-8"))
BASE = LINKS["site_url"].rstrip("/")
BUILD_DATE = "2026-12-14"


def t(item):
    """Text of a content item, which is either a string or {"t": ..., "src": ...}."""
    return item["t"] if isinstance(item, dict) else item


def e(item):
    return html.escape(t(item), quote=True)


def link(key):
    return LINKS.get(key, "")


def ext(url):
    return ' rel="noopener"' if url.startswith("http") else ""


# ---------------------------------------------------------------- page shell

def head(title, description, path, og_type="website", extra="", page=""):
    url = BASE + path
    og_alt = html.escape(f"{t(SITE['home']['headline'])} {SITE['site']['name']}, {BASE.replace('https://', '')}", quote=True)
    return f"""<!DOCTYPE html>
<html lang="en"{page}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<meta name="robots" content="noindex, nofollow">  <!-- REVIEW GATE: remove this line (and fix robots.txt) once Emma has approved the copy -->
<link rel="canonical" href="{url}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#f1f4ee" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#14211c" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{html.escape(SITE['site']['name'])}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(description, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/png">
<meta property="og:image:alt" content="{og_alt}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title, quote=True)}">
<meta name="twitter:description" content="{html.escape(description, quote=True)}">
<meta name="twitter:image" content="{BASE}/assets/og.png">
<meta name="twitter:image:alt" content="{og_alt}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/archivo-latin-wdth-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/stix-two-text-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script>try{{var m=localStorage.getItem("theme");if(m)document.documentElement.dataset.theme=m}}catch(e){{}}</script>
{extra}</head>
"""


def header(current=""):
    items = [("Work", "/#work"), ("Experience", "/#experience"), ("Skills", "/#skills"),
             ("Working with AI", "/#working-with-ai"), ("Contact", "/#contact")]
    nav = "".join(f'<li><a href="{href}">{label}</a></li>' for label, href in items)
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="wordmark" href="/" translate="no">Emma Zhao</a>
    <nav aria-label="Main"><ul>{nav}</ul></nav>
    <button class="theme" type="button" id="theme-toggle">Dark mode</button>
  </div>
</header>
<main id="main">
"""


def footer():
    gh, li = link("github"), link("linkedin")
    li_html = f' <span class="sep" aria-hidden="true">/</span> <a href="{li}"{ext(li)}>LinkedIn</a>' if li else ""
    return f"""</main>
<footer class="site-footer">
  <div class="wrap foot">
    <p>{e(SITE['site']['colophon'])}</p>
    <p><a href="mailto:{link('email')}">{link('email')}</a> <span class="sep" aria-hidden="true">/</span> <a href="{gh}"{ext(gh)}>GitHub</a>{li_html} <span class="sep" aria-hidden="true">/</span> <a href="/#work">All work</a></p>
  </div>
</footer>
<script src="/assets/site.js" defer></script>
</body>
</html>
"""


def status(kind, label):
    return f'<span class="status status-{kind}">{html.escape(label)}</span>'


def section(sid, title, body, extra_class=""):
    return f"""<section class="band {extra_class}" id="{sid}" aria-labelledby="{sid}-h">
  <div class="wrap row">
    <h2 class="label" id="{sid}-h">{html.escape(title)}</h2>
{body}
  </div>
</section>
"""


# ---------------------------------------------------------------------- home

def home():
    h = SITE["home"]
    notes = "".join(f'<li>{e(n)}</li>' for n in h["notes"])
    person = {"@context": "https://schema.org", "@type": "Person", "name": SITE["site"]["name"], "url": BASE + "/",
              "sameAs": [u for u in (link("github"), link("linkedin")) if u],
              "alumniOf": {"@type": "CollegeOrUniversity", "name": SITE["education"]["school"]}}
    ld = '<script type="application/ld+json">' + json.dumps(person) + "</script>\n"
    out = head(SITE["site"]["title"], SITE["site"]["description"], "/", extra=ld, page=' class="home"')
    out += header()
    out += f"""<section class="hero" aria-labelledby="hero-h">
  <div class="wrap">
    <p class="print-only print-id"><strong>{e(SITE['site']['name'])}</strong> <span>{link('email')}</span> <span>{link('github').replace('https://', '')}</span>{('<span>' + link('linkedin').replace('https://www.', '').rstrip('/') + '</span>') if link('linkedin') else ''} <span>{BASE.replace('https://', '')}</span></p>
    <h1 id="hero-h">{e(h['headline'])}</h1>
    <div class="row hero-row">
      <div class="main">
        <p class="lede">{e(h['lede'])}</p>
        <div class="seeking">
          <h2>{e(h['seeking_title'])}</h2>
          <p>{e(h['seeking'])}</p>
          <p class="actions"><a class="button" href="mailto:{link('email')}">Email {link('email')}</a> <a class="quiet" href="#work">See the work</a></p>
        </div>
      </div>
      <ul class="note margin-notes">{notes}</ul>
    </div>
  </div>
</section>
"""

    # Work index
    rows = ""
    for w in SITE["work"]:
        rows += f"""      <li class="entry">
        <h3><a href="/work/{w['slug']}/">{e(w['title'])}</a></h3>
        <p class="kicker">{e(w['kicker'])}</p>
        <p class="state">{status(w['status_kind'], w['status'])}<span class="check">{e(w['check'])}</span></p>
      </li>
"""
    dev = ""
    for w in SITE["in_development"]:
        url = link(w["link"])
        extra = []
        if link(w.get("repo", "")):
            r = link(w["repo"])
            extra.append(f'<a class="raised" href="{r}"{ext(r)} aria-label="Source on GitHub: {e(w["title"])}">Source on GitHub</a>')
        if link(w.get("more", "")):
            m = link(w["more"])
            extra.append(f'<a class="raised" href="{m}"{ext(m)}>{html.escape(w["more_label"])}</a>')
        dev += f"""      <li class="entry">
        <h3><a href="{url}"{ext(url)}>{e(w['title'])}</a></h3>
        <p class="kicker">{e(w['kicker'])}</p>
        <p class="state">{status(w.get('status_kind', 'dev'), w['status'])}<span class="check">{'; '.join(extra)}</span></p>
      </li>
"""
    more = ""
    for m in SITE["more_projects"]:
        ls = " ".join(f'<a href="{link(k)}"{ext(link(k))}' + (f' aria-label="{html.escape(lbl)}: {e(m["title"])}"' if lbl == "Source" else "") + f'>{html.escape(lbl)}</a>' for lbl, k in m["links"] if link(k))
        ls = f'<p class="links">{ls}</p>' if ls else ""
        more += f"""      <li>
        <h3>{e(m['title'])}</h3>
        <p>{e(m['text'])}</p>
        {ls}
      </li>
"""
    body = f"""    <div class="wide">
      <p class="intro">{e(SITE['work_intro'])}</p>
      <ol class="index">
{rows}      </ol>
      <h3 class="sub sub-dev">{e(SITE.get('in_development_title', 'In development'))}</h3>
      <ul class="index index-dev">
{dev}      </ul>
      <h3 class="sub sub-more">Smaller projects</h3>
      <ul class="more">
{more}      </ul>
    </div>
"""
    out += section("work", "Selected work", body)

    # Experience
    tl = ""
    for x in SITE["experience"]:
        pts = "".join(f"<li>{e(p)}</li>" for p in x["points"])
        case = f'<p class="links"><a href="/work/{x["case"]}/">Read the case study</a></p>' if x.get("case") else ""
        tl += f"""      <li class="job">
        <p class="when">{e(x['dates'])}<span class="place">{e(x['place'])}</span></p>
        <div class="what">
          <h3>{e(x['org'])}</h3>
          <p class="role">{e(x['role'])}</p>
          <ul>{pts}</ul>
          {case}
        </div>
      </li>
"""
    also = "".join(f'<li class="job"><p class="when">{e(a["dates"])}</p><div class="what"><p>{e(a)}</p></div></li>\n' for a in SITE["also"])
    ed = SITE["education"]
    body = f"""    <div class="wide">
      <ol class="timeline">
{tl}      </ol>
      <h3 class="sub">Leadership and campus projects</h3>
      <ol class="timeline compact">
{also}      </ol>
      <h3 class="sub">Education</h3>
      <ol class="timeline compact">
        <li class="job"><p class="when">{e(ed['dates'])}</p><div class="what"><p><strong>{e(ed['school'])}</strong><br>{e(ed['degree'])}</p></div></li>
      </ol>
    </div>
"""
    out += section("experience", "Experience", body)

    # Skills
    sk = "".join(f"<div><dt>{e(s['group'])}</dt><dd>{e(s['items'])}</dd></div>" for s in SITE["skills"])
    body = f"""    <div class="main">
      <dl class="skills">{sk}</dl>
    </div>
    <p class="note">{e(SITE['skills_intro'])}</p>
"""
    out += section("skills", "Skills", body)

    # AI note
    a = SITE["ai_note"]
    pts = "".join(f"<li><strong>{e(p['h'])}</strong> {e(p)}</li>" for p in a["points"])
    body = f"""    <div class="main prose">
      <p class="lead">{e(a['intro'])}</p>
      <ul class="principles">{pts}</ul>
    </div>
"""
    out += section("working-with-ai", a["title"], body)

    # Contact
    c = SITE["contact"]
    gh, li, cv = link("github"), link("linkedin"), link("resume_pdf")
    items = f'<div><dt>Email</dt><dd><a href="mailto:{link("email")}">{link("email")}</a></dd></div>'
    items += f'<div><dt>GitHub</dt><dd><a href="{gh}"{ext(gh)}>{gh.replace("https://", "")}</a></dd></div>'
    if li:
        items += f'<div><dt>LinkedIn</dt><dd><a href="{li}"{ext(li)}>{li.replace("https://www.", "").rstrip("/")}</a></dd></div>'
    if cv:
        items += f'<div><dt>Resume</dt><dd><a href="{cv}">{e(c["resume_label"])}</a></dd></div>'
    body = f"""    <div class="main">
      <p class="lead">{e(c['text'])}</p>
      <dl class="contact">{items}</dl>
    </div>
"""
    out += section("contact", c["title"], body)
    out += footer()
    return out


# ---------------------------------------------------------------- case study

def case(w, prev_w, next_w):
    path = f"/work/{w['slug']}/"
    title = f"{w['title']}: {w['kicker']} | Emma Zhao"
    if len(title) > 70:  # search results and validators cut long titles; the kicker is on the page itself
        title = f"{w['title']}, a case study | Emma Zhao"
    desc = t(w["summary"])
    if len(desc) > 300:  # keep link previews readable: whole sentences up to about 300 characters
        cut = desc[:300].rfind(". ")
        desc = desc[:cut + 1] if cut > 80 else desc
    out = head(title, desc, path, "article")
    out += header()
    facts = "".join(f"<div><dt>{html.escape(k)}</dt><dd>{e(v)}</dd></div>" for k, v in w["facts"])
    facts = f"<div><dt>Status</dt><dd>{status(w['status_kind'], w['status'])}</dd></div>" + facts
    btns = ""
    for i, (lbl, key) in enumerate(w["links"]):
        if link(key):
            cls = "button" if i == 0 else "quiet"
            btns += f'<a class="{cls}" href="{link(key)}"{ext(link(key))}>{html.escape(lbl)}</a> '
    btns = f'<p class="actions">{btns}</p>' if btns else ""
    out += f"""<article class="case">
<header class="case-head">
  <div class="wrap">
    <p class="crumb"><a href="/#work">Selected work</a></p>
    <h1>{e(w['title'])}</h1>
    <p class="kicker">{e(w['kicker'])}</p>
    <div class="row">
      <div class="main">
        <p class="lede">{e(w['summary'])}</p>
        {btns}
      </div>
      <dl class="note facts">{facts}</dl>
    </div>
  </div>
</header>
"""
    out += f"""<section class="band review" aria-labelledby="review-h">
  <div class="wrap row">
    <h2 class="label" id="review-h">{html.escape(w.get('review_label', 'Review status'))}</h2>
    <p class="main callout">{e(w['review'])}</p>
  </div>
</section>
"""
    out += section("problem", "The problem", '    <div class="main prose">' + "".join(f"<p>{e(p)}</p>" for p in w["problem"]) + "</div>\n")
    out += section("built", "What was built", '    <div class="main prose"><ul class="plain">' + "".join(f"<li>{e(p)}</li>" for p in w["built"]) + "</ul></div>\n")

    lg = w["ledger"]
    left = "".join(f"<li>{e(p)}</li>" for p in lg["left"])
    right = "".join(f"<li>{e(p)}</li>" for p in lg["right"])
    body = f"""    <div class="wide ledger">
      <div class="col"><h3>{e(lg['left_title'])}</h3><ul>{left}</ul></div>
      <div class="col"><h3>{e(lg['right_title'])}</h3><ul>{right}</ul></div>
    </div>
"""
    out += section("who-did-what", "Who did what", body)

    rows = ""
    for ev in w["evidence"]:
        rows += f"""<tr><th scope="row">{e(ev['figure'])}</th><td>{e(ev['measures'])}</td><td>{e(ev['scope'])}</td></tr>\n"""
    body = f"""    <div class="wide">
      <table class="evidence">
        <thead><tr><th scope="col">Figure</th><th scope="col">What it counts</th><th scope="col">How to read it</th></tr></thead>
        <tbody>
{rows}        </tbody>
      </table>
    </div>
"""
    out += section("evidence", "Evidence", body)
    if w.get("limits"):
        out += section("limits", "Limits and next steps", '    <div class="main prose"><ul class="plain">' + "".join(f"<li>{e(p)}</li>" for p in w["limits"]) + "</ul></div>\n")

    out += f"""<nav class="band pager" aria-label="More case studies">
  <div class="wrap row">
    <p class="label">Keep reading</p>
    <div class="wide pair">
      <a href="/work/{prev_w['slug']}/"><span>Previous</span><strong>{e(prev_w['title'])}</strong></a>
      <a href="/work/{next_w['slug']}/"><span>Next</span><strong>{e(next_w['title'])}</strong></a>
    </div>
  </div>
</nav>
</article>
"""
    out += footer()
    return out


def not_found():
    n = SITE["not_found"]
    out = head(f"Page not found | {SITE['site']['name']}", t(n["text"]), "/404.html")
    out = out.replace('<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"')
    out += header()
    works = "".join(f'<li><a href="/work/{w["slug"]}/">{e(w["title"])}</a></li>' for w in SITE["work"])
    out += f"""<section class="hero lost">
  <div class="wrap">
    <p class="crumb">Error 404</p>
    <h1>{e(n['title'])}</h1>
    <div class="row"><div class="main">
      <p class="lede">{e(n['text'])}</p>
      <p class="actions"><a class="button" href="/">Go to the home page</a></p>
      <ul class="plain">{works}</ul>
    </div></div>
  </div>
</section>
"""
    out += footer()
    return out


def tidy(page):
    """Drop blank and whitespace-only lines left by empty template slots."""
    return "\n".join(line.rstrip() for line in page.splitlines() if line.strip()) + "\n"


def main():
    works = SITE["work"]
    pages = ["/"]
    (ROOT / "index.html").write_text(tidy(home()), encoding="utf-8")
    for i, w in enumerate(works):
        d = ROOT / "work" / w["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(tidy(case(w, works[i - 1], works[(i + 1) % len(works)])), encoding="utf-8")
        pages.append(f"/work/{w['slug']}/")
    (ROOT / "404.html").write_text(tidy(not_found()), encoding="utf-8")
    urls = "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n" for p in pages)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
        encoding="utf-8")
    # REVIEW GATE: not indexed until Emma approves the copy. To open: change "Disallow: /" to "Allow: /" here
    # and remove the noindex meta tag near the top of this file, then run build.py again.
    (ROOT / "robots.txt").write_text(f"User-agent: *\nDisallow: /\n", encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Built {len(pages)} pages + 404, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
