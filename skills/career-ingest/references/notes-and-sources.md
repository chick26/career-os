# 职位记录与来源说明

## 1. 存放与字段

- 活跃职位：`<CAREER_ROOT>/jobs/<job-id>.md`
- 归档与周同步简报：`<CAREER_ROOT>/jobs/archive/`（周简报用 `YYYY-Www.md`）
- 关注公司清单（按需创建）：`<CAREER_ROOT>/jobs/watchlist.md`

用户已经给了明确编号的直接沿用；有平台 ID 用 `<平台>-<ID>`（如 `jobsdb-96061138`），否则用短名。写入前同时搜 `jobs/`、`jobs/archive/` 和旧 `jobs/todo/`，按职位 ID、规范链接或同一邮件项去重。只是标题和公司相近、拿不准是不是同一个岗位的，分开建档并加一行 `possible_duplicate_of: "[[jobs/已有职位]]"` 提醒用户判断。

```yaml
---
type: job-posting
job_id: jobsdb-96061138
title: Intelligent Agent & Model Development Manager
company: China Mobile Hong Kong
location: Hong Kong
url: https://hk.jobsdb.com/job/96061138
status: active          # active | shortlisted | skipped | expired
evidence: full-jd       # full-jd | alert-only
updated: 2026-12-09
---
```

> 没写到的字段直接省略，不用填满 `unknown`。兼容读取旧字段 `decision_status`、`evidence_level`、`canonical_url` 和 `jd-snapshot`。不要仅凭时间久把 `active` 改成 `expired`。

正文保持自然干净：简短记一下来源、关键事实和 JD 没写明的条件，完整 JD 原文放在 `## 职位描述`（兼容旧的 `## JD Snapshot`），去掉网页导航和页脚。只有提醒摘要时，不写这一节。

## 2. 网页读取与遇阻处理

- 静态公开页直接抓或用 `curl`；需要 JS 渲染或复核实时页面再用本地浏览器只读查看。
- 遇到登录墙、CAPTCHA、Cloudflare、限流，或继续点会触发收藏/投递/提交表单时，立刻停手。摘要或读取失败不能覆盖已存的完整 JD，也不能把 `full-jd` 降为 `alert-only`。
- 中文 JD 看同一岗位的职责和任职要求等关键信息是否齐全，不按英文词数判断。遇到“详见附件”、截图截断或多岗混杂无法分清时，缺完整正文的职位标 `alert-only` 并说明缺哪段。
- 去重和保存前去掉 `utm_*`、`trk`、`refId`、`fbclid` 等追踪参数，保留标识职位的查询参数或 URL 片段（如 `postId`）。不存 Cookie、token 或整封原始邮件。

## 3. 按需：Gmail 同步与关注公司

一封提醒有多个岗位时，逐条按明确编号或规范链接去重，新线索分别建档为 `alert-only`。不能仅凭同一个邮件 ID 合并岗位，也不保存整封邮件。

- **Gmail 同步**（仅用户明确要求且当前会话有只读 Gmail 工具时）：只读查专用标签（默认 `label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash`），逐封提取职位线索，不存整封原邮件；把每条处理结果（新增 / 更新 / 无变化 / 疑似重复 / 未能识别）汇总到 `jobs/archive/YYYY-Www.md`。
- **关注公司**（仅用户明确要求时）：读取 `jobs/watchlist.md`（兼容旧 `companies/`），只看清单里明确列出的公开招聘页或公共 ATS，不乱猜招聘板 ID，也不凭公司名推断办公地点。
