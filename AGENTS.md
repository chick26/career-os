# CareerOS project guidance

## Working language

- 默认使用中文沟通和编写面向用户的报告。
- 代码、字段名和外部系统标识可以使用英文。

## Evidence boundaries

- Gmail 职位提醒只证明某个时间点收到了一条职位线索。不要把邮件摘要描述成完整或当前有效的 JD。
- 在生成职位定制简历、Cover Letter 或面试材料前，必须保存完整 JD 快照；无法取得时应明确标记 `alert-only`。
- 不要从缺失字段推断薪资、签证支持、远程政策、发布日期或招聘状态。
- 对低置信度重复项只记录 `possible_duplicate_of`，不要自动合并。

## Data ownership

- 人工可读的 Markdown 记录是业务事实来源。
- SQLite、搜索索引和派生报表只能作为可重建投影，不得成为隐藏的第二事实来源。
- Master CV、原始经历和成果证据不可被职位定制流程原地修改。
- 不在仓库中保存 Gmail OAuth token、Cookie、完整邮箱导出或带个人追踪参数的原始链接。

## Agent-owned execution

- Codex 直接读取来源、检查现有 Markdown、生成或最小修改业务笔记，并在完成前回读。
- 不建立来源专用解析器、业务写入 CLI、隐藏 JSON 中间状态或 Python 模板渲染层。
- 写入前先按明确职位 ID、canonical URL、`source_message_id + item_index` 搜索精确记录。
- 语义相似项由 Agent 说明并写入 `possible_duplicate_of`；不得用标题、公司和地点的模糊规则自动合并。
- 页面读取方式由 Agent 按实际页面决定：静态公开内容可直接读取；需要渲染、当前会话或投递前复核时使用本地浏览器。
- 登录、CAPTCHA、Cloudflare、限流或证据不足时停止，不建立隐藏 fallback，不把提醒摘要伪装成完整 JD。

## Automation safety

- 邮箱访问默认只读，并限制在 CareerOS 专用标签。
- 自动化可以读取、解析、评分和生成草稿，但不得自动投递职位、发送邮件或提交表单。
- 处理必须幂等；重复读取同一邮件不得创建重复职位记录。
- 无法解析的邮件进入待复核区，不得静默丢弃。
- `ready` 只能表示用户已经检查本地材料；`applied` 只能由用户明确写入。
- Resume PDF 使用 Obsidian 桌面端原生“导出为 PDF”；CareerOS 不实现 PDF 导出脚本。

## Obsidian page model

- 只使用四类页面：`Home.md` 根首页、带同目录 Base 的领域首页、业务明细页、无导航的导出材料。
- Home、Jobs、Applications、Experiences 和 Companies 顶部统一显示 `首页 → 职位首页 → 申请首页 → 经历首页 → 公司首页` 路由，并高亮当前页面。
- 领域首页中不含 Base、但需要与 Base 内容面板同宽的 `dashboard-section` 使用 `align-base` metadata。
- Job、Company 和 Experience 明细在 frontmatter 后使用唯一的 `parent-nav` callout 返回对应领域首页。
- Application Pack 返回申请首页；Match Assessment 返回所属 Application Pack。
- Resume 和 Cover Letter 是导出材料，不插入导航，避免污染 Obsidian 原生 PDF。
- 不使用额外页面工具条；它与统一路由和 `parent-nav` 重复。打开 Codex 使用 Home 按钮或命令面板。
- 新建或修改上述业务笔记后，必须实际点击父级链接验证能够返回，不能只检查 Markdown 文本。

## Verification

- 修改 Gmail 收录提示词时，至少使用脱敏后的真实样本验证 JobsDB、LinkedIn 和未知来源三类路径。
- 修改幂等说明时，验证同一职位重复提醒、同公司同名不同地点、职位重新发布三个场景。
- 完成自动化后，必须回读生成的 Job 记录和每日简报，不能只依赖命令返回成功。
- 修改现有 Resume、Assessment 或 Application 前先读取当前文件；写后回读并核对引用、证据等级和状态。
