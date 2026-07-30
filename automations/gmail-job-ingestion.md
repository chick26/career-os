---
type: runbook
status: active
automation: gmail-job-ingestion
tags:
  - career-os/automation
---

# Gmail / Chrome weekly ingestion

## Purpose

每周有界读取 CareerOS 专用 Gmail 标签，生成或升级 Job Posting、JD Snapshot 和
Weekly Ingestion Brief。Needs Review 是 Job List 的过滤视图。邮箱和平台页面均只读。

## Search scope

唯一正式查询：

```text
label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash
```

正式周任务不得退回宽泛 sender 查询。标签不存在或无结果时，记录阻塞并结束。

## Steps

1. `search_emails` 最多返回 20 个摘要。
2. 仅对疑似职位提醒调用 `batch_read_email`。
3. 一封邮件识别零个、一个或多个职位；`source_message_id + item_index` 保证幂等。
4. 只保存 message reference、必要摘要和公开职位事实，不保存完整邮件。
5. 清除追踪参数后生成 canonical URL。
6. 对最多 10 个明确职位链接串行执行 Chrome 读取：
   - 使用当前会话，但不读取或导出 Cookie；
   - 不自动搜索、登录或处理 CAPTCHA/Cloudflare；
   - 不点击 Save、Apply 或任何提交按钮。
7. 取得完整 JD 后保存不可变 Snapshot，并按页面证据设置 `jd-snapshot` 或 `page-reverified`。
8. 页面不可读但具有最低职位身份时保存为 `alert-only` Job Posting，由 Needs Review
   视图呈现；无法建立最低身份时只记录运行失败和 Brief 摘要。不得构造伪 JD。
9. 生成或更新 `jobs/briefs/YYYY-Www.md`。
10. 回读所有新增/升级 Job、Needs Review 视图结果和 Weekly Brief 后才报告成功。

## Deduplication

- 自动聚合：平台职位 ID、canonical URL、同一邮件职位项引用。
- 不自动聚合：相似公司/标题/地点。
- 同公司同名不同地点必须保留两条。
- 重新发布只写 `possible_duplicate_of`。

## Starter validation status

- 自动化默认未启用，且不假定 Gmail 中已经存在 `CareerOS/JobAlerts`。
- `examples/linkedin-alert-only.json` 可用于验证最小 `alert-only` 写入路径。
- 每位使用者都必须用自己的只读标签和浏览器会话完成一次 attended 验收。

## Enable gate

只有同时满足以下条件才启用自动计划：

1. Gmail 中已由用户建立 `CareerOS/JobAlerts` 标签/过滤器；
2. 正式标签查询能返回预期职位提醒；
3. 手动运行 `scripts/automations/gmail-weekly-sync.sh` 成功；
4. 已回读新增 Job 和 Weekly Brief；
5. Chrome 的 JobsDB/LinkedIn attended 验证仍稳定，或已明确接受 `alert-only` 退化模式。
