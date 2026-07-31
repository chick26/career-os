---
name: careeros-ingest
description: Safely create or minimally update a CareerOS Job Note in jobs/todo or jobs/archive from manual URLs, Gmail alerts, company watches, or location preferences. Use for a single job, a bounded Gmail weekly sync, a full-JD upgrade of an alert-only record, or an unresolved ingestion result.
---

# CareerOS 收录职位

把职位线索直接变成可审计的 Markdown Job Posting。Agent 拥有来源理解、页面工具选择、
去重判断和笔记写作；不要生成 JSON 中间文件，不要调用业务写入脚本。

## 开始前

1. 读取仓库 `AGENTS.md`。
2. 读取 [记录契约](references/data-contract.md)。
3. 涉及 Gmail 或网页时读取 [来源策略](references/source-policy.md)。
4. 读取 `jobs/todo/`、`jobs/archive/` 中的相关 Job、`companies/` 中的相关 Company Note；
   存在时再读取 `profile/preferences.md` 和当前 `jobs/archive/YYYY-Www.md` Brief。不要假设
   空状态。

## 不可协商边界

- Gmail、网页和浏览器访问只读；不修改标签、保存职位、登录、点击 Apply 或提交表单。
- 邮件摘要只证明收到线索。没有完整页面证据时保持 `evidence_level: alert-only`。
- 不推断薪资、签证、远程政策、发布日期或当前招聘状态。
- 低置信度相似项只记录 `possible_duplicate_of`，不要自动合并。
- 无法建立最低职位身份时写入 `jobs/archive/YYYY-Www.md` 的明确失败项，不要静默丢弃或
  创建伪 Job。
- 每次写入前读取目标文件；每次写入后回读实际文件。

## 手动 URL

1. 接受一个明确的 `http` 或 `https` 职位链接；备注只作上下文。
2. 按来源策略选择直接网页读取、`curl` 或本地浏览器。不要按平台名称硬编码工具。
3. 提取页面明确展示的职位事实。无法安全取得完整页面时停止继续观察。
4. 按记录契约搜索精确身份并创建或最小更新 Job Posting。
5. 取得完整 JD 时写入同一 Job Note 的 `JD Snapshot` 章节，并计算内容 SHA-256。
6. 回读 Job，核对证据等级、URL、JD 内容、未知字段和引用。

## Gmail weekly sync

1. 使用 Gmail Connector 只读搜索：

```text
label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash
```

2. 先查看摘要，再逐封读取疑似职位提醒；不要保存完整邮件。
3. 一封邮件可识别零个、一个或多个职位。为每项建立稳定
   `source_ref: gmail:<message-id>:<item-index>`。
4. 对每个明确职位链接独立执行手动 URL 流程。工具和观察次数由实际页面决定，但保持
   有界，不为“多抓一些”而搜索平台。
5. 对每项明确记录 `created | updated | unchanged | possible-duplicate | unresolved`。
6. 更新 `jobs/archive/YYYY-Www.md`，覆盖本轮全部已读提醒。
7. 回读所有新增或修改的 Job 和 Weekly Brief。

## Company Watch / Location Preference

1. 读取 `companies/` 中启用的 Company Watch，以及 `profile/preferences.md` 中的地点偏好。
2. 只使用记录中明确配置的招聘页或公共 ATS；不要猜测 board ID。
3. 直接阅读候选页面并进行语义判断。
4. 只有 JD 或结构化地点字段明确支持时，才把对应 ID 写入
   `matched_location_preferences` 并设置 `location_match: confirmed`。
5. 不从公司名称、园区租户、伙伴关系或相似词推断办公地点。

## 精确幂等

写入前依次搜索：

1. 明确的 `source_platform + external_job_id`；
2. 完全相同的 canonical URL；
3. 完全相同的 `gmail:<message-id>:<item-index>`。

命中任一精确身份时更新原 Job，不新建副本。公司、标题和地点相似只能产生
`possible_duplicate_of` 建议。

## 完成门

- 每封已读邮件都有明确结果；没有遗漏或静默丢弃。
- `alert-only` 没有伪造 JD。
- 完整 JD 存在于同一 Job Note 的 `JD Snapshot` 章节，并有 `jd_hash` 和抓取时间。
- 页面内容变化时，旧抓取内容和 hash 仍在同一 Job Note 的历史段落中可追溯。
- 所有修改文件已回读；每个新增或修改的 Job Note 都已在 Obsidian 实际点击 `parent-nav`
  返回 `jobs/Jobs`，而不只检查 Markdown 文本。
- Weekly Brief 区分新增、升级、未变化、可能重复和 unresolved。
