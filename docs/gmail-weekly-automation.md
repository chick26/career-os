---
type: automation-spec
status: template
automation: gmail-weekly-sync
timezone: Asia/Hong_Kong
schedule: "Monday 10:00"
tags:
  - career-os/automation
---

# Gmail 周同步与 Scheduled Task

本文件只记录运行范围、共享 Prompt 和启用门。实际业务步骤以
`$careeros-ingest` Skill 为准，不在这里复制第二套解析或写入规则。

## 正式读取范围

Gmail Connector 只读查询：

```text
label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash
```

- 先读摘要，再逐封读取疑似职位提醒；单次最多处理 20 封摘要。
- 一封邮件可以产生零个、一个或多个职位项。
- 每项使用 `gmail:<message-id>:<item-index>` 作为稳定 source ref。
- Agent 根据页面实际状态选择直接读取、`curl` 或本地浏览器。
- 不修改 Gmail，不导出 Cookie，不自动登录、处理验证码、点击 Save/Apply 或提交表单。
- 直接创建或最小更新 Job、JD Snapshot 和 Weekly Brief；完成后回读实际文件。

## 共享 Starter 状态

公开仓库不包含 Gmail 连接、标签内容、邮件样本或任何验证结论。每个使用者都必须先在
自己的邮箱中建立专用标签，完整手动同步一次并回读实际 Job 与 Weekly Brief。完成之前，
不要创建或启用 Scheduled Task。

## Scheduled Task prompt

```text
在当前 CareerOS 项目运行 $careeros-ingest 的 Gmail weekly sync。
只读查询 label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash。
先读取摘要，再逐封读取疑似职位提醒；一封邮件可以产生零个、一个或多个职位。
不得修改 Gmail、导出 Cookie、自动登录、处理验证码、点击 Apply/Save 或提交表单。
根据页面实际状态自行选择直接网页读取、curl 或本地浏览器。
直接创建或最小更新 Markdown Job、JD Snapshot 和 Weekly Brief。
写入前搜索精确 source ref、职位 ID 和 canonical URL；完成后回读所有修改文件。
无法建立最低职位身份的输入必须作为 Weekly Brief 的 unresolved 项保留。
```

## 启用门

只有在自己的 Vault 中同时满足以下条件，才创建或启用 Scheduled Task：

1. 正式标签查询能够返回预期提醒；
2. 在 Codex 中完整手动运行一次 `$careeros-ingest` Gmail weekly sync；
3. 本轮每封已读邮件都有明确结果；
4. 已回读新增或修改的 Job、Snapshot 和 Weekly Brief；
5. 页面读取失败能诚实保留为 `alert-only` 或 Brief 的 unresolved 项。

启用后 Scheduled Task 直接运行上面的 Prompt，不调用本地同步脚本。
