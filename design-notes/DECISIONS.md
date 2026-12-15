# Design decisions

Written by Claude on 2026-12-12 while building the site. This is the record of what was chosen and why, so a later edit can keep the logic or break it on purpose.

## Subject, audience, job

- Subject: Emma Zhao, a Duke University undergraduate positioned as an AI deployment and AI product person who understands pharma and works between China and the US.
- Audience: recruiters and hiring managers for Summer 2027 internships. They skim the home page in under a minute; a few open one case study.
- Job of the site: say what she does in one sentence, show the work, and make it obvious that she is honest about what AI did and what has been checked.

## Direction: an analyst's annotated brief

Her own tool, Trial Watch, writes briefs in which every fact is sourced and "Evidence insufficient" is an accepted answer. The site borrows that discipline as its form:

1. A **reading column with a margin**. The left gutter holds section names, the middle holds the text, the right margin holds annotations (hero notes, the facts of a case study). On narrower screens the margin folds under the text.
2. A **who-did-what ledger** on every case study: two columns, "What I did" and "What AI did" (or "What I don't claim" for the internship). A filled mark is hers, a ring is not.
3. A **review status** on every case study, set in the highlighter tint, and a "checking" line for every row of the work index. Unreviewed work is labeled as unreviewed.
4. An **evidence table** with three columns: the figure, what it counts, and how to read it. No figure appears without its scope.

The one bold element is the headline: a full sentence set large in a condensed grotesque. Everything else is quiet.

## Tokens

Colour (light / dark):

| Name | Light | Dark | Role |
|---|---|---|---|
| Ledger paper | `#f1f4ee` | `#14211c` | page background; a cool green-grey, not cream |
| Sheet | `#fafbf7` | `#1b2b25` | raised panels (ledger, row hover) |
| Bottle-green ink | `#14221c` | `#e8eee6` | text, heavy rules, the "looking for" block |
| Muted | `#4d5c55` | `#a6b5ac` | annotations and scope notes |
| Rule | `#c7d0c6` | `#34483e` | hairlines |
| Reviewer's carmine | `#b3124c` | `#ff8fb4` | the single accent: link underlines, status marks, list dashes |
| Highlighter | `#f3d3df` | `#5a2338` | review-status callout, text selection |

Every text pair passes WCAG AA (4.5:1); `python3 tools/check.py` prints the ratios. The lowest is 6.09:1.

Type:

- **Archivo** (variable, width and weight axes), set condensed (width 76 to 88) for the headline, headings, navigation, labels, figures and margin notes. A grotesque with a real condensed range lets a long sentence be a headline.
- **STIX Two Text** for all running text. It is the typeface of scientific publishing, which suits a pharma analyst, and it is not one of the usual portfolio serifs.
- Both are self-hosted WOFF2 under the SIL Open Font License. No request leaves the site.
- Body 18 to 19 px, line-height 1.6, reading column 40 rem (about 68 characters).

Layout: left-aligned throughout. Three zones on wide screens (11 rem gutter, 40 rem column, flexible margin), two zones from 52 rem, one column below. The headline starts at the far left edge; text starts at the second zone.

Motion: one moment. On the home page the three margin notes arrive in sequence after load, like annotations being added. Hover and theme changes use short colour transitions. Everything is disabled under `prefers-reduced-motion`.

## What I changed after checking the plan against the usual defaults

- First palette idea was off-white with a warm accent. That is the most common generated look, so the paper became a cool green-grey and the accent a carmine taken from a reviewer's pen.
- The "looking for" block began as a pale panel with a coloured left border (a stock callout). It became a solid ink block, which is plainer and louder.
- No uppercase labels, no monospace data labels, no numbered section markers, no arrows on links, no cards. Lists are ruled rows because the content is a register, not a gallery.
- Dates sit in their own column only in the experience timeline, where order is the information.

## Review rounds (screenshots in `screens/`)

1. **Round 1** (`r1-*`): hero worked. Problems: sections floated in too much empty space with the rule nearer the previous section than its own; mobile navigation wrapped and orphaned "Contact"; nothing on the home page showed the honesty that makes the case studies distinctive.
2. **Round 2** (`r2-*`): fixed spacing so each rule sits directly above its section; navigation fits one line at 390 px; added the checking line to each work row; replaced the callout with the ink block. Found: ledger column headings misaligned by 1 px; margin notes touched the ask block on tablet; lede wrapped raggedly; "checked by a person" overstated a review that was partly done by AI.
3. **Round 3** (`r3-*`): fixed those. Found: the 404 headline collided with its paragraph; units split across lines on mobile ("1.99 / TB"). Fixed both (`final-*`).

4. **Round 4, 2026-12-14** (a second AI session; details and the QA table in `BUILD_NOTES.md`): two new case studies in the same form; the work register grew to seven rows plus Agent Office under "Also live"; small-screen focus order, tap-target sizes, page-title length, link names and font-swap reflow fixed; a print layout that turns the home page into a one-page profile. The print page keeps the register idea (ruled rows, status mark and checking line per project) and drops colour.

## Checks run

- Nu HTML Checker (vnu) on all pages, CSS and SVG: no errors.
- html-validate (recommended rules): no errors.
- `tools/check.py`: internal links and anchors, one `h1` per page, no skipped heading levels, banned strings (no GPA, no phone, school name), contrast.
- Horizontal overflow measured at 390, 900 and 1440 px: none.

## Known limits

- Screenshots were taken in Chrome only. Safari and Firefox were not tested.
- No user testing and no screen-reader pass beyond semantic structure and keyboard focus styles.
