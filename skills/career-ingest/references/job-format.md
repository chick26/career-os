# 职位记录格式与去重约定

只保留真正有用的核心字段，去掉为特定看板硬凑的衍生字段和导航样板。

## 1. 存放位置

- 活跃职位：`<CAREER_ROOT>/jobs/<job-id>.md`
- 归档职位与周同步简报：`<CAREER_ROOT>/jobs/archive/`（周简报命名为 `YYYY-Www.md`）
- 关注公司清单（按需创建）：`<CAREER_ROOT>/jobs/watchlist.md`

> 搜索和读取时，如果用户目录里已有历史 `jobs/todo/`，一并纳入搜索范围，避免和旧记录撞车。

## 2. 最低可建档条件

至少确认 3 项事实才能建一条职位笔记：
1. 明确的职位名称；
2. 明确的公司名；
3. 公开职位链接，或用户明确提供的内推/粘贴 JD 来源。

连这三项都确认不了时，不要靠猜创建假记录；单次收录直接告诉用户缺什么，批量同步则记入当周简报的「未能识别」。

## 3. 稳定 ID 与精确去重

- 有平台职位 ID：`<source_platform>-<external_job_id>`（如 `jobsdb-96061138`、`linkedin-4443805938`）。
- 没有平台 ID：用清洗后的 `canonical_url`（或内推标题+公司）生成简短稳定 slug/短哈希。
- 职位改标题时不改已有 `job_id` 和文件名。

写入前按以下顺序精确搜索（覆盖 `jobs/`、`jobs/todo/` 和 `jobs/archive/`）：
1. `source_platform` + `external_job_id` 完全一致；
2. 清洗后的 `canonical_url` 完全一致；
3. 同一来源引用（如 `gmail:<message-id>:<item-index>`）完全一致。

命中任一条即更新原文件；仅公司、标题、地点相似时独立建档，并在 `possible_duplicate_of` 里放 wikilink 提示人工判断。

## 4. Frontmatter（精简版）

```yaml
---
type: job-posting
job_id: jobsdb-96061138
status: active              # active | shortlisted | skipped | expired
evidence: jd-snapshot       # alert-only | jd-snapshot | verified
title: Intelligent Agent & Model Development Manager
company: China Mobile Hong Kong
location: Kwai Hing, Hong Kong
work_mode: unknown          # onsite | hybrid | remote | unknown
salary: unknown
source_platform: jobsdb     # 开放小写字符串，如 linkedin / jobsdb / greenhouse / manual-paste
external_job_id: "96061138"
canonical_url: https://hk.jobsdb.com/job/96061138
source_refs:
  - https://hk.jobsdb.com/job/96061138
discovered_at: "2026-12-04T10:30:00+08:00"
last_seen_at: "2026-12-04T10:30:00+08:00"
jd_captured_at: "2026-12-04T10:30:00+08:00"
jd_hash: <sha256-of-jd-snapshot>
recommendation: review      # apply | review | skip（评估后由 career-tailor 更新）
possible_duplicate_of:      # 无则留空或省略
---
```

> 兼容旧库：读取老笔记时，同样识别旧字段 `decision_status`（对应 `status`）和 `evidence_level`（对应 `evidence`）。绝不要因为一个职位收录时间很久，就擅自把 `active` / `review` 改成 `expired`。

## 5. 职位笔记正文结构

不插 `parent-nav` 或按钮代码块，正文保持清晰可读：

```markdown
# <职位名称> · <公司>

## 来源与证据说明
简明写清从哪来、是否已拿到完整 JD、抓取或粘贴的时间。

## 关键信息摘录
- 地点、全职/兼职、部门、语言或投递材料要求（只写明确出现的事实）。

## JD Snapshot
<!-- 仅在取得完整职位描述时保留此章节；只放 JD 正文，去掉网站导航、推荐位和页脚 -->

## 待确认与未提及
- 明确列出页面没写的条件（如薪资、签证支持、远程政策、截止日期）。

## 下一步
- 一句话写清现在该干嘛（例如“已拿到完整 JD，可以直接评估匹配度”或“页面需要登录，复制 JD 贴给我即可补全”）。
```

若原页面 JD 发生变更，在文末新增 `## 历史 JD 快照`，保留旧的抓取时间、`jd_hash` 与旧正文。
