---
type: architecture
product: CareerOS
version: v1.5-shareable-vault
status: active
baseline_date: 2026-07-31
tags:
  - career-os/architecture
---

# CareerOS 技术架构

## 1. 架构目标

CareerOS 只解决四件事：

1. 用户在 Obsidian 中维护职位、经历和申请；
2. Codex 直接读取来源、理解语义并维护 Markdown；
3. Connector、网页工具和本地浏览器提供只读观察；
4. 所有业务事实都能在 Markdown/YAML 中直接阅读和修改。

不引入业务后端、数据库、来源专用解析器、结构化写入 CLI 或隐藏中间状态。只有真实运行
反复证明某个纯机械动作需要确定性工具时，才增加极薄适配器。

## 2. Prompt-native 结构

```mermaid
flowchart TB
    U["用户"] --> O["Obsidian 工作台"]
    O --> C["Codex / Claudian"]
    G["Gmail Connector"] --> C
    W["Web / curl / local browser"] --> C
    C --> I["careeros-ingest Skill"]
    C --> P["careeros-prepare-application Skill"]
    I --> M["Markdown / YAML 事实源"]
    P --> M
    M --> O
    O --> R["Obsidian native PDF export"]
```

### 2.1 Obsidian 工作台

负责：

- Home、Native Bases、Dataview 和图表视图；
- Templater 创建 Project Experience；
- Home 的 Meta Bind 按钮或命令面板打开 Codex；
- LapisCV 预览；
- 桌面端原生“导出为 PDF”；
- 用户直接维护状态和最终投递事实。

Home 和 Job Note 不调用仓库自动化命令，也不使用额外页面工具条；领域首页的统一路由
和明细页的 `parent-nav` 已覆盖导航用途。Resume 使用 Obsidian 文件菜单或命令面板中的
原生“导出为 PDF”（`workspace:export-pdf`），不插入任何导航或工具条。

页面模型固定为：

1. `Home.md`：唯一根首页；
2. `Jobs.md`、`Applications.md`、`Experiences.md`、`Companies.md`：带同目录 Base 的领域首页；
3. Job、Application、Experience、Company：带唯一父级返回链接的明细页；
4. Resume、Cover Letter、PDF：无导航的导出材料。

### 2.2 Codex Skills

`careeros-ingest`：

- 读取手动 URL、Gmail、Company Watch 和 Preferences 中的地点偏好；
- 自行选择网页读取、`curl` 或本地浏览器；
- 区分提醒线索与完整 JD；
- 写前搜索现有精确身份；
- 直接创建或最小更新 Job Note（含 JD Snapshot 章节）和 Weekly Brief；
- 回读所有修改文件。

`careeros-prepare-application`：

- 读取 Job Note 内的 JD Snapshot、Preferences 和 Experience Library；
- 一次完成 JD 要求分解、经历映射和匹配判断；
- 直接创建或最小更新 Assessment、Resume、Cover Letter 和 Application；
- 保留人工修改，回读所有材料；
- 在用户完成 Obsidian 原生导出后，按明确请求记录 PDF 路径和 hash。

Skill 不生成 JSON 中间文件，不调用业务写入程序。

### 2.3 事实源

Jobs、Experiences、Applications、Companies 和 Preferences 全部是人可读 Markdown。
Assessment 属于对应的 Application Pack，不是独立根集合。Bases、Dataview、图表、PDF
和 Agent 对话都是视图、产物或执行上下文，不是第二事实源。

## 3. 核心信息模型

### 3.1 Job Posting

同一 Job 随证据升级：

```text
alert-only → jd-snapshot → page-reverified
```

- `alert-only`：邮件或不完整页面只证明职位线索。
- `jd-snapshot`：完整 JD 已保存在同一 Job Note 的 Snapshot 章节。
- `page-reverified`：准备申请前重新读取了精确页面。

精确身份按以下证据查找：

1. 明确的 `source_platform + external_job_id`；
2. 完全相同的 canonical URL；
3. `gmail:<message-id>:<item-index>`。

公司、标题和地点的语义相似只能产生 `possible_duplicate_of`，不能自动合并。

### 3.2 Experience Library

```text
experiences/
├── employment/
├── projects/
└── background/
```

Project Experience 是主要叙事单元。`experience_tags` 只帮助浏览，不限制 Agent 的语义
检索。新材料通过 `source_experiences` 记录实际使用的经历路径。

### 3.3 Assessment 和 Application

Assessment 保存当前 `jd_hash`、逐项匹配判断和来源路径。Agent 在准备或复核材料时重新
读取实际 `source_experiences`，不维护合成 revision。

Application 保存 Job、Resume、可选 Cover Letter、来源经历及人工状态：

```text
preparing → ready → applied → interviewing → offer / rejected / withdrawn / closed
```

`ready` 只表示本地材料已由用户检查。`applied` 只能由用户明确确认实际提交。

## 4. 工作流

### 4.1 收录职位

```text
URL / Gmail alert / Watch
→ Agent 读取来源
→ 搜索现有精确身份
→ 创建或最小更新 Markdown
→ optional inline JD Snapshot
→ 回读 Job / Weekly Brief
```

页面工具选择依据可观察状态：

- 静态公开页面：直接网页读取或 `curl`；
- JavaScript 渲染、当前会话或投递前复核：本地浏览器；
- 登录、CAPTCHA、Cloudflare、限流或证据不足：停止并在 Brief 中如实保留。

### 4.2 准备申请

```text
Job Note
→ 验证完整 JD
→ 重新读取精确页面
→ 阅读 Experience Library
→ 写入并回读 Assessment / Resume / Application
→ 用户用 Obsidian 原生导出 PDF
→ 用户检查后由 Agent 记录最终文件
→ 用户自行投递
```

已有材料必须先完整读取，再做最小修改。不得以重新生成覆盖用户在 Obsidian 中的改动。

## 5. PDF 与版本

`.obsidian/app.json` 保存 A4、纵向和边距设置；LapisCV CSS 负责打印样式。CareerOS 不实现
PDF 导出器。

只有用户完成导出和视觉/ATS 检查后，Agent 才能按明确请求写入：

- `frozen_at`
- `frozen_resume_markdown`
- `frozen_resume_markdown_sha256`
- `frozen_resume_pdf`
- `frozen_resume_pdf_sha256`
- `status: ready`

JD 或 Experience Library 改变后，Agent 必须检查相关材料并标记 stale。已经由用户确认
的冻结路径与 hash 不得被自动重写。

## 6. 目录

每个主要业务目录拥有自己的文字首页和 Base，明细保存在同一目录下：

```text
Home.md
Home.base
jobs/
├── Jobs.md
├── Jobs.base
├── todo/
└── archive/
experiences/
├── Experiences.md
├── Experiences.base
├── employment/
├── projects/
└── background/
applications/
├── Applications.md
├── Applications.base
└── <application-id>/
companies/
├── Companies.md
└── Companies.base
profile/
resumes/
.codex/skills/
.obsidian/
docs/
templates/Project Experience.md
```

Match Assessment 属于对应 Application Pack，不再拥有独立根目录。Job Note 同时保存职位
事实、证据边界与完整 JD；`jobs/todo/` 和 `jobs/archive/` 是唯一两个 Job 明细区。
`profile/` 和 `resumes/master/` 是来源资料，不构成第五个首页。机器本地 workspace、
可重新安装的插件二进制和导出文件由 `.gitignore` 排除。

## 7. 安全与验证

- Gmail 和网页访问只读。
- 不保存 token、Cookie、完整邮箱导出或个人追踪 URL。
- 不推断缺失事实。
- 不自动投递、发送邮件或提交表单。
- 不建立隐藏 fallback 或静默修复。
- 每次修改必须回读真实业务笔记。
- Scheduled Task 在一次完整手动同步并回读前保持禁用。

当前架构决策见 [[docs/adr/0008-adopt-prompt-native-agent-owned-workflows]]。
