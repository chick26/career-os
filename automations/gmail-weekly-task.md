---
type: automation-spec
status: blocked
automation: gmail-weekly-sync
timezone: Asia/Hong_Kong
schedule: "Monday 10:00"
blocked_by: Gmail label CareerOS/JobAlerts is absent
tags:
  - career-os/automation
---

# Gmail weekly Scheduled Task

## Intended schedule

- 时区：Asia/Hong_Kong
- 时间：每周一 10:00
- 项目：本地 `career-os`
- 入口：`$careeros-ingest`
- 请求：运行 Gmail weekly sync，并严格执行 `automations/gmail-job-ingestion.md`

## Task prompt

```text
在当前 CareerOS 项目运行 $careeros-ingest 的 Gmail weekly sync。
只读查询 label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash。
search 最多 20 封，batch read 仅限疑似职位提醒；明确职位链接最多串行读取 10 个。
不得修改 Gmail、导出 Cookie、自动登录、处理验证码、点击 Apply/Save 或提交表单。
使用 careeros CLI 写入结构化结果，生成 Weekly Ingestion Brief，并回读所有新增 Job、
Needs Review 过滤视图和 Brief。
```

## Why it is not enabled

2026-07-28 的只读检查确认专用 Gmail 标签尚不存在。按照启用门，在用户建立标签/过滤器并成功手动运行一次之前，不创建或启用 Scheduled Task。
