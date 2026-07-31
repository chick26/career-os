---
status: accepted
date: 2026-07-30
---

# Adopt prompt-native, Agent-owned CareerOS workflows

## Context

CareerOS 是单用户、本地优先、Markdown 为事实源的系统。Gmail 和职位页面已经通过
Connector、网页工具和本地浏览器由 Codex 读取，但仓库同时维护来源枚举、平台 URL
规则、Pydantic Schema、业务写入 CLI、Markdown 正文拼接和多份运行策略。

这使 Agent 已经能够完成的语义工作被再次写成代码，并形成规则漂移：

- Gmail 查询同时出现在 Skill、runbook、Scheduled Task 和 Python；
- 新来源需要修改枚举和 URL 正则；
- 模板文件与 Python 正文渲染并存；
- Agent 先生成 JSON，再由代码重新生成 Markdown，而 Markdown 才是事实源。

## Decision

- Codex 直接读取来源、现有 Markdown 和相关配置。
- Codex 直接创建或最小修改 Job Note（含 Snapshot 章节）、Brief、Assessment、Resume
  和 Application。
- Skill 保存流程、证据边界、记录契约和完成门。
- 不保留来源专用解析器、业务写入 CLI、Pydantic 模型、JSON 中间状态或 Python 模板层。
- 精确幂等通过写前搜索明确职位 ID、canonical URL 和 Gmail item reference 实现。
- 低置信度重复、公司和地点关系由 Agent 解释，不由模糊字符串规则自动合并。
- 页面读取方式由 Agent 根据页面可见状态选择，不按平台硬编码。
- 每次修改都必须回读实际业务笔记。

## Obsidian integration

- Obsidian Home 提供打开 Codex/Claudian 的主按钮；Job Note 只保存业务上下文和唯一的
  父级返回链接，用户也可从命令面板打开对话。
- Project Experience 继续使用 Obsidian Templater。
- Resume 使用 LapisCV CSS 和 Obsidian 桌面端原生“导出为 PDF”。
- PDF 路径和 hash 只有在用户完成导出、检查并明确要求记录后才写入 Application。
- 不使用 CareerOS PDF 导出或 freeze 脚本。

## Consequences

- 仓库更小，业务规则集中在两个 Skill 和 `AGENTS.md`。
- Agent 对语义判断拥有更高自由度，也必须承担写前检查、最小修改和写后回读。
- 失败必须显式保留为 `alert-only` 或 Brief 的 unresolved 项；不建立隐藏 fallback。
- 如果真实运行反复证明某个纯机械动作需要确定性工具，再针对该动作增加极薄适配器；
  不预先恢复完整应用内核。
