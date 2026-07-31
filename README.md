# CareerOS

CareerOS 是一个以 **Obsidian 为事实工作台、Codex 为执行 Agent** 的本地求职系统。
它把职位发现、经历维护、申请材料与进度管理放在同一个可阅读、可编辑的 Markdown
Vault 中。

![CareerOS Obsidian dashboard with synthetic demo data](docs/assets/careeros-dashboard-demo.jpg)

> 截图使用 `Example Labs`、`Harbour Tech` 等合成演示数据，不包含真实职位、邮箱、
> 经历、申请或简历信息。演示记录只用于截图，不随仓库分发。

## 它解决什么

CareerOS 只保留两个需要 Agent 执行的核心工作流：

1. **收录职位**：读取手动 URL、Gmail 职位提醒或明确配置的公司招聘页，创建或更新
   Job Note。
2. **准备申请**：读取完整 JD 与 Experience Library，生成 Match Assessment、定制
   Resume，以及需要时的 Cover Letter。

Markdown/YAML 是唯一业务事实源。仓库不包含业务数据库、来源专用解析器、写入 CLI、
隐藏 JSON 状态或自动投递逻辑。

```text
职位线索 / 公开职位页 / Gmail Connector
                    ↓
             CareerOS Skills
                    ↓
         直接读取和修改 Markdown
                    ↓
        Obsidian 工作台 / 原生 PDF
```

## 快速开始

### 1. 克隆并打开 Vault

```bash
git clone https://github.com/chick26/career-os.git
cd career-os
```

在 Obsidian 桌面端选择 **Open folder as vault**，打开仓库根目录，并启用内置
**Bases**。

> Obsidian 不会根据仓库中的插件清单自动下载社区插件。首次打开仍需在
> **Settings → Community plugins → Browse** 中逐一安装。

### 2. 安装插件

| 组件 | 用途 | 是否必需 |
| --- | --- | --- |
| Obsidian Bases | 领域首页中的表格、筛选和属性视图 | 必需，内置插件 |
| Dataview | 首页计数、行动列表和聚合表格 | 必需 |
| Meta Bind | Home 上的操作按钮 | 推荐 |
| Templater | “新增项目经历”按钮 | 推荐 |
| Bases Chart Views | 首页申请趋势图 | 推荐 |
| RealClaudian | 从 Home 按钮打开仓库内 Agent 对话 | 可选；使用独立 Codex 时可省略 |
| Minimal + Minimal Theme Settings | README 截图中的基础主题 | 可选 |
| Style Settings | 调整主题和 Dashboard CSS 参数 | 可选 |
| Notebook Navigator | 更清晰的 Vault 导航与 Home 入口 | 可选 |

仓库提交可分享的插件设置，但不提交插件 `main.js`、主题二进制或机器本地
`workspace.json`。

如果 Dataview 未安装或未启用，Home 中的查询会显示为代码块；如果按钮没有动作，
先检查 Meta Bind、Templater 和 RealClaudian 是否启用。

### 3. 启用样式

在 **Settings → Appearance → CSS snippets** 启用：

- `careeros-dashboard`
- `careeros-lapis-cv`

推荐同时选择 Minimal 主题。普通页面使用 `careeros-dashboard`；Resume 只有在
frontmatter 中声明以下 classes 时才使用 LapisCV：

```yaml
cssclasses:
  - lapis-cv
  - careeros-resume
```

公开仓库不提交 LapisCV 的大型字体与图标包。系统字体 fallback 可以正常显示正文；
若需要完整图标和官方字体，从
[LapisCV Releases](https://github.com/BingyanStudio/LapisCV/releases/latest)
下载对应 font snippet，放入 `.obsidian/snippets/` 后手动启用。

### 4. 在 Codex 中打开同一目录

Codex 应以仓库根目录为 workspace。开始工作前让 Agent 读取：

- `AGENTS.md`
- `CONTEXT.md`
- 对应的 `.codex/skills/`

两个仓库内 Skill 分别是：

- `$careeros-ingest`
- `$careeros-prepare-application`

使用 Gmail 周同步前，还需要为 Codex 连接 Gmail，并建立专用标签
`CareerOS/JobAlerts`。邮箱访问保持只读。

完整安装说明见 [docs/getting-started.md](docs/getting-started.md)。

## 首次配置个人资料

公开仓库不会附带任何个人资料。建议先让 Codex 初始化本地来源内容：

```text
请阅读 AGENTS.md、CONTEXT.md 和 docs/getting-started.md，
帮我初始化 CareerOS 的求职偏好、Master Resume 入口和第一条 Project Experience。
所有个人资料只保存在本地，不要修改公开 Starter 的结构文件。
```

至少维护：

- `profile/preferences.md`：目标地区、职位方向和公司关注；
- `resumes/master/`：未经职位定制的原始 Resume；
- `experiences/employment/`：任职时间线和职责主题；
- `experiences/projects/`：完整项目、专项或持续性工作主题；
- `experiences/background/`：教育、证书、语言和荣誉。

这些个人目录默认被 `.gitignore` 排除，不会因为普通 `git add .` 进入公开仓库。

## 用法一：收录职位

### 手动 URL

在 Home 点击“打开 Codex 收录职位”，或直接告诉 Codex：

```text
使用 $careeros-ingest 收录这个职位：
<公开职位 URL>
```

Agent 会：

1. 读取页面并选择直接网页读取、`curl` 或本地浏览器；
2. 搜索明确职位 ID、canonical URL 与来源引用；
3. 创建或最小更新 `jobs/todo/` 中的 Job Note；
4. 取得完整 JD 时，在同一文件保存 `JD Snapshot` 与 `jd_hash`；
5. 写入后回读实际文件。

如果只能确认邮件线索，职位必须保持 `evidence_level: alert-only`。邮件摘要不能冒充完整
JD，也不能直接用于生成最终申请材料。

### Gmail 周同步

建立 `CareerOS/JobAlerts` 标签后，可以要求：

```text
使用 $careeros-ingest 执行 Gmail weekly sync。
只读查询 CareerOS/JobAlerts，逐封处理疑似职位提醒，
完成后回读所有 Job Note 和 Weekly Brief。
```

一封邮件可以产生零个、一个或多个职位。无法建立最低职位身份的内容进入当周
Weekly Brief 的 unresolved 项，不会静默丢弃。

在创建 Scheduled Task 前，必须先完整手动运行并验收一次。具体门槛见
[docs/gmail-weekly-automation.md](docs/gmail-weekly-automation.md)。

## 用法二：准备申请

先打开一个 Job Note，并确认它包含完整 `JD Snapshot` 和 `jd_hash`，然后告诉 Codex：

```text
使用 $careeros-prepare-application 为当前职位准备申请。
```

Agent 会直接读取 Job、完整 Experience Library、Preferences 与 Master Resume，并在
对应 Application 文件夹中创建或更新：

```text
applications/<application-id>/
├── application.md
├── match-assessment.md
├── resume-en.md
└── cover-letter-en.md    # 仅在 JD 或用户明确要求时生成
```

已有文件会先被完整读取，再做最小修改；职位定制流程不会原地改写 Master Resume 或
Experience Library。

### 导出 Resume PDF

1. 在 Obsidian 打开 `resume-en.md`；
2. 检查 LapisCV 预览、分页、字体和链接；
3. 执行 **File → Export to PDF**；
4. 检查 PDF 文本层和 ATS 可读性；
5. 需要时让 Codex 记录最终 PDF 路径与 SHA-256。

CareerOS 不实现 PDF 导出脚本。`ready` 只表示本地材料已由用户检查；只有用户实际投递
后明确写入的 `applied` 才证明完成投递。

## 页面与目录

CareerOS 只有四类页面：

| 页面类型 | 位置 | 规则 |
| --- | --- | --- |
| 根首页 | `Home.md` + `Home.base` | 唯一总入口，显示五项固定路由 |
| 领域首页 | Jobs、Applications、Experiences、Companies | 文字说明与同目录 Base 组合 |
| 业务明细 | Job、Application、Experience、Company | 只显示返回所属领域首页的链接 |
| 导出材料 | Resume、Cover Letter、PDF | 不插入路由、callout 或工具条 |

```text
Home.md
Home.base
jobs/
├── Jobs.md
├── Jobs.base
├── todo/
└── archive/
applications/
├── Applications.md
├── Applications.base
└── <application-id>/
experiences/
├── Experiences.md
├── Experiences.base
├── employment/
├── projects/
└── background/
companies/
├── Companies.md
└── Companies.base
profile/
resumes/master/
.codex/skills/
.obsidian/
docs/
templates/
```

Job 明细只使用 `todo/` 与 `archive/`；Match Assessment 始终属于对应的 Application。
`profile/` 与 `resumes/master/` 是来源资料，不构成第五个首页。

## 安全与证据边界

- Gmail 与网页访问默认只读。
- 不保存 OAuth token、Cookie、完整邮箱导出或个人追踪 URL。
- 不从缺失字段推断薪资、签证、远程政策或招聘状态。
- 精确重复项更新同一 Job；低置信度相似项只记录 `possible_duplicate_of`。
- 静态公开页面可以直接读取；需要渲染或当前会话时使用本地浏览器。
- 登录、CAPTCHA、Cloudflare、限流或证据不足时停止并如实记录。
- 不自动发送邮件、点击 Apply、提交表单或投递职位。

## 公开分享

本仓库的 `.gitignore` 默认排除个人职位、公司、经历、申请、简历、邮箱内容、导出文件、
插件二进制和 Obsidian workspace。

应通过 Git 发布本仓库。不要直接压缩一个已经用于真实求职的本地 Vault，因为被 Git
忽略的私人文件仍可能存在于工作目录中。

## 进一步阅读

- [安装与首次使用](docs/getting-started.md)
- [产品设计基线](docs/product-design.md)
- [Prompt-native 技术架构](docs/architecture.md)
- [领域语言](CONTEXT.md)
- [Gmail 周同步与 Scheduled Task](docs/gmail-weekly-automation.md)
- [ADR-0008：Agent 直接拥有工作流](docs/adr/0008-adopt-prompt-native-agent-owned-workflows.md)
