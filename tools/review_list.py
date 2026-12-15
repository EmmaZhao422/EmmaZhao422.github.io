#!/usr/bin/env python3
"""Write design-notes/REVIEW_FOR_EMMA.md: every first-person sentence on the site, grouped by page,
with the source of the underlying fact, as a checklist for Emma (in Chinese).
    python3 tools/review_list.py
A sentence is listed when it uses I / my / me / mine, sits under a first-person heading
("What I did", "What I don't claim"), or is a resume-style line with the subject left out. Text comes from content/site.json; nothing is rewritten here.
The status column comes from design-notes/verification_2026-12-14.json: the result of the check an AI agent (not Emma) made on
2026-12-14 of every listed sentence against evidence it could read. A sentence that is not in that file is shown as "not checked"."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "content/site.json").read_text(encoding="utf-8"))
FP = re.compile(r"(?<![A-Za-z’'-])(I|I’m|I’ve|I’d|my|My|me|mine|Mine|myself)(?![A-Za-z-])")
NEW = {"pharma-event-radar", "pharma-talent-atlas"}
VER = json.loads((ROOT / "design-notes/verification_2026-12-14.json").read_text(encoding="utf-8"))
LABEL = {"supported": "✓ 有依据", "rewritten": "改写", "new": "新增", "cut": "删除"}
tally = {"supported": 0, "rewritten": 0, "new": 0, "cut": 0, "unchecked": 0}
seen = set()

def T(x): return x["t"] if isinstance(x, dict) else x
def S(x): return (x.get("src") if isinstance(x, dict) else "") or "（未记录来源）"
def fp(x): return bool(FP.search(T(x)))
def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z“])", text) if s.strip()]

out = []
def cell(x): return x.replace("|", "\\|").replace("\n", " ")
def page(title, url, slug=None):
    out.append(f"\n## {title}\n\n页面：{url}\n")
    page.slug = slug
def group(name):
    out.append(f"\n**{name}**\n")
    out.append("| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |")
    out.append("|---|---|---|---|")
def item(text, src, note=""):
    v = VER["items"].get(text)
    seen.add(text)
    if v is None:
        tally["unchecked"] += 1
        out.append(f"| ⚠ 未核对 | {cell(text)} | 这句话在 2026-12-14 的核对之后才出现或被改过，还没有人或 AI 核对。 | {cell(src)} |")
        return
    tally[v["status"]] += 1
    why = v["evidence"]
    if v["status"] == "rewritten": why = f"原句：“{v['old']}” → 改写原因：{why}"
    if note: why += f" 备注：{note}"
    out.append(f"| {LABEL[v['status']]} | {cell(text)} | {cell(why)} | {cell(src)} |")
def cuts(slug):
    rows = [c for c in VER["cut"] if c["page"] == slug]
    if not rows: return
    out.append("\n**已删除的句子**\n")
    out.append("| 状态 | 原来的句子 | 为什么删 |")
    out.append("|---|---|---|")
    for c in rows:
        tally["cut"] += 1
        out.append(f"| 删除 | {cell(c['old'])} | {cell(c['why'])} |")
def empty(msg): out.append(f"| | {msg} | | |")
def field(x, note="", only_fp=True, whole=False):
    """List the first-person sentences of one content item."""
    if whole:
        item(T(x), S(x), note); return 1
    n = 0
    for s in sentences(T(x)):
        if fp(s) or not only_fp:
            item(s, S(x), note); n += 1
    return n

count = 0
# ------------------------------------------------------------------ home
h = SITE["home"]
page("首页 Home", "https://emmazhao422.github.io/")
group("页首（标题、导语、求职意向、页边注）")
count += field(h["headline"], "同一句话也印在链接预览图 assets/og.png 上；改了这句要运行 python3 tools/og.py 重新生成图片。")
count += field(h["lede"])
item(h["seeking_title"] + " — " + T(h["seeking"]), S(h["seeking"]), "没有“我”字，但这是以你的名义提出的求职意向，请确认方向和顺序。"); count += 1
for n in h["notes"]:
    count += field(n)
item(SITE["site"]["description"], "BRIEF positioning; R5-8", "第三人称，用作搜索结果和链接预览的简介；它替你做了定位，请一并确认。"); count += 1

group("Selected work 列表里的“核查状态”一栏")
for w in SITE["work"]:
    if fp(w["check"]): item(f'{w["title"]}: {T(w["check"])}', S(w["check"])); count += 1
group("Also live（Agent Office）")
for w in SITE["in_development"]:
    count += field(w["kicker"], "2026-12-14 按 agent-office 的 README 和 schedule.json 改写：定时任务尚未启用、12 日的 7 个班次是手动启动的。")
group("Smaller projects")
for m in SITE["more_projects"]:
    count += field(m["text"], f'项目：{m["title"]}')
group("How I work with AI（整段都是第一人称；README 要求你用自己的话重写）")
a = SITE["ai_note"]
count += field(a["intro"], only_fp=False)
for p in a["points"]:
    item(p["h"] + " " + T(p), S(p)); count += 1
group("Contact")
item(SITE["contact"]["text"], "BRIEF positioning"); count += 1

group("Experience（简历句式，省略了主语“我”，等同第一人称）")
for x in SITE["experience"]:
    for p in x["points"]:
        item(f'{x["org"]}: {T(p)}', S(p)); count += 1
for x in SITE["also"]:
    item(f'{x["dates"]}: {T(x)}', S(x)); count += 1
item(f'{SITE["education"]["school"]}: {T(SITE["education"]["degree"])}; {T(SITE["education"]["dates"])}', S(SITE["education"]["degree"])); count += 1

# ------------------------------------------------------------ case studies
for w in SITE["work"]:
    tag = "（2026-12-14 由 AI 撰写，尚未经你过目）" if w["slug"] in NEW else ""
    page(f'案例页：{w["title"]}{tag}', f'https://emmazhao422.github.io/work/{w["slug"]}/', w["slug"])
    group("摘要与正文")
    n = field(w["summary"])
    n += field(w["review"], f'显示在“{w.get("review_label", "Review status")}”色块里。')
    for key in ("problem", "built", "limits"):
        for p in w.get(key, []): n += field(p)
    for k, v in w["facts"]: n += field(v)
    for ev in w["evidence"]:
        for part in ("measures", "scope"):
            if FP.search(ev[part]): item(f'{ev["figure"]}: {ev[part]}', ev["src"]); n += 1
    if not n: empty("（这一部分没有第一人称句子）")
    count += n
    lg = w["ledger"]
    for side in ("left", "right"):
        title = T(lg[side + "_title"])
        if FP.search(title):
            group(f'分工表 “{title}” 一栏（每一条都等于以你的口吻陈述）')
            for p in lg[side]:
                item(T(p), S(p)); count += 1
        else:
            group(f'分工表 “{title}” 一栏里提到“我”的条目')
            m = sum(field(p) for p in lg[side])
            if not m: empty("（无）")
            count += m
    cuts(w["slug"])

orig = tally["supported"] + tally["rewritten"] + tally["cut"]
unchecked = f"\n- **⚠ 未核对：{tally['unchecked']} 条。** 这些句子是核对之后才加或改的，表里标了 ⚠。\n" if tally["unchecked"] else "\n"
intro = f"""# 给 Emma 的审稿清单：网站上所有以“我”的口吻写的句子（带核对结果）

生成方式：`python3 tools/review_list.py`（句子从 `content/site.json` 读取，核对结果从 `design-notes/verification_2026-12-14.json` 读取）。
最近一次核对：2026-12-14（美东）。现在网站上共 **{count}** 条。

## 先说清楚：这次核对是谁做的

**是 AI（Claude）做的，不是你做的。** 你 2026-12-14 晚说不逐条过这份清单，让 AI 自己核对。所以下面的“✓ 有依据”只表示：
AI 当场打开了写在旁边的那份材料，材料支持这句话。它不表示你读过或认可过这句话。对外不要说“文案我逐句核对过”。

AI 能读到的材料：各项目的公开仓库（README、docs、提交记录）、你的公开简历 PDF、简历源文件 / 证据库 / LinkedIn 备份（私有）、
Notion 里的项目日志（私有）。要注意两点：仓库里的 README 多数也是 AI 写的；Notion 日志多数是 AI 记的。
凡是“你定了什么”的句子，依据都是日志里标着【Emma】的那几条。日志如果记错了，只有你知道。

## 结果

12/12–12/14 那一版清单有 74 条。核对后（合计 {orig} 条）：

- **✓ 有依据：{tally['supported']} 条。** 原句站得住。其中几条在句末补了同样属实的新情况（表里写明了补了什么）。
- **改写：{tally['rewritten']} 条。** 原句说的比证据多（把 AI 做的、或你还没做的事写成了你做的），或者说少了 AI 的份量。表里每条都有 原句 → 改写原因。
- **删除：{tally['cut']} 条。**
- **新增：{tally['new']} 条。** 12/14 新写的第一人称句子（多数是“我还没做某事”和你当晚的决定），都是 AI 写的，都带出处。{unchecked}
改写时守的规则（都是你定的）：AI 做的和人做的分清楚；没做过的事不写成做过；不编引语、数字、日期、动机。
学校只写 Duke University；“DKU Innovation and Entrepreneurship Center”按你的决定保留，一字未动。

## 网站还关着

每个页面仍带 `noindex, nofollow`，`robots.txt` 仍是 `Disallow: /`。这次核对没有动它。什么时候放开由你定，
做法在 `build.py` 里 `REVIEW GATE` 两处注释。

## 仍然只有你能做的

- **读一遍改写过的 {tally['rewritten']} 条**（搜下面的“改写”）。这些是替你换了说法的地方，最值得你看。
- **“How I work with AI”整段**仍是 AI 用第一人称替你写的。有空时用自己的话重写。
- **日志里标着【Emma】的决定**是否记对了：你定了肥胖症这个领域、同意 Trial Watch 收口、12/12 把导师的两个题目交给 AI 做、
  12/14 定了试验数据只用允许抓取的来源、同意 Outbound 的题目和名字、Sidenote 的核心玩法是你提的。
- **OpenBayes 案例页里不在公开简历上的几个数**（100,475 份 / 1.986 TB、14,273 / 15,000、19.6%）能不能公开。
- 做完某件“还没做”的事（审 Outbound 的交易、盲标、审 GLP-1 Writers），回来改对应的句子，不然它会过时。

## “出处”一栏里的缩写

| 缩写 | 含义 |
|---|---|
| R + 行号 | 基础简历 `base_resume.md` 的行号（私有；公开版是仓库里的 `Emma_Zhao_Resume.pdf`） |
| E + 行号 | 证据库 `evidence_library.md` 的行号（私有） |
| L + 行号 | LinkedIn 备份的行号（私有） |
| GH | 该项目在 GitHub 上的仓库文件（README 或注明的 docs 文件；带提交号的是 12/14 读的那一版） |
| WEB | 该项目的线上页面或线上数据文件 |
| NOTION | Notion 里的项目日志（私有），写了页面和条目日期 |
| BRIEF | 你给这个网站的指示（2026-12-12） |

两个案例页（Pharma Event Radar、Pharma Talent Atlas）和 Agent Office 的每个数字，在 `design-notes/BUILD_NOTES.md` 里另有一张带原文出处的表。

---
"""
(ROOT / "design-notes" / "REVIEW_FOR_EMMA.md").write_text(intro + "\n".join(out) + "\n", encoding="utf-8")
stale = [k for k in VER["items"] if k not in seen]
print(f"wrote design-notes/REVIEW_FOR_EMMA.md ({count} items: " + ", ".join(f"{k} {v}" for k, v in tally.items()) + ")")
if stale: print(f"note: {len(stale)} checked sentence(s) are no longer on the site:", *stale, sep="\n  ")
