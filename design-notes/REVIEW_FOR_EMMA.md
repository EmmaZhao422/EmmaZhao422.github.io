# 给 Emma 的审稿清单：网站上所有以“我”的口吻写的句子（带核对结果）

生成方式：`python3 tools/review_list.py`（句子从 `content/site.json` 读取，核对结果从 `design-notes/verification_2026-12-14.json` 读取）。
最近一次核对：2026-12-14（美东）。现在网站上共 **81** 条。

## 先说清楚：这次核对是谁做的

**是 AI（Claude）做的，不是你做的。** 你 2026-12-14 晚说不逐条过这份清单，让 AI 自己核对。所以下面的“✓ 有依据”只表示：
AI 当场打开了写在旁边的那份材料，材料支持这句话。它不表示你读过或认可过这句话。对外不要说“文案我逐句核对过”。

AI 能读到的材料：各项目的公开仓库（README、docs、提交记录）、你的公开简历 PDF、简历源文件 / 证据库 / LinkedIn 备份（私有）、
Notion 里的项目日志（私有）。要注意两点：仓库里的 README 多数也是 AI 写的；Notion 日志多数是 AI 记的。
凡是“你定了什么”的句子，依据都是日志里标着【Emma】的那几条。日志如果记错了，只有你知道。

## 结果

12/12–12/14 那一版清单有 74 条。核对后（合计 74 条）：

- **✓ 有依据：55 条。** 原句站得住。其中几条在句末补了同样属实的新情况（表里写明了补了什么）。
- **改写：18 条。** 原句说的比证据多（把 AI 做的、或你还没做的事写成了你做的），或者说少了 AI 的份量。表里每条都有 原句 → 改写原因。
- **删除：1 条。**
- **新增：8 条。** 12/14 新写的第一人称句子（多数是“我还没做某事”和你当晚的决定），都是 AI 写的，都带出处。

改写时守的规则（都是你定的）：AI 做的和人做的分清楚；没做过的事不写成做过；不编引语、数字、日期、动机。
学校只写 Duke University；“DKU Innovation and Entrepreneurship Center”按你的决定保留，一字未动。

## 网站还关着

每个页面仍带 `noindex, nofollow`，`robots.txt` 仍是 `Disallow: /`。这次核对没有动它。什么时候放开由你定，
做法在 `build.py` 里 `REVIEW GATE` 两处注释。

## 仍然只有你能做的

- **读一遍改写过的 18 条**（搜下面的“改写”）。这些是替你换了说法的地方，最值得你看。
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

## 首页 Home

页面：https://emmazhao422.github.io/


**页首（标题、导语、求职意向、页边注）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | I put AI to work on pharma and market questions, and say how far each result has been checked. | 原句：“I put AI to work on pharma and market questions, then check what it claims.” → 改写原因：“then check what it claims”说得太满。能读到的证据里，你亲手核对过的只有 Trial Watch 一篇简报的 5 条说法；Outbound 的交易、Radar 和 Atlas 的标注、GLP-1 Writers 的首版都还没核过。新句说的是确实成立的事：每个结果核到哪一步都写明。依据：trial-watch README Status；outbound README Who did what；两个仓库的 docs/human_eval/report.md（No human labels yet）；Notion 项目日志（私有）里你定的规则“AI 做的和人做的要分清”。链接预览图 assets/og.png 已按新句重新生成。 备注：同一句话也印在链接预览图 assets/og.png 上；改了这句要运行 python3 tools/og.py 重新生成图片。 | BRIEF positioning; NOTION handover page, standing rules (AI work and human work stay distinguishable; unverified is never written as verified); the review block of every case study on this site |
| ✓ 有依据 | I’m Emma Zhao, a Duke University undergraduate studying applied mathematics, computational science and computer science. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：Education 一栏；专业名称与简历一致。 | R5-8, R23-26, R48-50, R60-66 |
| ✓ 有依据 | I have interned in Beijing and Shanghai on AI data pipelines, healthcare investment data and pharma media monitoring. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes（北京）、Insight Capital（上海）、Newrank（上海）三段实习。 | R5-8, R23-26, R48-50, R60-66 |
| ✓ 有依据 | Looking for Summer 2027 internships — AI deployment and AI product first. Also data analytics, pharma commercial and competitive intelligence, and consulting. | Notion 项目日志（私有）：交接中心页 2026-12-14 写的方向顺序（AI deployment / AI product 第一，然后 data analytics、药企商业与竞争情报、咨询）；知识库页 2026-11-10 的决定。 备注：没有“我”字，但这是以你的名义提出的求职意向，请确认方向和顺序。 | BRIEF positioning |
| 改写 | Mandarin is my native language; my English is at professional working level. | 原句：“Mandarin is my native language; I work in English.” → 改写原因：“I work in English”没有证据：三段实习都在中国。LinkedIn 备份（私有）写的是 English: Professional working proficiency，新句照这个写。 | L18; R23, R48, R60; R5 |
| 改写 | Each project case study has a ledger of what I did and what AI did. | 原句：“Each case study has a ledger of what I did and what the AI did.” → 改写原因：小处不准：OpenBayes 那一页的分工表是“我做了什么 / 我不声称什么”，没有 AI 一栏。改成“each project case study”。 | BRIEF; GH trial-watch, outbound, glp1-writers, sidenote, pharma-event-radar, pharma-talent-atlas (Who did what) |
| 改写 | Emma Zhao is a Duke University undergraduate who puts AI to work on pharma and market questions and says how far each result has been checked. Looking for Summer 2027 internships. | 原句：“Emma Zhao is a Duke University undergraduate who puts AI to work on pharma and market questions and checks what it claims. Looking for Summer 2027 internships.” → 改写原因：和标题同一个问题（“checks what it claims”说得太满），改法相同。这句是搜索结果和链接预览里的简介。 备注：第三人称，用作搜索结果和链接预览的简介；它替你做了定位，请一并确认。 | BRIEF positioning; R5-8 |

**Selected work 列表里的“核查状态”一栏**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | GLP-1 Writers: First release not yet reviewed by me | glp1-writers README Who did what（She has not yet reviewed this first release）；Notion 项目日志（私有） GLP-1 Writers 页 2026-12-14 仍写“还没审过”。 | GH glp1-writers README Who did what |
| ✓ 有依据 | Sidenote: Idea mine; first code written by AI | sidenote README Who made what；Notion 项目日志（私有） Sidenote 页：想法是你 2026-11-21 02:43 提的，代码是 AI 当晚写的。 | GH sidenote README Who made what |

**Also live（Agent Office）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | A small cartoon 3D office that shows my AI agents. | agent-office README 开头；Notion 项目日志（私有） 2026-12-12 夜班记录 04:23：你要求做一个多 agent 的 3D 小人网站。这一条后面的状态句已按 12/14 的 README 更新（没有任何排班在跑、12/12 的 7 班是手动启动、agent 定义不绑定某一家 AI）。 备注：2026-12-14 按 agent-office 的 README 和 schedule.json 改写：定时任务尚未启用、12 日的 7 个班次是手动启动的。 | GH agent-office README at 4b9c395 (intro, Status 2026-12-14, What is real); schedule.json note (planned schedule, not running anywhere; every shift enabled=false); activity/agents/*/ (last agent shift lines dated 2026-12-12); NOTION night log 2026-12-12 04:23 (Emma asked for the site and the agents) |
| 新增 | The site and the agent definitions were written by AI at my request. | 新加的一句，为了分清谁做的。依据：agent-office README；Notion 项目日志（私有） 2026-12-12 夜班记录（网站和 agent 定义都是 AI 做的，你 04:23 提的要求）。 备注：2026-12-14 按 agent-office 的 README 和 schedule.json 改写：定时任务尚未启用、12 日的 7 个班次是手动启动的。 | GH agent-office README at 4b9c395 (intro, Status 2026-12-14, What is real); schedule.json note (planned schedule, not running anywhere; every shift enabled=false); activity/agents/*/ (last agent shift lines dated 2026-12-12); NOTION night log 2026-12-12 04:23 (Emma asked for the site and the agents) |

**Smaller projects**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | I designed prompt templates and structured inputs and assisted backend development in Node.js, TypeScript and PostgreSQL. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：FSHD OpenRD 一条；LinkedIn 备份（私有）同。提醒：Notion 项目日志（私有）的经历档案把这段记为辅助角色；网站这句的措辞（designed … assisted）没有超出简历。 备注：项目：FSHD OpenRD | R84-91; L84-86; E928-932 |

**How I work with AI（整段都是第一人称；README 要求你用自己的话重写）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | Most of the code in my recent projects was written by AI models, and in several of them the research and the first checks were AI work too. | 原句：“Much of the code in my recent projects was written by AI models.” → 改写原因：原句把 AI 的份量说小了。Outbound、GLP-1 Writers、Radar、Atlas 不只是代码，调研和第一轮核对也是 AI 做的（各仓库 README 的 Who did what）。新句照实写。 | BRIEF; GH trial-watch Credits; GH outbound Who did what (scope, research, code and checks: AI); GH pharma-event-radar, pharma-talent-atlas Who did what; NOTION project logs (decisions of 2026-10-18, 11-28, 12-12, 12-14) |
| ✓ 有依据 | I treat that as a fact to state, not one to hide. | 这是你定的规则本身：Notion 项目日志（私有）交接中心页“分清谁做的”“作品项目里哪些是 AI 做的要老实讲”。 | BRIEF; GH trial-watch Credits; GH outbound Who did what (scope, research, code and checks: AI); GH pharma-event-radar, pharma-talent-atlas Who did what; NOTION project logs (decisions of 2026-10-18, 11-28, 12-12, 12-14) |
| 改写 | What I bring is direction: which project gets built, which sources are acceptable, and when to stop. | 原句：“What I bring is the question, the scope, the rules for what counts as a source, and the checking.” → 改写原因：“the scope, the rules for what counts as a source, and the checking”不成立：Outbound 的范围和来源规则是 AI 定的（outbound README 2026-12-14 已改），核对也基本是 AI 做的。有记录的是你的决定：做哪个项目、哪些来源可以用（12/14 定 Radar 的试验数据只用允许抓取的来源）、什么时候停（Trial Watch 收口和停更）。依据：Notion 项目日志（私有）各项目页的决定记录；pharma-event-radar docs/trial_sources.md。 | BRIEF; GH trial-watch Credits; GH outbound Who did what (scope, research, code and checks: AI); GH pharma-event-radar, pharma-talent-atlas Who did what; NOTION project logs (decisions of 2026-10-18, 11-28, 12-12, 12-14) |
| 新增 | The checking I have done by hand so far is small, and each page says how small. | 新加的一句，照实交代亲手核对的量很小。依据同第 1 条。 | BRIEF; GH trial-watch Credits; GH outbound Who did what (scope, research, code and checks: AI); GH pharma-event-radar, pharma-talent-atlas Who did what; NOTION project logs (decisions of 2026-10-18, 11-28, 12-12, 12-14) |
| 改写 | I decide what gets built and when it stops. I chose the therapeutic area for Trial Watch, closed the project after two industry mentors said it had gone far enough, and decided on 14 December 2026 to pause its daily refresh. I commissioned Pharma Event Radar and Pharma Talent Atlas from a mentor’s topic brief, and decided that Radar’s trial data must come from sources that permit automated access. | 原句：“I set the question and the scope. For Outbound that meant one narrow lane and written sourcing rules. For Trial Watch it meant the research design and choosing the cases.” → 改写原因：Outbound 的窄赛道和来源规则是 AI 定的；Trial Watch 的候选试验是 AI 找的。改成有记录的决定：Notion 项目日志（私有） Trial Watch 日志 2026-10-18 23:19（你定了肥胖症 / 减重药）、2026-11-28（同意收口）、2026-12-14 22:40（停每日更新）；Radar / Atlas 页 2026-12-12 04:15（你交代做导师给的两个题目）；pharma-event-radar docs/trial_sources.md（Decision, Emma Zhao, 2026-12-14 22:10 ET）。 | NOTION trial-watch log 2026-10-18 23:19, 2026-11-28, 2026-12-14 22:40; GH trial-watch README Status (refresh paused); NOTION radar and atlas logs 2026-11-29, 2026-12-12 04:15; GH pharma-event-radar docs/trial_sources.md (Decision, 2026-12-14 22:10 ET) |
| ✓ 有依据 | “Evidence insufficient” is an accepted answer. A Trial Watch brief may say that nothing public explains a change. Five of the first twelve did. | trial-watch README Status：12 篇里 5 篇 Evidence insufficient。 | GH trial-watch README intro, Status |
| 新增 | A null result is reported as a null result. Pharma Event Radar’s first event study on real share prices was designed before any price was fetched and run by AI on 14 December 2026. It found no statistically significant reaction for any event type, and the page says exactly that. | 新加的一条，把“没有显著结果”原样写出来。依据：pharma-event-radar docs/eventstudy_results.md（The short version 第 1 条）、docs/eventstudy_preregistration.md。事件研究是 AI 跑的，没有人复核。 | GH pharma-event-radar docs/eventstudy_results.md at 1db66dc (The short version, 1); docs/eventstudy_preregistration.md |
| ✓ 有依据 | Unchecked work is labeled as unchecked. One Trial Watch brief has been reviewed claim by claim; the others say they have not. I have not yet reviewed the first release of GLP-1 Writers or any of the Outbound deals, and I have not yet labeled a single item for Pharma Event Radar or Pharma Talent Atlas. Each page here says so. | 原句的两处有依据（trial-watch README Status；glp1-writers README）。12/14 在后面补了同样属实的三件：Outbound 的交易你还没审（outbound README）；Radar、Atlas 的标注页一条都没标（两个仓库的 docs/human_eval/report.md）。 | GH trial-watch README Status; GH glp1-writers README Who did what; GH outbound README Who did what; GH pharma-event-radar and pharma-talent-atlas docs/human_eval/report.md (No human labels yet) |
| ✓ 有依据 | Numbers keep their units and their scope. A corpus size is not a completed-processing count. Agreement between two OCR tools is not accuracy. A snapshot is not a final rate. | 证据库 evidence_library.md（私有）第 27–30、466–470 行：语料规模不是处理完成量；两种 OCR 工具的相似度不是准确率。 | E27-30, E466-470 |
| ✓ 有依据 | I compare tools on the same task before trusting one. At Insight Capital I ran the same research prompts through ChatGPT, Kimi, Doubao, Yuanbao, DeepSeek and Gemini and compared sources, structure, depth and task fit. | 证据库 evidence_library.md（私有）第 758–763 行；Notion 项目日志（私有）经历档案的博行资本一节：同一批研究问题对比了这 6 个工具。 | E758-763 |
| ✓ 有依据 | Credits say who did what. The Trial Watch, Outbound, GLP-1 Writers and Sidenote repositories each have a section for it, and so does every case study on this site. | 四个仓库的 README 都有这一节（trial-watch Credits；outbound、glp1-writers Who did what；sidenote Who made what）。 | GH trial-watch Credits; GH outbound, glp1-writers Who did what; GH sidenote Who made what |

**Contact**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | Email is the fastest way to reach me about Summer 2027 internships. | 求职意向同第 4 条；邮箱是简历抬头上的。 | BRIEF positioning |

**Experience（简历句式，省略了主语“我”，等同第一人称）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | OpenBayes (Bayes Computing): Built a resumable Python OCR workflow for a corpus of 100,000+ PDFs (about 1.99 TB), with task chunking, bounded GPU concurrency, checkpoints and quality review. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 一段，数字与简历逐条一致。 | R28-30 |
| ✓ 有依据 | OpenBayes (Bayes Computing): Extracted 12,053 structured tables from annual reports for 34 companies, and compared MinerU and PaddleOCR-VL on complex tables, numeric formatting and cross-page structure. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 一段，数字与简历逐条一致。 | R32-34 |
| ✓ 有依据 | OpenBayes (Bayes Computing): Converted Microsoft WebSTAR into ms-swift Agent format: 12,403 trajectories and 267,021 screenshots. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 一段，数字与简历逐条一致。 | R36-38 |
| ✓ 有依据 | OpenBayes (Bayes Computing): Standardized 763,452 GUI and web samples from four more datasets. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 一段，数字与简历逐条一致。 | R40-42 |
| ✓ 有依据 | OpenBayes (Bayes Computing): Reproduced and debugged AI model demos, packaging bilingual notebooks, Gradio and FastAPI interfaces, and pinned dependencies. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 一段，数字与简历逐条一致。 | R44-46 |
| ✓ 有依据 | Insight Capital: Organized healthcare financing data and used Python taxonomy rules to classify company descriptions, keeping the matched keywords as evidence for review. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：Insight Capital 第一条。 | R52-54 |
| ✓ 有依据 | Insight Capital: Researched innovative drugs and medical devices and structured project information into research notes. | LinkedIn 备份（私有）第 109 行。简历上没有这一条。 | L109 |
| ✓ 有依据 | Insight Capital: Compared AI tools on investment-research scenarios and documented approaches to source checking, information extraction and structured summaries. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：Insight Capital 第二条。 | R56-58 |
| ✓ 有依据 | Shanghai Newrank Info & Tech: Cleaned, classified and analyzed 8,000+ online media mentions per week for a global pharmaceutical client, supporting daily monitoring and weekly trend reports. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：Newrank 第一条。 | R64-66 |
| ✓ 有依据 | Shanghai Newrank Info & Tech: Adapted an existing Python workflow for duplicate checks, keyword tagging and TF-IDF similarity grouping, so related coverage is reported together. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：Newrank 第二条；证据库 evidence_library.md（私有）第 841–845 行（你 2026-10-08 确认：是改进已有流程，不是从零写）。 | R68-70; E841-845 |
| ✓ 有依据 | Shanghai Newrank Info & Tech: Contributed to a data-labeling and public-opinion grading framework for ambiguous content. | LinkedIn 备份（私有）第 56 行。简历上没有这一条。 | L56 |
| ✓ 有依据 | Oct 2025 to Apr 2026: Operations Lead, Finance Track, Digital Innovation Challenge. Designed rules and stage processes for a cross-university competition involving 40 to 50 teams, and coordinated sponsors, judges, speakers and partner universities. | LinkedIn 备份（私有）第 113–119 行；证据库 evidence_library.md（私有）第 1235–1239 行。 | L113-119; E1235-1239 |
| ✓ 有依据 | May 2025 to Feb 2026: Student Teaching Assistant and Project Contributor, FSHD OpenRD, DKU Innovation and Entrepreneurship Center. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：FSHD OpenRD 一条的头衔行。“DKU Innovation and Entrepreneurship Center”按你 2026-12-14 的决定保留，一字未动。 | R84-87 |
| ✓ 有依据 | Nov to Dec 2024: Volunteer Team Leader, Duke International Forum. Coordinated 40+ volunteers and supported on-site logistics and speaker timing. | LinkedIn 备份（私有）第 92–95 行；证据库 evidence_library.md（私有）第 1261–1264 行。 | L92-95; E1261-1264 |
| ✓ 有依据 | Duke University: B.S., Interdisciplinary Studies: Applied Mathematics and Computational Science; Computer Science; Expected May 2028 | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：Education 一栏。学校只写 Duke University。 | R5-8; BRIEF |

## 案例页：Trial Watch

页面：https://emmazhao422.github.io/work/trial-watch/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | One brief of twelve has been reviewed claim by claim, partly by me and partly by AI. | trial-watch README Status；Notion 项目日志（私有） Trial Watch 日志 2026-11-19 19:18：简报 #2 第 1 次运行，8 条全对，你核 5 条、AI 核 3 条。 备注：显示在“Review status”色块里。 | GH trial-watch README Status |
| ✓ 有依据 | 8 of 8: Brief #2, run 1 only. 5 checked by me, 3 by AI. | 同上。 | GH trial-watch README Status |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | Topic and direction: arrived at the topic in discussion with AI, chose the therapeutic area, and closed the project after two industry mentors said it had gone far enough | 原句：“Research design” → 改写原因：太笼统，查不到“研究设计”具体指什么。Notion 项目日志（私有）里有记录的是：选题是你和 AI 讨论出来的（2026-11-19 的日志）；治疗领域是你 2026-10-18 定的；2026-11-28 你同意收口。新句只写这三件。 | NOTION trial-watch log 2026-10-18 23:19 (area), 2026-11-19 (topic), 2026-11-28 (closure); GH trial-watch README Credits |
| 改写 | Asked for a second set of cases after the first briefs came back “Evidence insufficient”; an AI model proposed the candidate trials in both rounds | 原句：“Chose the cases” → 改写原因：Notion 项目日志（私有） Trial Watch 日志：第一批候选试验和 3 个变化是 AI 找的（2026-11-05）；2026-11-19 19:20 你对“证据不足”不满意、要求换试验，第二批 5 个试验也是 AI 挑的。所以写成“你要求换一批；两批候选都是 AI 提的”。 | NOTION trial-watch log 2026-11-05 (candidates found by AI), 2026-11-19 19:20 (Emma asked for other trials) |
| ✓ 有依据 | Fact-checking: 5 of the 8 claims in the reviewed brief | trial-watch README Status、Credits；Notion 项目日志（私有） Trial Watch 日志 2026-11-19 19:18。 | GH trial-watch README Status, Credits; NOTION trial-watch log 2026-11-19 19:18 |
| 新增 | Decided on 14 December 2026 to pause the daily refresh | 新加的一条。trial-watch README Status（The daily refresh was paused on 14 Dec 2026）；Notion 项目日志（私有） Trial Watch 日志 2026-12-14 22:40：是你说可以停，AI 执行的。案例页上“每天更新”的说法也一并改成了“到 12/14 为止，现已暂停”。 | GH trial-watch README Status; NOTION trial-watch log 2026-12-14 22:40 |

**分工表 “What AI did” 一栏里提到“我”的条目**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| | （无） | | |

## 案例页：Outbound

页面：https://emmazhao422.github.io/work/outbound/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 新增 | I have not reviewed the deals myself; that review is planned. | 新加的一句。outbound README Who did what（Emma has not reviewed the deals yet; her review is planned）；Notion 项目日志（私有） Outbound 页 2026-12-14 23:02。 备注：显示在“Review status”色块里。 | GH outbound README at cc89c3f How the data was gathered, Who did what |
| 新增 | 0: Every check so far was done by AI. My own review is still to do. | 新加的一行证据：人工审过的交易 0 笔。出处同上。 | GH outbound README at cc89c3f How the data was gathered, Who did what |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | Asked for one narrow, useful topic after two calls with industry mentors, and brought the China and United States angle to it | 原句：“Set the scope” → 改写原因：范围不是你定的：outbound README 2026-12-14 改成了“Scope, sourcing rules, research, code and all checks so far: Claude (AI)”。有记录的是：2026-11-28 00:41 你要求结合两通电话选一个有价值的细方向，中美双边这个角度是你在电话里自己提的（Notion 项目日志（私有） Outbound 页“谁做了什么”）。 | NOTION outbound log 2026-11-28 00:41 (request; the cross-border angle was hers) |
| 新增 | Approved the topic and the name on 28 November 2026, approved the re-verified data update of 14 December 2026 before it was pushed, and decided that the daily trial-status check keeps running | 新加的一条，都是有记录的决定：Notion 项目日志（私有） Outbound 页 2026-11-28 01:54（同意题目和名字）、2026-12-14 约 22:20（批准先重新核对再推送）、22:47（每日检查继续跑）。 | NOTION outbound log 2026-11-28 01:54, 2026-12-14 22:20 and 22:47 |
| 改写 | Still to do: review the deals by hand. I have not reviewed any of them yet. | 原句：“Review” → 改写原因：你还没有审过任何一笔交易（outbound README；Notion 项目日志（私有） Outbound 页 2026-12-14：Emma 核对过的交易 0 笔）。改成“还要做的事”。 | GH outbound README at cc89c3f Who did what; NOTION outbound log 2026-12-14 23:02 |

**分工表 “What AI did” 一栏里提到“我”的条目**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| | （无） | | |

**已删除的句子**

| 状态 | 原来的句子 | 为什么删 |
|---|---|---|
| 删除 | Set the sourcing rules | 来源规则是 AI 定的（outbound README 2026-12-14：Scope, sourcing rules, research, code and all checks so far: Claude (AI)；Notion Outbound 页同）。这一条从“What I did”删掉，并入“What AI did”的第一条“Set the scope and the sourcing rules”。 |

## 案例页：GLP-1 Writers

页面：https://emmazhao422.github.io/work/glp1-writers/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | I have not yet reviewed this first release, and its numbers have not been checked by a person against the CMS website. | glp1-writers README Who did what；Notion 项目日志（私有） GLP-1 Writers 页。 备注：显示在“Review status”色块里。 | GH glp1-writers README Who did what |
| ✓ 有依据 | I am not quoting any of its findings here until I have. | 同上：在你审之前，网站不引用它的任何结论。 备注：显示在“Review status”色块里。 | GH glp1-writers README Who did what |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | Said, after two calls with industry mentors, that a further portfolio project could be considered. The AI chose this topic and built it, and I had not seen it when it went live. | 原句：“Asked for a new commercial-analytics project after two calls with industry mentors” → 改写原因：Notion 项目日志（私有） GLP-1 Writers 页：你 2026-11-28 01:54 说的是“可以再考虑新的网址和作品”；商业分析这个题目是 AI 选的，上线时你没看过。新句照这个写。 | GH glp1-writers README Who did what; NOTION glp1-writers log 2026-11-28 01:54 and 02:03 (topic chosen by AI, not seen by Emma) |
| ✓ 有依据 | Own the repository | 仓库在你的 GitHub 账号 EmmaZhao422 下；该项目 README 的 Who did what 也这样写。 | GH glp1-writers README Who did what |
| ✓ 有依据 | Still to do: review the first release | glp1-writers README Who did what。 | GH glp1-writers README Who did what |

**分工表 “What AI did” 一栏里提到“我”的条目**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| | （无） | | |

## 案例页：Pharma Event Radar（2026-12-14 由 AI 撰写，尚未经你过目）

页面：https://emmazhao422.github.io/work/pharma-event-radar/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | The first version of the code was written by an AI model in one day, at my direction, and has not been reviewed line by line by a person. | pharma-event-radar README Status、Who did what；Notion 项目日志（私有） Radar 页 2026-12-12 04:15 你的交代。 备注：显示在“Review status”色块里。 | GH pharma-event-radar at 1db66dc: README Status, Who did what; docs/reviews/2026-12-12-round1.md Summary; docs/reviews/2026-12-14-round2.md header; docs/trial_sources.md, docs/eventstudy_results.md, docs/labeling.md (each headed: written by AI, not reviewed by a human); docs/human_eval/report.md |
| ✓ 有依据 | I have not yet verified the market file, the labels or the statistics, and I have not yet labeled any of the 120 held-out events. | 原句有依据（README 的 Not yet verified by a human 清单）。12/14 在句末补了“120 条 held-out 事件一条也没标”（docs/human_eval/report.md：No human labels yet）。 备注：显示在“Review status”色块里。 | GH pharma-event-radar at 1db66dc: README Status, Who did what; docs/reviews/2026-12-12-round1.md Summary; docs/reviews/2026-12-14-round2.md header; docs/trial_sources.md, docs/eventstudy_results.md, docs/labeling.md (each headed: written by AI, not reviewed by a human); docs/human_eval/report.md |
| 新增 | Next: human labels for the 120 held-out events, and my reading of the price provider’s terms. | 新加的一句（Limits 里的“下一步”）。docs/eventstudy_results.md “Decisions that are the owner’s” 第 1 条：条款要你本人在浏览器里读。 | GH pharma-event-radar at 1db66dc: README Who did what checklist 4, 8; docs/eventstudy_results.md Decisions that are the owner’s |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | Took the topic from an industry mentor’s brief (follow every positive and negative event in one drug market) and commissioned the build on 12 December 2026: research first, a written research report, doctoral-level rigor as the target, all code public on GitHub | 原句：“Conceived the project” → 改写原因：题目不是你构思的，是一位业内导师 2026-11-29 给的（Notion 项目日志（私有） Radar 页“题目的来历”）。你做的是 2026-12-12 04:15 把它交给 AI 做，并提了要求：从调研开始、出调研报告、难度对标博士生、代码全部放 GitHub（Notion 项目日志（私有） 2026-12-12 夜班记录）。 | NOTION radar log 2026-11-29 (topic given by a mentor), 2026-12-12 04:15 (Emma’s brief) |
| 改写 | Decided on 14 December 2026 that trial data must come from sources that permit automated access, not from the ClinicalTrials.gov API, and added the price-data key that lets the event study run | 原句：“Chose the market and the requirements: methods, sources, outputs, and the rule that it runs without secrets” → 改写原因：查不到你选市场、定方法 / 来源 / 输出 / “不用密钥”的记录；首版的这些都是 AI 定的。有记录的是你 2026-12-14 约 22:10 的两件事：试验数据改用允许抓取的来源（docs/trial_sources.md 的 Decision；README Honest limitations 写的 owner’s decision），以及把股价数据的 key 加进了仓库设置（Notion 项目日志（私有） Radar 页）。 | GH pharma-event-radar at 1db66dc: docs/trial_sources.md Decision (Emma Zhao, 2026-12-14 22:10 ET); README Honest limitations (owner’s decision); NOTION radar log 2026-12-14 22:10 |
| ✓ 有依据 | Own the repository | 仓库在你的 GitHub 账号 EmmaZhao422 下；该项目 README 的 Who did what 也这样写。 | GH pharma-event-radar at 1db66dc: README Who did what |
| ✓ 有依据 | Still to do: the nine-item verification checklist in the README, from the market file and the labels to the statistics; blind-label the 120 held-out events, none labeled yet; read the price provider’s terms before per-event price paths can return to the site | 原句有依据（README 的 9 条清单还在）。12/14 补了两件同样在仓库里写着等你做的事：盲标 120 条（docs/labeling.md）、读股价数据商的条款（docs/eventstudy_results.md）。 | GH pharma-event-radar at 1db66dc: README Who did what (Not yet verified by a human); docs/human_eval/report.md; docs/eventstudy_results.md Decisions that are the owner’s |

**分工表 “What AI did” 一栏里提到“我”的条目**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| | （无） | | |

## 案例页：Pharma Talent Atlas（2026-12-14 由 AI 撰写，尚未经你过目）

页面：https://emmazhao422.github.io/work/pharma-talent-atlas/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | The first version was written by an AI model in one session, at my direction. | pharma-talent-atlas README Who did what；Notion 项目日志（私有） Atlas 页 2026-12-12 04:15 你的交代。 备注：显示在“Review status”色块里。 | GH pharma-talent-atlas at d7d2212: README Status, Who did what, Honest limitations; docs/reviews/2026-12-14-round2.md header; docs/human_eval/report.md |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | Took the topic from an industry mentor’s brief (collect the job postings of the 50 largest pharma companies and keep the record over time) and commissioned the build on 12 December 2026: research first, a written research report, all code public on GitHub | 原句：“Conceived and direct the project” → 改写原因：题目是一位业内导师 2026-11-29 给的，不是你构思的（Notion 项目日志（私有） Atlas 页“题目的来历”）。“不绕过拦截”这条底线，日志里记的是 AI 2026-12-12 04:23 定的，所以放进了 AI 一栏。你做的是 12/12 把题目交给 AI 并提了要求。 | NOTION atlas log 2026-11-29 (topic given by a mentor), 2026-12-12 04:15 (Emma’s brief) |
| ✓ 有依据 | Own the repository | 仓库在你的 GitHub 账号 EmmaZhao422 下；该项目 README 的 Who did what 也这样写。 | GH pharma-talent-atlas at d7d2212: README Who did what |
| ✓ 有依据 | Still to do: verify the registry, the labels and the ontology, the statistical choices and the legal review items listed in the README; blind-label the 100 sampled postings, none labeled yet; settle the questions the two AI reviews leave to the owner | 原句有依据（README “What Emma still has to verify”）。12/14 补了：盲标 100 条（docs/human_eval/report.md：No human labels yet）、两轮评审留给你定的事（docs/reviews/2026-12-14-round2.md 第 8 节）。 | GH pharma-talent-atlas at d7d2212: README Who did what (What Emma still has to verify); docs/human_eval/report.md; docs/reviews/2026-12-14-round2.md section 8 |

**分工表 “What AI did” 一栏里提到“我”的条目**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| | （无） | | |

## 案例页：Document and dataset pipelines

页面：https://emmazhao422.github.io/work/openbayes-pipelines/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | As an AI systems and data engineering intern on the Algorithm Team at OpenBayes in Beijing, I worked on making AI and data workflows usable and repeatable: a resumable OCR pipeline for a large PDF corpus, table extraction from annual reports, and training-data conversion for multimodal agents. | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 的头衔和地点；证据库 evidence_library.md（私有）第 238–243 行（你自己的面试表述）。 | R23-26; E238-243 |
| ✓ 有依据 | Figures come from my internship handover records. | 证据库 evidence_library.md（私有）第 27–30、40–44 行：数字来自实习交接记录，并要求保留单位和范围。提醒：案例页里有几个数（100,475 份、1.986 TB、14,273 / 15,000、19.6%）不在公开简历上，能不能公开仍要你定。 备注：显示在“Review status”色块里。 | E27-30, E40-44 |
| ✓ 有依据 | After a batch failed that way, I moved to conservative limits and relied on the resumable outputs to recover. | 证据库 evidence_library.md（私有）第 353–360、377–382 行。 | E353-360, E377-382 |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | Built the resumable OCR workflow: chunking, bounded GPU concurrency, checkpoints, quality review | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 第一条。 | R28-30 |
| ✓ 有依据 | Compared MinerU and PaddleOCR-VL on complex tables, numeric formatting and cross-page structure | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 第二条。 | R32-34 |
| ✓ 有依据 | Converted and validated the datasets, and handed them over in shared storage | 简历（网站上公开的 Emma_Zhao_Resume.pdf，是 Emma 自己提供的文件）：OpenBayes 第三、四条；证据库 evidence_library.md（私有）第 562–566 行。 | R36-42; E562-566 |

**分工表 “What I don’t claim” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | That all 100,000+ PDFs were processed. That number is the corpus the pipeline was designed for. | 证据库 evidence_library.md（私有）第 319–322 行；LinkedIn 备份（私有）第 131 行：十万份是设计覆盖的语料规模，不声称全量处理完成。 | E319-322; L131 |
| ✓ 有依据 | Any model training or model-quality gain from the converted data | 证据库 evidence_library.md（私有）第 259–261、580–582 行。 | E580-582, E259-261 |
| ✓ 有依据 | The Algorithm Team’s other systems | 证据库 evidence_library.md（私有）第 228–234 行：部门里其他同事的系统不能写成你的。 | E228-234 |

## 案例页：Sidenote

页面：https://emmazhao422.github.io/work/sidenote/


**摘要与正文**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| 改写 | The idea and the core features are mine: park the thought in one line, deal with it after the block, a summary of where attention went, background sound, a five-minute start. | 原句：“The idea and the product decisions are mine.” → 改写原因：“the product decisions are mine”说得太满。Notion 项目日志（私有） Sidenote 页把两类决定分开记了：你 2026-11-21 02:43 定的是核心玩法（先记下、学完再处理、总结、背景声和场景推荐、开始前五分钟）；名字、双语、不做账号、专注分权重等是 AI 替你定的（都可以改）。新句照这个分法写。 备注：显示在“Attribution”色块里。 | GH sidenote README Who made what; NOTION sidenote log 2026-11-21 02:43 (decided by Emma) and the list of choices the AI made for her |
| ✓ 有依据 | The name, the no-account design, the focus-score weights and the first version of the code came from an AI coding assistant working from my description. | 原句（第一版代码是 AI 按你的描述写的）有依据：sidenote README Who made what。12/14 把 AI 替你定的那几样（名字、不做账号、专注分权重）并进了这一句。 备注：显示在“Attribution”色块里。 | GH sidenote README Who made what; NOTION sidenote log 2026-11-21 02:43 (decided by Emma) and the list of choices the AI made for her |

**分工表 “What I did” 一栏（每一条都等于以你的口吻陈述）**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | The idea | sidenote README Who made what；Notion 项目日志（私有） Sidenote 页 2026-11-21 02:43。 | GH sidenote README Who made what; NOTION sidenote log 2026-11-21 02:43 |
| 改写 | The core features: one-line parking of stray thoughts, dealing with them after the block, the summary, background sound with a scene recommendation, the five-minute start | 原句：“The product decisions” → 改写原因：同第 76 条：只有核心功能是你定的。改成逐项列出你定的功能。 | NOTION sidenote log 2026-11-21 02:43 (decided by Emma) |
| 改写 | The review method: each build checked by a different AI model before the next round | 原句：“Design and maintain the project” → 改写原因：没有证据：仓库 2026-11-21 之后没有改动，之前的提交都是 AI 做的。换成一件有记录、确实是你定的事：Notion 项目日志（私有） Sidenote 页 2026-11-21 03:52，你要求每做完一版换另一个模型检查再改。 | NOTION sidenote log 2026-11-21 03:52 (decided by Emma) |

**分工表 “What AI did” 一栏里提到“我”的条目**

| 状态 | 网站上现在的句子 | 核对依据；改写的写明 原句 → 现句 的原因 | 出处（site.json 的 src） |
|---|---|---|---|
| ✓ 有依据 | Wrote the first version of the code (v0.1, November 2026) from my description | sidenote README Who made what。 | GH sidenote README Who made what |
