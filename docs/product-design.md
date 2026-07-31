---
type: product-design
product: CareerOS
version: v1.5-shareable-vault
status: active
baseline_date: 2026-07-31
owner: user
tags:
  - career-os/product
  - career-os/design
---

# CareerOS v1 产品设计基线

## 1. 产品定义

CareerOS 是一个面向个人求职者的本地职业工作台：

> 在 Obsidian 中管理职位、经历和申请；让 Codex 直接读取完整证据并维护 Markdown；
> 由用户掌握最终判断、PDF 导出和实际投递。

当前主要场景：

- 香港求职；
- 来源以 Gmail、JobsDB、LinkedIn、公司招聘页和地点/公司 Watch 为主；
- 根据不同 JD 重新组合跨产品、网络运营、数据和 AI 的职业叙事；
- 所有业务事实本地可读、可编辑、可回溯。

## 2. 产品原则

- 只保留“收录职位”和“准备申请”两个用户工作流。
- Markdown/YAML 是唯一业务事实源。
- 信任 Agent 进行来源理解、语义判断、页面工具选择和内容生成。
- 写前读取现状，写后回读实际结果。
- 不维护来源专用解析器、业务写入 CLI、Pydantic Schema 或隐藏 JSON 中间状态。
- 只有真实运行反复证明需要时才增加极薄工具。
- 不自动投递、发送邮件或提交表单。

## 3. 用户心智模型

```text
职位清单 → 经历库 → 申请材料 → 申请进度
```

### 3.1 职位

邮件线索和完整 JD 是同一 Job Posting 的不同证据等级：

```text
alert-only → jd-snapshot → page-reverified
```

主要属性包括：

- 时间：`discovered_at`、`last_seen_at`
- 来源：`source_platform`、`source_refs`
- 类型：`employment_type`、`job_category`、`work_mode`
- 地点：`location`、`location_match`
- 判断：`decision_status`、`recommendation`
- 证据：`evidence_level`、`jd_hash`；完整 JD 位于正文 `JD Snapshot` 章节

缺失事实保持 `unknown`。低置信度重复项保持独立，只写 `possible_duplicate_of`。

### 3.2 Experience Library

- Employment Record：任职时间线和职责主题。
- Project Experience：完整项目、专项或持续性工作主题。
- Background Profile：教育、证书、荣誉等稳定背景。

`experience_tags` 只帮助浏览。Codex 必须阅读正文，不能只读取标签命中的经历。

### 3.3 申请材料

每次准备申请生成：

- `match-assessment.md`
- `resume-en.md`
- `application.md`
- optional `cover-letter-en.md`

Resume 使用 LapisCV Serif 作用域样式。Master Resume 和 Experience Library 不被原地
修改。新材料保存实际 `source_experiences`，便于回看来源和判断材料是否失效。

### 3.4 状态

```text
Job: review | shortlisted | skipped | expired
Application: preparing | ready | applied | interviewing | offer |
             rejected | withdrawn | closed
```

`ready` 只表示用户检查了本地材料。只有用户明确记录 `applied` 才证明完成实际投递。

## 4. 工作流 A：收录职位

### 4.1 手动收录

1. 在 Home 点击“打开 Codex 收录职位”。
2. 告诉 Agent“收录这个职位”并提供 URL，可选添加备注。
3. Agent 读取精确页面并选择合适工具。
4. Agent 搜索现有明确 ID、canonical URL 和 source ref。
5. Agent 直接创建或最小更新 Job，以及同一 Job Note 内的可选 `JD Snapshot` 章节。
6. Agent 回读业务笔记并报告实际路径。

无法取得完整页面时：

- 能确认最低身份：保存 `alert-only` Job。
- 无法确认最低身份：写入 Weekly Brief 的 unresolved 项。
- 不构造伪 JD。

### 4.2 Gmail 周同步

正式查询：

```text
label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash
```

Agent 使用 Gmail Connector 先查看摘要，再逐封读取疑似提醒。一封邮件可以产生零个、
一个或多个职位，每项使用 `gmail:<message-id>:<item-index>`。

共享 Vault 不预设任何邮箱验证状态。首次使用者必须先完成一次只读手动同步并回读
Job 与 Weekly Brief，之后才可以自行创建或启用 Scheduled Task。

### 4.3 Company Watch / Location Preference

Agent 读取明确配置的公司、招聘页，以及 `profile/preferences.md` 中的地点别名。只有 JD
或结构化地点明确支持时，才写入 `matched_location_preferences` 并设置
`location_match: confirmed`；不能从公司名、租户或伙伴关系推断办公地点。

## 5. 工作流 B：准备申请

1. 打开具有完整 JD Snapshot 的 Job Note。
2. 从 Home 按钮或 Obsidian 命令面板打开 Codex，要求为当前职位准备申请。
3. Agent 投递前重新读取精确职位页。
4. Agent 阅读 Preferences 和完整 Experience Library。
5. Agent 一次完成要求分解、经历映射和匹配判断。
6. Agent 直接写入并回读 Assessment、Resume、Application 和可选 Cover Letter。
7. 用户检查内容和 LapisCV 预览。
8. 用户使用 Obsidian 文件菜单或命令面板中的“导出为 PDF”。
9. 用户检查分页、字体和 ATS 文本层。
10. 用户需要时要求 Codex 记录最终 PDF 路径和 hash，并设置 `ready`。
11. 用户自行投递并明确更新 `applied`。

Cover Letter：

- `auto`：JD 明确要求时生成。
- `yes`：用户明确要求时生成。
- `no`：不生成。

## 6. 事实保护

Codex 可以重排、忠实压缩、进行语义等价的术语对齐，以及删除无关内容。

Codex 不可以：

- 创造或放大量化指标；
- 扩大团队、预算、地域或职责范围；
- 把参与写成主导；
- 增强来源中不存在的因果或结果；
- 推断语言能力、工作许可或出差意愿；
- 把待确认事项写成 Resume 事实。

已有材料必须先读取，再做最小修改。Agent 不得用重新生成静默覆盖用户修改。

## 7. Obsidian 工作台

页面只有四种：

1. `Home.md`：唯一根首页；
2. 四个领域首页：统一路由、文字说明和同目录 Base；
3. 业务明细页：只保留一个返回父级首页的 `parent-nav`；
4. Resume、Cover Letter 和 PDF：无导航、无 callout、无工具条的导出材料。

工作台使用：

- Meta Bind：从 Home 打开 Codex；
- Templater：创建 Project Experience；
- Native Bases、Bases Chart Views 和 Dataview：集合、行动视图和计数；
- LapisCV CSS：Resume 预览和打印样式；
- RealClaudian：仓库内 Codex 对话。

不依赖页面工具条、Modal Forms 或业务脚本。额外工具条与统一路由和 `parent-nav`
重复，因此不属于共享 Vault 的依赖。

## 8. 验收标准

### 收录职位

- 同一提醒重复运行不创建副本。
- 一封多职位邮件可以生成多条 Job。
- 同职位多次提醒更新同一记录。
- 同公司同名不同地点不自动合并。
- 页面不可读时不生成伪 JD。
- 运行后回读 Job、Snapshot 和 Weekly Brief。

### 准备申请

- `alert-only` 停止准备最终申请。
- Assessment 直接引用 Experience Library。
- Resume 和 Application 保存实际 `source_experiences`。
- Assessment 与 Resume 直接引用实际使用的 Experience Library 笔记。
- JD 或经历变化时旧材料被识别为 stale。
- 人工修改不被静默覆盖。
- Cover Letter 条件正确。
- PDF 使用 Obsidian 原生 A4 导出并由用户检查。
- Job 与 Application 状态不互相污染。

### Agent workflow

- 不生成隐藏 JSON 中间状态。
- 不调用已删除的业务 CLI 或脚本。
- 修改前读取现状，修改后回读实际文件。
- 失败状态和证据缺口明确可见。

## 9. 迭代规则

1. 先记录真实卡点和期望结果。
2. 优先调整 `AGENTS.md`、Skill、参考契约、Home 或 Obsidian 原生配置。
3. 只有确定性错误反复出现时才增加极薄工具。
4. 只有出现新的用户业务结果时才增加 Skill。
5. 只有 Obsidian 原生能力明确不足时才考虑插件或独立前端。
