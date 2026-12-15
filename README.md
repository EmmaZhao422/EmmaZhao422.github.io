# emmazhao422.github.io

Emma Zhao's portfolio site. Plain HTML and CSS, one small script for the dark-mode switch, no framework, no tracking, no third-party requests.

Built by Claude (AI) at Emma's direction on 2026-12-12; a second AI round on 2026-12-14 added two case studies, QA fixes and a print layout. Later on 2026-12-14 an AI agent checked every first-person sentence against evidence and rewrote the ones the evidence did not support (`design-notes/REVIEW_FOR_EMMA.md`). That check was done by AI, not by Emma: she has not yet reviewed the wording. See "What Emma must do before publishing" below.

## Structure

```
content/site.json      every word on the site, with a source for each fact
content/links.json     every outbound URL (projects, GitHub, email, resume)
build.py               turns the two files above into the pages (Python 3, standard library only)
assets/site.css        all styling; colours and fonts are variables at the top
assets/site.js         the dark-mode switch
assets/fonts/          Archivo and STIX Two Text (SIL Open Font License, licence files included)
assets/og.png          link-preview image
favicon.svg            EZ monogram

index.html             generated: home page
work/<name>/index.html generated: seven case studies
404.html               generated: not-found page
sitemap.xml robots.txt generated

tools/check.py         link, heading, contrast and banned-word checks
tools/claims.py        prints the table of every statement and its source
tools/shoot.py         screenshots (needs Playwright and Chrome)
tools/og.py            regenerates assets/og.png from the headline
tools/review_list.py   regenerates design-notes/REVIEW_FOR_EMMA.md (first-person sentences with the AI check of 2026-12-14, in Chinese)
design-notes/          design decisions, build notes with the claims table, the review checklist, screenshots
```

The generated pages are committed, so GitHub Pages serves the repository as it is. `.nojekyll` tells Pages not to process it.

## Edit the content

1. Change the words in `content/site.json`, or a URL in `content/links.json`.
2. Run:

   ```bash
   python3 build.py
   python3 tools/check.py
   ```

3. Preview at http://localhost:8000 with `python3 -m http.server 8000` (run it from this folder; the pages use root-relative paths, so opening the files directly will not load the styles).
4. Commit the changed content file and the regenerated pages together.

Do not edit `index.html`, `404.html` or anything under `work/` by hand. The next build overwrites them.

Notes on `site.json`:

- An item is either plain text or `{"t": "the text", "src": "where the fact comes from"}`. `src` is never shown on the site. Keep it up to date; it is how a claim gets traced.
- To add a case study, copy one object in the `work` list, give it a new `slug`, and rebuild. The page, the index row, the sitemap entry and the previous/next links follow.
- Pharma Event Radar and Pharma Talent Atlas became full case studies on 2026-12-14. Agent Office is the one entry left in `in_development` (shown under the heading in `in_development_title`); its links are `agent_office_live`, `agent_office` and `agent_office_agents` in `links.json`.
- Live figures on the two new pages are dated. Their sources, and the value each number has in its source, are in `design-notes/BUILD_NOTES.md`.
- Leave a link empty (`""`) in `links.json` to hide it.

## Deploy to GitHub Pages

1. The repository `EmmaZhao422/EmmaZhao422.github.io` already exists (created 2026-12-12).
2. Push this folder to its `main` branch:

   ```bash
   git remote add origin https://github.com/EmmaZhao422/EmmaZhao422.github.io.git
   git push -u origin main
   ```

3. In the repository: Settings, Pages, Source "Deploy from a branch", branch `main`, folder `/ (root)`.
4. Wait a minute, then open https://emmazhao422.github.io/.

The existing project sites (`/trial-watch/`, `/outbound/`, `/glp1-writers/`, `/sidenote/`, `/earth-diary/`, `/pharma-event-radar/`, `/pharma-talent-atlas/`, `/agent-office/`) are served from their own repositories and keep working. Do not create folders with those names in this repository; a folder here would take over that address.

Everything in the repository is public once deployed, including `content/site.json` (with its source notes) and `design-notes/`.

## What Emma must do before publishing

- ~~Add the resume.~~ Done 2026-12-14: `Emma_Zhao_Resume.pdf` at the top level is the file Emma supplied (her base resume with the phone number removed at her request; one page). To replace it, overwrite the file under the same name; `tools/check.py` fails if it is missing.
- ~~Confirm the LinkedIn address.~~ Done 2026-12-14: Emma gave the address in `links.json` under `linkedin`; it shows in the contact section, the footer and the printed profile.
- **Read the first-person sentences, above all the rewritten ones.** On 2026-12-14 Emma asked that the checklist be verified for her. An AI agent did that: `design-notes/REVIEW_FOR_EMMA.md` lists every first-person sentence by page, in Chinese, with a status (supported, rewritten, cut, new), the evidence, and for a rewritten sentence the old wording. The results are stored in `design-notes/verification_2026-12-14.json`. This is an AI check against documents, several of them written by AI. It is not Emma's approval, and nobody should describe the copy as reviewed by her until she has read it.
- **Keep the checklist current.** After changing a first-person sentence in `content/site.json`, run `python3 tools/review_list.py`. A sentence the check has not seen is listed as "未核对" (not checked).
- **Read every claim.** `python3 tools/claims.py` prints each statement on the site next to its source. Facts about work experience come from the base resume, the evidence library and the LinkedIn backup. Facts about the live projects come from each project's repository as it stood on 2026-12-14 (commits in `design-notes/BUILD_NOTES.md`); if a repository changes, the site should too. Figures that move are written with their date ("as of 14 December 2026").
- **Rewrite "How I work with AI" in her own words.** It is assembled from documented practice, but it speaks in the first person.
- **Decide about GLP-1 Writers.** Its page says, truthfully, that she has not yet reviewed the first release. Either review the project and update the page, or accept that wording.
- **Check what may be public** from the OpenBayes internship (corpus sizes, the snapshot success rate, the benchmark).
- **Add a who-did-what note for Earth Diary** if AI wrote part of it; its README does not say.

## Printing

The home page prints as a one-page profile (Letter or A4): File, Print in the browser. What is shown and hidden is described in `design-notes/BUILD_NOTES.md`. It was checked in Chrome only.

## Rules the content follows

- School is written only as "Duke University". No GPA, no phone number, no street address.
- Numbers keep their unit and scope (a corpus size is not a completed count; a snapshot is not a final rate).
- Where AI did the work, the page says so.

`tools/check.py` fails the build check if a GPA, the phone number or the other campus name appears in the pages, if a LinkedIn address other than the confirmed one appears, or if the resume PDF is missing.

## Design

The direction, palette, typefaces and the three review rounds are recorded in `design-notes/DECISIONS.md`. Screenshots are in `design-notes/screens/`.
