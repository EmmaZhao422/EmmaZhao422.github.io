# 给 Emma 的审稿清单：网站上所有以“我”的口吻写的句子

生成方式：`python3 tools/review_list.py`（从 `content/site.json` 读取，不改任何文字）。最近一次生成：2026-12-14。
共 **74** 条。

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

## 首页 Home

页面：https://emmazhao422.github.io/


**页首（标题、导语、求职意向、页边注）**

- [ ] I put AI to work on pharma and market questions, then check what it claims.
  - 事实来源：BRIEF positioning; GH trial-watch Credits; GH outbound Who did what
  - 备注：同一句话也印在链接预览图 assets/og.png 上；改了这句要运行 python3 tools/og.py 重新生成图片。
- [ ] I’m Emma Zhao, a Duke University undergraduate studying applied mathematics, computational science and computer science.
  - 事实来源：R5-8, R23-26, R48-50, R60-66
- [ ] I have interned in Beijing and Shanghai on AI data pipelines, healthcare investment data and pharma media monitoring.
  - 事实来源：R5-8, R23-26, R48-50, R60-66
- [ ] Looking for Summer 2027 internships — AI deployment and AI product first. Also data analytics, pharma commercial and competitive intelligence, and consulting.
  - 事实来源：BRIEF positioning
  - 备注：没有“我”字，但这是以你的名义提出的求职意向，请确认方向和顺序。
- [ ] Mandarin is my native language; I work in English.
  - 事实来源：L18; R23, R48, R60; R5
- [ ] Each case study has a ledger of what I did and what the AI did.
  - 事实来源：BRIEF; GH trial-watch, outbound, glp1-writers, sidenote
- [ ] Emma Zhao is a Duke University undergraduate who puts AI to work on pharma and market questions and checks what it claims. Looking for Summer 2027 internships.
  - 事实来源：BRIEF positioning; R5-8
  - 备注：第三人称，用作搜索结果和链接预览的简介；它替你做了定位，请一并确认。

**Selected work 列表里的“核查状态”一栏**

- [ ] GLP-1 Writers: First release not yet reviewed by me
  - 事实来源：GH glp1-writers README Who did what
- [ ] Sidenote: Idea mine; first code written by AI
  - 事实来源：GH sidenote README Who made what

**Also live（Agent Office）**

- [ ] A small cartoon 3D office that shows my AI agents.
  - 事实来源：GH agent-office README intro, What is real, The team; GH agent-office schedule.json note (tasks not created, every shift enabled=false, seven shifts of 2026-12-12 started by hand); WEB agent-office (quiet-office banner)
  - 备注：2026-12-14 按 agent-office 的 README 和 schedule.json 改写：定时任务尚未启用、12 日的 7 个班次是手动启动的。

**Smaller projects**

- [ ] I designed prompt templates and structured inputs and assisted backend development in Node.js, TypeScript and PostgreSQL.
  - 事实来源：R84-91; L84-86; E928-932
  - 备注：项目：FSHD OpenRD

**How I work with AI（整段都是第一人称；README 要求你用自己的话重写）**

- [ ] Much of the code in my recent projects was written by AI models.
  - 事实来源：BRIEF; GH trial-watch Credits; GH outbound Who did what; GH sidenote Who made what
- [ ] I treat that as a fact to state, not one to hide.
  - 事实来源：BRIEF; GH trial-watch Credits; GH outbound Who did what; GH sidenote Who made what
- [ ] What I bring is the question, the scope, the rules for what counts as a source, and the checking.
  - 事实来源：BRIEF; GH trial-watch Credits; GH outbound Who did what; GH sidenote Who made what
- [ ] I set the question and the scope. For Outbound that meant one narrow lane and written sourcing rules. For Trial Watch it meant the research design and choosing the cases.
  - 事实来源：GH outbound README intro, Who did what; GH trial-watch README Credits
- [ ] “Evidence insufficient” is an accepted answer. A Trial Watch brief may say that nothing public explains a change. Five of the first twelve did.
  - 事实来源：GH trial-watch README intro, Status
- [ ] Unchecked work is labeled as unchecked. One Trial Watch brief has been reviewed claim by claim; the others say they have not. I have not yet reviewed the first release of GLP-1 Writers, and its page here says so.
  - 事实来源：GH trial-watch README Status; GH glp1-writers README Who did what
- [ ] Numbers keep their units and their scope. A corpus size is not a completed-processing count. Agreement between two OCR tools is not accuracy. A snapshot is not a final rate.
  - 事实来源：E27-30, E466-470
- [ ] I compare tools on the same task before trusting one. At Insight Capital I ran the same research prompts through ChatGPT, Kimi, Doubao, Yuanbao, DeepSeek and Gemini and compared sources, structure, depth and task fit.
  - 事实来源：E758-763
- [ ] Credits say who did what. The Trial Watch, Outbound, GLP-1 Writers and Sidenote repositories each have a section for it, and so does every case study on this site.
  - 事实来源：GH trial-watch Credits; GH outbound, glp1-writers Who did what; GH sidenote Who made what

**Contact**

- [ ] Email is the fastest way to reach me about Summer 2027 internships.
  - 事实来源：BRIEF positioning

**Experience（简历句式，省略了主语“我”，等同第一人称）**

- [ ] OpenBayes (Bayes Computing): Built a resumable Python OCR workflow for a corpus of 100,000+ PDFs (about 1.99 TB), with task chunking, bounded GPU concurrency, checkpoints and quality review.
  - 事实来源：R28-30
- [ ] OpenBayes (Bayes Computing): Extracted 12,053 structured tables from annual reports for 34 companies, and compared MinerU and PaddleOCR-VL on complex tables, numeric formatting and cross-page structure.
  - 事实来源：R32-34
- [ ] OpenBayes (Bayes Computing): Converted Microsoft WebSTAR into ms-swift Agent format: 12,403 trajectories and 267,021 screenshots.
  - 事实来源：R36-38
- [ ] OpenBayes (Bayes Computing): Standardized 763,452 GUI and web samples from four more datasets.
  - 事实来源：R40-42
- [ ] OpenBayes (Bayes Computing): Reproduced and debugged AI model demos, packaging bilingual notebooks, Gradio and FastAPI interfaces, and pinned dependencies.
  - 事实来源：R44-46
- [ ] Insight Capital: Organized healthcare financing data and used Python taxonomy rules to classify company descriptions, keeping the matched keywords as evidence for review.
  - 事实来源：R52-54
- [ ] Insight Capital: Researched innovative drugs and medical devices and structured project information into research notes.
  - 事实来源：L109
- [ ] Insight Capital: Compared AI tools on investment-research scenarios and documented approaches to source checking, information extraction and structured summaries.
  - 事实来源：R56-58
- [ ] Shanghai Newrank Info & Tech: Cleaned, classified and analyzed 8,000+ online media mentions per week for a global pharmaceutical client, supporting daily monitoring and weekly trend reports.
  - 事实来源：R64-66
- [ ] Shanghai Newrank Info & Tech: Adapted an existing Python workflow for duplicate checks, keyword tagging and TF-IDF similarity grouping, so related coverage is reported together.
  - 事实来源：R68-70; E841-845
- [ ] Shanghai Newrank Info & Tech: Contributed to a data-labeling and public-opinion grading framework for ambiguous content.
  - 事实来源：L56
- [ ] Oct 2025 to Apr 2026: Operations Lead, Finance Track, Digital Innovation Challenge. Designed rules and stage processes for a cross-university competition involving 40 to 50 teams, and coordinated sponsors, judges, speakers and partner universities.
  - 事实来源：L113-119; E1235-1239
- [ ] May 2025 to Feb 2026: Student Teaching Assistant and Project Contributor, FSHD OpenRD, DKU Innovation and Entrepreneurship Center.
  - 事实来源：R84-87
- [ ] Nov to Dec 2024: Volunteer Team Leader, Duke International Forum. Coordinated 40+ volunteers and supported on-site logistics and speaker timing.
  - 事实来源：L92-95; E1261-1264
- [ ] Duke University: B.S., Interdisciplinary Studies: Applied Mathematics and Computational Science; Computer Science; Expected May 2028
  - 事实来源：R5-8; BRIEF

## 案例页：Trial Watch

页面：https://emmazhao422.github.io/work/trial-watch/


**摘要与正文**

- [ ] One brief of twelve has been reviewed claim by claim, partly by me and partly by AI.
  - 事实来源：GH trial-watch README Status
  - 备注：显示在“Review status”色块里。
- [ ] 8 of 8: Brief #2, run 1 only. 5 checked by me, 3 by AI.
  - 事实来源：GH trial-watch README Status

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] Research design
  - 事实来源：GH trial-watch README Credits
- [ ] Chose the cases
  - 事实来源：GH trial-watch README Credits
- [ ] Fact-checking: 5 of the 8 claims in the reviewed brief
  - 事实来源：GH trial-watch README Status, Credits

**分工表 “What AI did” 一栏里提到“我”的条目**

- （无）

## 案例页：Outbound

页面：https://emmazhao422.github.io/work/outbound/


**摘要与正文**

- （这一部分没有第一人称句子）

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] Set the scope
  - 事实来源：GH outbound README Who did what
- [ ] Set the sourcing rules
  - 事实来源：GH outbound README Who did what
- [ ] Review
  - 事实来源：GH outbound README Who did what

**分工表 “What AI did” 一栏里提到“我”的条目**

- （无）

## 案例页：GLP-1 Writers

页面：https://emmazhao422.github.io/work/glp1-writers/


**摘要与正文**

- [ ] I have not yet reviewed this first release, and its numbers have not been checked by a person against the CMS website.
  - 事实来源：GH glp1-writers README Who did what
  - 备注：显示在“Review status”色块里。
- [ ] I am not quoting any of its findings here until I have.
  - 事实来源：GH glp1-writers README Who did what
  - 备注：显示在“Review status”色块里。

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] Asked for a new commercial-analytics project after two calls with industry mentors
  - 事实来源：GH glp1-writers README Who did what
- [ ] Own the repository
  - 事实来源：GH glp1-writers README Who did what
- [ ] Still to do: review the first release
  - 事实来源：GH glp1-writers README Who did what

**分工表 “What AI did” 一栏里提到“我”的条目**

- （无）

## 案例页：Pharma Event Radar（新页面，2026-12-14 由 AI 撰写，尚未经你过目）

页面：https://emmazhao422.github.io/work/pharma-event-radar/


**摘要与正文**

- [ ] The first version of the code was written by an AI model in one day, at my direction, and has not been reviewed line by line by a person.
  - 事实来源：GH pharma-event-radar README Status, Who did what; docs/reviews/2026-12-12-round1.md Summary
  - 备注：显示在“Review status”色块里。
- [ ] I have not yet verified the market file, the labels or the statistics.
  - 事实来源：GH pharma-event-radar README Status, Who did what; docs/reviews/2026-12-12-round1.md Summary
  - 备注：显示在“Review status”色块里。

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] Conceived the project
  - 事实来源：GH pharma-event-radar README Who did what
- [ ] Chose the market and the requirements: methods, sources, outputs, and the rule that it runs without secrets
  - 事实来源：GH pharma-event-radar README Who did what
- [ ] Own the repository
  - 事实来源：GH pharma-event-radar README Who did what
- [ ] Still to do: the nine-item verification checklist in the README, from the market file and the labels to the statistics
  - 事实来源：GH pharma-event-radar README Who did what (Not yet verified by a human)

**分工表 “What AI did” 一栏里提到“我”的条目**

- （无）

## 案例页：Pharma Talent Atlas（新页面，2026-12-14 由 AI 撰写，尚未经你过目）

页面：https://emmazhao422.github.io/work/pharma-talent-atlas/


**摘要与正文**

- [ ] The first version was written by an AI model in one session, at my direction.
  - 事实来源：GH pharma-talent-atlas README Status, Who did what, Honest limitations
  - 备注：显示在“Review status”色块里。

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] Conceived and direct the project
  - 事实来源：GH pharma-talent-atlas README Who did what
- [ ] Own the repository
  - 事实来源：GH pharma-talent-atlas README Who did what
- [ ] Still to do: verify the registry, the labels and the ontology, the statistical choices and the legal review items listed in the README
  - 事实来源：GH pharma-talent-atlas README Who did what (What Emma still has to verify)

**分工表 “What AI did” 一栏里提到“我”的条目**

- （无）

## 案例页：Document and dataset pipelines

页面：https://emmazhao422.github.io/work/openbayes-pipelines/


**摘要与正文**

- [ ] As an AI systems and data engineering intern on the Algorithm Team at OpenBayes in Beijing, I worked on making AI and data workflows usable and repeatable: a resumable OCR pipeline for a large PDF corpus, table extraction from annual reports, and training-data conversion for multimodal agents.
  - 事实来源：R23-26; E238-243
- [ ] Figures come from my internship handover records.
  - 事实来源：E27-30, E40-44
  - 备注：显示在“Review status”色块里。
- [ ] After a batch failed that way, I moved to conservative limits and relied on the resumable outputs to recover.
  - 事实来源：E353-360, E377-382

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] Built the resumable OCR workflow: chunking, bounded GPU concurrency, checkpoints, quality review
  - 事实来源：R28-30
- [ ] Compared MinerU and PaddleOCR-VL on complex tables, numeric formatting and cross-page structure
  - 事实来源：R32-34
- [ ] Converted and validated the datasets, and handed them over in shared storage
  - 事实来源：R36-42; E562-566

**分工表 “What I don’t claim” 一栏（每一条都等于以你的口吻陈述）**

- [ ] That all 100,000+ PDFs were processed. That number is the corpus the pipeline was designed for.
  - 事实来源：E319-322; L131
- [ ] Any model training or model-quality gain from the converted data
  - 事实来源：E580-582, E259-261
- [ ] The Algorithm Team’s other systems
  - 事实来源：E228-234

## 案例页：Sidenote

页面：https://emmazhao422.github.io/work/sidenote/


**摘要与正文**

- [ ] The idea and the product decisions are mine.
  - 事实来源：GH sidenote README Who made what
  - 备注：显示在“Attribution”色块里。
- [ ] The first version of the code was written by an AI coding assistant from my description.
  - 事实来源：GH sidenote README Who made what
  - 备注：显示在“Attribution”色块里。

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

- [ ] The idea
  - 事实来源：GH sidenote README Who made what
- [ ] The product decisions
  - 事实来源：GH sidenote README Who made what
- [ ] Design and maintain the project
  - 事实来源：WEB sidenote about.html

**分工表 “What AI did” 一栏里提到“我”的条目**

- [ ] Wrote the first version of the code (v0.1, November 2026) from my description
  - 事实来源：GH sidenote README Who made what
