# CareerOS

[简体中文](#简体中文) · [Install](#install) · [Quick start](#quick-start) · [Try the demo](#one-project-two-resumes) · [Obsidian and PDF export](#obsidian-and-pdf-export)

CareerOS gives **Codex** and **Claude Code** four Agent Skills to help you decide whether to apply for a job and tailor a resume in English or Chinese.

Your work history, job descriptions, and drafts are stored as local Markdown files. Each tailored resume links back to the experience notes behind it. Originals and submitted resumes stay intact.

## Install

With Node.js installed, run the command for your assistant, then open a new chat.

**Codex**

```sh
npx skills add chick26/career-os --skill '*' --agent codex -g -y
```

**Claude Code**

```sh
npx skills add chick26/career-os --skill '*' --agent claude-code -g -y
```

The bundled instructions, workspace home page, table labels, and demo are in Simplified Chinese. Use any text editor you like. Obsidian is optional.

<details>
<summary>Other installation options, updates, and troubleshooting</summary>

- **Install options** — For both assistants, use `--agent codex claude-code`. Omit `-g` for a project-only install or `-y` to review the choices. For other assistants that support Agent Skills, run `npx skills add chick26/career-os --skill '*' -g` and follow the prompts.
- **Claude Code marketplace** — Run these commands in Claude Code.

  ```text
  /plugin marketplace add chick26/career-os
  /plugin install career-os@career-os
  ```

- **Manual install without Node.js** — On macOS or Linux, download the repository and run the command for your assistant from its root.

  **Codex**

  ```sh
  mkdir -p "$HOME/.agents/skills" && cp -Rn skills/career-* "$HOME/.agents/skills/"
  ```

  **Claude Code**

  ```sh
  mkdir -p "$HOME/.claude/skills" && cp -Rn skills/career-* "$HOME/.claude/skills/"
  ```

  These commands skip existing files. For manual upgrades, back up your edits and replace each complete skill folder, including `references/` and any `assets/`.

- **Updates** — For an `npx` install, rerun the install command. Open a new chat and ask to start CareerOS again. Existing notes, tables, and home pages stay intact.
- **Custom location** — Ask “Start CareerOS in `2-Areas/Career/`.” Future sessions can find the workspace by its home page.
- **If setup doesn’t start** — In Codex, try `$career-start Start CareerOS here.` In Claude Code, try “Use career-start to set up CareerOS here.”

</details>

## Quick start

Open an empty folder or the folder where you keep your notes in Codex or Claude Code.

> Start CareerOS here.

CareerOS creates `CareerOS.md` and three Obsidian tables. If you already have notes, it reuses your career folder or asks before creating `Career/`. Running setup again only adds missing files. If you only want Markdown notes, you can skip setup.

### Check the fit in chat

Share a resume or describe a project, then paste the job description.

> Is this role worth applying for? Which requirements can I back up with examples, and where are the gaps?

A fit check stays in chat and creates no files. You can save a short job alert as a lead. To tailor a resume, CareerOS needs the full job description.

### Draft a resume for the role

> Save this job and the relevant experience. Draft an English resume for this role. Keep my original resume intact.

CareerOS uses the facts in your notes without inventing metrics or inflating your role. It saves the assessment, resume (`resume-en.md` or `resume-zh.md`), and application record in `applications/app-<job-id>/`. You review the draft and submit the application yourself.

### Review drafts after a project changes

> I updated this project. Which unsent drafts mention it? Show me what would change before you edit anything.

CareerOS checks linked drafts marked `preparing` or `ready`. It edits only the drafts you choose, preserving your manual edits and layout. Submitted resumes stay unchanged.

<details>
<summary>Skills, files, and privacy</summary>

| Skill | Purpose |
| --- | --- |
| [`career-start`](skills/career-start/SKILL.md) | Set up the workspace, add missing templates, create a demo, or check progress. |
| [`career-experience`](skills/career-experience/SKILL.md) | Turn a conversation, project notes, or an old resume into reusable experience notes and record your preferences. |
| [`career-ingest`](skills/career-ingest/SKILL.md) | Save job postings from links or pasted text, check for duplicates, and keep the full description. |
| [`career-tailor`](skills/career-tailor/SKILL.md) | Assess fit, draft resumes in English or Chinese, review affected drafts, and track applications. |

You can install skills individually. For setup and the demo alone, replace `--skill '*'` with `--skill career-start`. The other skills create folders as needed.

```text
CareerOS.md                  Workspace home
Experiences.base             Experience notes and linked resumes
Jobs.base                    Job postings
Applications.base            Application records
experiences/                 Notes, originals in sources/, and preferences.md
jobs/                        Job descriptions and archive/
applications/app-<job-id>/   Assessment, resume, application record, and optional exports/
resumes/                     Originals in master/ and working copies in drafts/
```

Access to job sites and email is read-only. CareerOS reads Gmail only when you explicitly ask and your assistant is connected. It checks only the dedicated job alerts label. It never sends email, fills out forms, or submits applications.

</details>

## One project, two resumes

A student added input validation to a [workshop registration form](skills/career-start/assets/demo/experiences/starter-workshop-signup.md). Here’s how the same work reads in two resumes, translated from the Chinese demo.

| Role | First resume bullet |
| --- | --- |
| [QA intern](skills/career-start/assets/demo/applications/app-starter-qa-01/resume-zh.md) | Added checks for required fields and tested duplicate registrations and blank fields with the teammate responsible for check-in. |
| [Event operations assistant](skills/career-start/assets/demo/applications/app-starter-ops-02/resume-zh.md) | Reviewed duplicate registrations and missing information with the teammate handling check-in. Wrote a one-page handoff covering how to reproduce each issue and what to expect. |

[![Obsidian links the workshop project to both resumes on the left. Resume Atelier previews the QA and operations drafts on the right.](extras/careeros-demo.png)](extras/careeros-demo.png)

You can try the demo before setting up your own workspace.

> Create the CareerOS demo and walk me through the two resumes in English.

Open `CareerOS-Demo/00 从这里开始.md` (“Start here”). In Obsidian, click either role under **关联简历** (“Linked resumes”). The fictional records stay separate from your own job search.

## Obsidian and PDF export

To browse your notes as tables, open the folder in Obsidian, enable the **Bases** core plugin, and open `CareerOS.md`.

| Table | What you can do |
| --- | --- |
| `Experiences.base` · 经历 | Edit the organization and dates, open the original note, or follow **关联简历** to a general draft by filename or a tailored resume by role. **快速浏览** hides the links for a compact view. |
| `Jobs.base` · 职位 | Browse new, shortlisted, and archived jobs. **待补 JD** lists postings that still need the full job description. |
| `Applications.base` · 申请 | Update the status of an application and open its resume. |

To link a general draft without creating an application, keep it in `resumes/drafts/`, set `type: resume-draft`, and link the relevant experience notes in its `sources` property.

For page previews, install [Resume Atelier](https://community.obsidian.md/plugins/resume-atelier) in Obsidian on desktop. Open a draft, choose a theme, and check the page breaks. If a few lines spill over, try **Fit to one page**. Select **Export PDF** to open Obsidian’s native dialog.

## Development

This repository contains the skills, [Claude Code marketplace manifest](.claude-plugin/marketplace.json), [workspace templates](skills/career-start/assets/workspace/), and [demo](skills/career-start/assets/demo/). See [AGENTS.md](AGENTS.md) for test instructions in Chinese. [Resume Atelier](https://github.com/chick26/resume-atelier) is maintained separately.

---

## 简体中文

[English](#careeros) · [安装](#安装) · [怎么用](#怎么用) · [双岗位演示](#同一段经历两份简历) · [Obsidian 与 PDF](#搭配-obsidian可选)

CareerOS 是一套给 **Codex** 和 **Claude Code** 用的求职 Skills，帮你对照岗位要求判断值不值得投，再写一份中文或英文简历。

经历、职位描述和简历草稿都保存为本地 Markdown。每份定制稿都能追溯到用过的经历，原稿和已投递版本保持不变。

### 安装

装好 Node.js 后，按你用的助手选择一条命令，运行完新开一个对话。

**Codex**

```sh
npx skills add chick26/career-os --skill '*' --agent codex -g -y
```

**Claude Code**

```sh
npx skills add chick26/career-os --skill '*' --agent claude-code -g -y
```

中文首页、三张 Obsidian 表格和演示随 Skill 安装，启动时无需额外下载。平时用普通文本编辑器就能查看和修改求职材料。

<details>
<summary>更多安装方式、升级与排查</summary>

- **命令行选项**　同时安装到两个助手可用 `--agent codex claude-code`。只装当前项目去掉 `-g`，希望逐项确认去掉 `-y`。其他支持 Agent Skills 的助手可运行 `npx skills add chick26/career-os --skill '*' -g`，按提示选择。
- **Claude Code 插件市场**　在 Claude Code 中依次运行以下命令。

  ```text
  /plugin marketplace add chick26/career-os
  /plugin install career-os@career-os
  ```

- **无 Node.js 手动安装**　在 macOS 或 Linux 上下载本仓后，进入仓库根目录，选择对应助手的命令。

  **Codex**

  ```sh
  mkdir -p "$HOME/.agents/skills" && cp -Rn skills/career-* "$HOME/.agents/skills/"
  ```

  **Claude Code**

  ```sh
  mkdir -p "$HOME/.claude/skills" && cp -Rn skills/career-* "$HOME/.claude/skills/"
  ```

  以上命令跳过已有文件。手动升级前先备份自改内容，再替换整个 Skill 目录，保留随附的 `references/` 和 `assets/`。

- **升级**　用 `npx` 安装的用户重跑安装命令，新开对话再说「帮我启动 CareerOS」即可。已有工作区的首页、表格和笔记都会保留。
- **指定多层目录**　直接说「在 `2-Areas/Career/` 启动 CareerOS」，后续会自动复用首页所在目录。
- **没触发时**　Codex 可说 `$career-start 帮我启动 CareerOS`，Claude Code 可说「请使用 career-start 在这里启动 CareerOS」。

</details>

### 怎么用

用 Codex 或 Claude Code 打开一个空文件夹或已有笔记库。

> 帮我启动 CareerOS。

空目录会生成首页 `CareerOS.md` 和三张表。已有笔记库会优先复用原来的求职目录，找不到时先确认是否放进 `Career/`。重复启动只补缺项，保留你的修改。有明确任务也可以跳过启动，直接说需求。

#### 先判断值不值得投

发来旧简历，或讲一段你做过的事，再贴上职位描述（JD）。

> 这个岗位值得投吗？哪些要求能用我做过的事证明，哪里还缺证据？

只问匹配度时，助手在对话里回答，不写文件。只有几行招聘提醒也可以先记下职位，等补全 JD 再定制简历。

#### 决定投了，再写简历

> 保留原稿，帮我记录这个职位和相关经历，写一份针对它的中文简历草稿。

助手只写有依据的事实，不编数字、不夸大职责。它会把匹配评估、定制稿（`resume-zh.md` 或 `resume-en.md`）和申请卡片存入 `applications/app-<职位ID>/`。核对后由你自行投递。

#### 经历更新后，检查哪些稿件受影响

> 我补充了这段经历。哪些还没投的简历需要跟着改？先列出差异，我选好再改。

助手只核对关联的未投递定制稿（`preparing` 或 `ready`），等你选好再局部修改。手改措辞和排版会保留，已投递版本保持原样。

<details>
<summary>四个 Skill、目录结构与隐私</summary>

| Skill | 作用 |
| --- | --- |
| [`career-start`](skills/career-start/SKILL.md) | 初始化或补齐首页和三张表、生成演示、查看进度 |
| [`career-experience`](skills/career-experience/SKILL.md) | 把口述、项目和旧简历整理成经历笔记，记录求职偏好 |
| [`career-ingest`](skills/career-ingest/SKILL.md) | 收录职位链接或粘贴的 JD，查重并保存完整原文 |
| [`career-tailor`](skills/career-tailor/SKILL.md) | 评估匹配度、写中英文定制简历、核对受经历变动影响的未投递稿、跟进申请 |

四个 Skill 可分别安装。只想启动或试用演示，将安装命令中的 `--skill '*'` 换成 `--skill career-start` 即可。其余 Skill 按需建目录。

```text
CareerOS.md                  工作区首页
Experiences.base             经历与关联简历
Jobs.base                    职位
Applications.base            申请记录
experiences/                 经历笔记、原稿 sources/、偏好 preferences.md
jobs/                        职位与完整 JD，归档放 archive/
applications/app-<职位ID>/   匹配判断、定制简历、申请卡片、可选的 exports/
resumes/                     母版放 master/，试排副本放 drafts/
```

招聘网页和邮箱只读。仅在助手已接入 Gmail 且你明确要求时，读取职位提醒专用标签。CareerOS 不代发邮件、不填表、不代投。

</details>

### 同一段经历，两份简历

[工作坊报名表](skills/career-start/assets/demo/experiences/starter-workshop-signup.md)是演示里的虚构项目。打开两份简历，看看第一条各自写了什么。

| 目标岗位 | 简历第一条 |
| --- | --- |
| [产品测试实习生](skills/career-start/assets/demo/applications/app-starter-qa-01/resume-zh.md) | 实现报名表必填项校验，与签到同学共同走查重复报名与空字段等异常场景。 |
| [活动运营助理](skills/career-start/assets/demo/applications/app-starter-ops-02/resume-zh.md) | 与负责签到的同学核对重复报名、空字段两类情况，将复现步骤和预期结果整理成一页交接说明。 |

可以先[看实机截图](extras/careeros-demo.png)，也可以直接试用演示，无需先建正式工作区。

> 帮我创建一份 CareerOS 演示，看看同一段经历投两个岗位怎么写。

打开 `CareerOS-Demo/00 从这里开始.md`，在 Obsidian 的「关联简历」列点击两个岗位名即可对比。日常求职会自动跳过演示目录。

### 搭配 Obsidian（可选）

在 Obsidian 打开同一个文件夹，启用核心插件「数据库（Bases）」，从 `CareerOS.md` 进入三张表。

| 表格 | 用法 |
| --- | --- |
| 经历 · `Experiences.base` | 双击修改组织和时间，点标题编辑正文。「关联简历」按文件名显示通用草稿，按岗位名显示定制稿。切到「快速浏览」可以隐藏这一列。 |
| 职位 · `Jobs.base` | 查看待处理、候选和已归档的职位。「待补 JD」列出还缺完整职位描述的记录。 |
| 申请 · `Applications.base` | 修改投递进度，点开对应的定制简历。 |

已有通用草稿时，可以说「只把这份草稿和用到的经历关联起来，保留正文和母版」。在 `resumes/drafts/` 下的草稿中设置 `type: resume-draft`，用 `sources` 链接经历，就能从经历表找到它，无需创建职位或申请。

需要排版或导出 PDF 时，在 Obsidian 桌面端安装社区插件 [Resume Atelier](https://community.obsidian.md/plugins/resume-atelier)。打开定制稿，选主题、检查分页，略超一页可试试「收紧至一页」。点「导出 PDF」后，用 Obsidian 原生对话框完成导出。

### 开发与测试

本仓维护 Skills、[Claude Code 插件清单](.claude-plugin/marketplace.json)、[启动模板](skills/career-start/assets/workspace/)和[虚构演示](skills/career-start/assets/demo/)，验证方法见 [AGENTS.md](AGENTS.md)。排版插件在 [Resume Atelier](https://github.com/chick26/resume-atelier) 独立维护。
