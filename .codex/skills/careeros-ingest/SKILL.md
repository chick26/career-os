---
name: careeros-ingest
description: Safely ingest a job from a manual URL, Gmail job alert, company watch, or location watch into the CareerOS Obsidian vault. Use when the user asks to collect, import, sync, update, or review job opportunities, including weekly Gmail ingestion and attended JobsDB or LinkedIn page reads.
---

# CareerOS 收录职位

## Purpose

把职位线索变成可审计、幂等的 Job Posting。Markdown/YAML 是事实来源；本 Skill 只理解网页或邮件并产生 JSON，所有 URL 清洗、哈希、去重和写入均交给 `uv run careeros`。

## Non-negotiable boundaries

- Gmail、Chrome 与公司官网访问必须只读；绝不发送邮件、修改标签、保存职位、点击 Apply 或提交表单。
- Gmail 摘要只证明收到线索。没有完整 JD 时必须保留 `evidence_level: alert-only`。
- 只访问用户提供、邮件明确给出的职位 URL 或 Company Watch 中显式配置的招聘页。
- JobsDB/LinkedIn 每次最多读取 10 个明确链接并串行执行。不得搜索平台、自动登录、读取 Cookie/Storage/密码、处理验证码或绕过 Challenge。
- 不推断薪资、签证、远程政策、发布日期或当前招聘状态。
- 低置信度重复只填 `possible_duplicate_of`；实际关系由写入脚本决定。
- 无法解析的线索必须调用 `write-review`，不能静默丢弃。

## Route by input

### Manual URL

1. 验证输入是单个 `http` 或 `https` URL；用户备注只作上下文，不作为事实。
2. 只读打开该精确 URL。能读取完整职位页时抽取完整 JD；被登录、CAPTCHA、Cloudflare 或不可读页面阻挡时停止页面操作。
3. 按 `references/data-contract.md` 生成 JobCandidate JSON。
4. 用 Schema 校验，再执行：

```bash
uv run careeros write-job --input runtime/<run-id>/candidate.json
```

5. 被阻挡或字段不足时生成 ReviewInput JSON并执行：

```bash
uv run careeros write-review --input runtime/<run-id>/review.json
```

6. 回读返回的 Job 或 Review 文件，核对 evidence level、URL 与未知字段。

### Gmail weekly sync

1. 先搜索：

```text
label:CareerOS/JobAlerts newer_than:8d -in:spam -in:trash
```

2. `search_emails` 最多返回 20 条；只把疑似职位提醒加入 shortlist。
3. 对 shortlist 使用 `batch_read_email`。一封邮件可拆成多个 Lead，`source_message_id + lead_index` 必须稳定。
4. 仓库只保存 message reference、必要摘要和公开职位事实，不保存完整邮件。
5. 对邮件中的明确职位链接按 Manual URL 的页面规则升级；最多 10 个、串行。
6. 逐个调用 `write-job` 或 `write-review`；最后更新当周 Weekly Ingestion Brief 并回读。

### Company / Location Watch

1. 读取 `companies/` 与 `watches/locations/` 中启用的记录。
2. 优先使用记录中显式配置的 Greenhouse、Lever、Ashby 公共 API；其次读取公开招聘页；没有配置的来源不自行猜测。
3. Location 与 Company Watch 独立判断。只有 JD 明确写出地点或别名，`location_match` 才能是 `confirmed`。
4. 不从租户、伙伴、公司名称或园区关系推断办公地点。

## Completion gate

- JSON 已通过 `schemas/job-candidate.schema.json` 或 `schemas/review.schema.json`。
- CLI 返回成功，并回读持久记录。
- `alert-only` 没有伪 JD；完整 JD 有 snapshot 与 `jd_hash`。
- Weekly Brief 区分新增、升级、可能重复和 Needs Review。
- 过程细节仅写入被忽略的 `runtime/`；业务结果只写 Markdown。

## References

- 数据字段和示例：`references/data-contract.md`
- 来源与浏览边界：`references/source-policy.md`
