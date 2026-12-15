#!/usr/bin/env python3
"""Write design-notes/REVIEW_FOR_EMMA.md: every first-person sentence on the site, grouped by page,
with the source of the underlying fact, as a checklist for Emma (in Chinese).
    python3 tools/review_list.py
A sentence is listed when it uses I / my / me / mine, sits under a first-person heading
("What I did", "What I don't claim"), or is a resume-style line with the subject left out. Text comes from content/site.json; nothing is rewritten here."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "content/site.json").read_text(encoding="utf-8"))
FP = re.compile(r"(?<![A-Za-z’'-])(I|I’m|I’ve|I’d|my|My|me|mine|Mine|myself)(?![A-Za-z-])")
NEW = {"pharma-event-radar", "pharma-talent-atlas"}

def T(x): return x["t"] if isinstance(x, dict) else x
def S(x): return (x.get("src") if isinstance(x, dict) else "") or "（未记录来源）"
def fp(x): return bool(FP.search(T(x)))
def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z“])", text) if s.strip()]

out = []
def page(title, url): out.append(f"\n## {title}\n\n页面：{url}\n")
def group(name): out.append(f"\n**{name}**\n")
def item(text, src, note=""):
    text = text.replace("|", "\\|")
    out.append(f"- [ ] {text}\n  - 事实来源：{src}" + (f"\n  - 备注：{note}" if note else ""))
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
    tag = "（新页面，2026-12-14 由 AI 撰写，尚未经你过目）" if w["slug"] in NEW else ""
    page(f'案例页：{w["title"]}{tag}', f'https://emmazhao422.github.io/work/{w["slug"]}/')
    group("摘要与正文")
    n = field(w["summary"])
    n += field(w["review"], f'显示在“{w.get("review_label", "Review status")}”色块里。')
    for key in ("problem", "built", "limits"):
        for p in w.get(key, []): n += field(p)
    for k, v in w["facts"]: n += field(v)
    for ev in w["evidence"]:
        for part in ("measures", "scope"):
            if FP.search(ev[part]): item(f'{ev["figure"]}: {ev[part]}', ev["src"]); n += 1
    if not n: out.append("- （这一部分没有第一人称句子）")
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
            if not m: out.append("- （无）")
            count += m

intro = f"""# 给 Emma 的审稿清单：网站上所有以“我”的口吻写的句子

生成方式：`python3 tools/review_list.py`（从 `content/site.json` 读取，不改任何文字）。最近一次生成：2026-12-14。
共 **{count}** 条。

## 这份清单是什么

网站上的文字是 Claude（AI）在 2026-12-12 和 2026-12-14 按你的指示写的，其中很多句子用了“I / my / me”，或者放在
“What I did”“What I don’t claim”这样的标题下面。这些句子等于你本人在说话，所以每一句都需要你 **认可**，或者 **用自己的话改写**。
在你全部看完之前，网站保持“不被搜索引擎收录”的状态（每个页面有 `noindex`，`robots.txt` 是 `Disallow: /`）。

## 怎么用

1. 逐条看。认可就把 `[ ]` 改成 `[x]`；要改就打开 `content/site.json`，搜索这句英文，改 `"t"` 里的文字。
2. 如果改动涉及事实（数字、日期、谁做了什么），同时更新同一条的 `"src"`，保证来源说得清。
3. 改完运行 `python3 build.py && python3 tools/check.py`，再运行 `python3 tools/review_list.py` 更新本清单，然后提交。
4. 全部认可后，按 `build.py` 里 `REVIEW GATE` 两处注释的说明解除收录限制。这一步请你自己做。

## “事实来源”里的缩写

| 缩写 | 含义 |
|---|---|
| R + 行号 | 基础简历 `base_resume.md` 的行号 |
| E + 行号 | 证据库 `evidence_library.md` 的行号 |
| L + 行号 | LinkedIn 备份的行号 |
| GH | 该项目在 GitHub 上的 README（或注明的 docs 文件） |
| WEB | 该项目的线上页面或线上数据文件（如 `data/meta.json`） |
| BRIEF | 你给这个网站的指示（2026-12-12） |

R、E、L 三份文件不在这个仓库里（它们是私人材料）；GH 和 WEB 都是公开的，可以直接打开核对。
两个新案例页（Pharma Event Radar、Pharma Talent Atlas）的每个数字，在 `design-notes/BUILD_NOTES.md` 里另有一张带原文出处的表。

## 需要你特别留意的几处

- **“How I work with AI”整段。** 它是根据各项目 README 里记录的做法拼出来的，不是你写的。README 里已经写明这段需要你重写。
- **两个新案例页的 “What I did”。** 依据是两个仓库 README 的 “Who did what”。那两份 README 也是 AI 写的，
  所以“Conceived the project”“Chose the market and the requirements”这类说法，最终只有你能确认是否准确。
- **“I have not yet verified …” / “No person has reviewed …”。** 这些是如实的现状。等你做完某项核查，请回来更新，否则它们会变成过时的说法。
- **GLP-1 Writers 的 “I have not yet reviewed this first release”。** 同上：你审过之后要改。
- **首页 Leadership 一栏里的 “DKU Innovation and Entrepreneurship Center”。** 这不是第一人称句子，但它用了 “DKU” 这个缩写。
  规则是学校只写 “Duke University”；检查脚本只拦全称，没有拦这个缩写。这是 12 日就有的文字，这次没有改动，请你决定是否保留。
- **OpenBayes 的数字是否可以公开**（语料规模、快照成功率、基准测试），README 里原有的待办，仍然有效。

---
"""
(ROOT / "design-notes" / "REVIEW_FOR_EMMA.md").write_text(intro + "\n".join(out) + "\n", encoding="utf-8")
print(f"wrote design-notes/REVIEW_FOR_EMMA.md ({count} items)")
