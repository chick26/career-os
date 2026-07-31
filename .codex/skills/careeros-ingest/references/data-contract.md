# Job Posting Markdown contract

Markdown 是唯一业务事实源。直接创建或最小更新 `jobs/todo/*.md`；不再需要当前行动的
职位移入 `jobs/archive/`。不要维护平行 JSON。

## 最低可识别身份

创建 Job Posting 至少需要：

- 明确职位标题；
- 明确公司；
- 公开职位 URL；
- 可追溯来源。

缺少这些信息时写入当周 Weekly Brief 的 unresolved 项，不要创建带猜测值的 Job。

## Frontmatter

使用开放的 `source_platform` 字符串，不维护平台枚举。未知值写 `unknown`。

```yaml
---
type: job-posting
job_id: <stable-id>
decision_status: review
evidence_level: alert-only
title: <explicit title>
company: <explicit company>
company_ref:
location: unknown
location_raw: unknown
matched_location_preferences: []
location_match: unknown
matched_company_watches: []
employment_type: unknown
job_category: unknown
work_mode: unknown
salary: unknown
visa_sponsorship: unknown
source_platform: <source slug>
source_message_id:
source_refs: []
external_job_id:
discovered_at: <ISO 8601 with timezone>
last_seen_at: <ISO 8601 with timezone>
canonical_url: <sanitized public http/https URL>
jd_hash:
assessment_ref:
qualification_fit: unknown
opportunity_fit: unknown
recommendation: review
possible_duplicate_of:
parse_confidence: medium
tags:
  - career-os/job
---
```

不要因为字段缺失而推断事实；使用 `unknown` 或空值。

## Stable identity

- 明确平台职位 ID：`<source-platform>-<external-job-id>`。
- 没有明确职位 ID：使用 canonical URL 的稳定短哈希。
- Gmail 每项来源写入 `source_refs`：`gmail:<message-id>:<item-index>`。
- 标题变化不改变已有 `job_id` 或文件路径。`canonical_url` 不保存带个人追踪参数的链接。

只把完全相同的 ID、URL 或 source ref 当成确定重复。语义相似项保留独立记录，并用
Wikilink 写入 `possible_duplicate_of`。

## Job body

正文由 Agent 根据实际内容组织，但至少包含：

1. frontmatter 后的唯一父级入口：
   `> [!parent-nav]` 与 `> [[jobs/Jobs|← 返回职位首页]]`
2. `# <Title> — <Company>`
3. `## Evidence boundary`
4. `## Extracted facts`
5. 取得完整页面时包含 `## JD Snapshot`
6. `## Unknowns`
7. `## Next action`

不要添加页面工具条或第二组导航，也不要复制固定占位正文。只写来源明确支持的事实和
当前应执行的下一步。

新建或修改 Job Note 后，在 Obsidian 实际点击 `parent-nav` 返回 `jobs/Jobs`；不要只检查
Markdown 中的链接文本。

## JD Snapshot

只有取得完整页面内容时，才在同一 Job Note 写入 `## JD Snapshot`。该章节保存页面可见
的完整职位描述；导航、推荐位和页脚不属于 JD。

- `jd_captured_at` 保存抓取时间；
- `jd_hash` 保存该次完整 JD 内容的 SHA-256；
- 相同 hash 只更新 `last_seen_at`；
- hash 变化时，在同一 Job Note 保留旧抓取时间、hash 和旧内容，再写入当前 Snapshot；
- 不创建独立 Snapshot 目录或其他第二份职位事实。

证据等级：

- `alert-only`：只有提醒或不完整页面；
- `jd-snapshot`：已保存完整 JD；
- `page-reverified`：准备申请前重新读取了精确页面。

## Unresolved input

无法建立最低身份时，在 `jobs/archive/YYYY-Www.md` 记录：

- 来源引用；
- 可用的公开 URL；
- 失败原因；
- 已观察到的事实；
- 未执行的动作。

该条目是诚实的完成结果，不是独立业务实体或隐式重试队列，也不另建 Review 文件。

## Todo and archive

- `jobs/todo/`：仍需补全、判断、准备申请或跟进的 Job Posting。
- `jobs/archive/`：`decision_status: skipped | expired` 或用户明确不再处理的 Job Posting，
  以及历史采集 Brief。

移动文件前先更新明确状态并回读；不要把 `ready` 或 `applied` 的 Application 状态自动
改写成 Job 归档判断。搜索精确身份时必须同时搜索两个目录。
