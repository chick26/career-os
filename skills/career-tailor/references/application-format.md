# 申请包结构与格式参考

每次决定为一个岗位做评估或定制材料时，在 `<CAREER_ROOT>/applications/<app-id>/` 下建一个独立文件夹（通常命名 `app-<job-id>`）。

```text
applications/<app-id>/
├── application.md          # 申请状态、关联文件和冻结记录
├── match-assessment.md     # 逐项 JD 匹配判断
├── resume-en.md            # 或 resume-zh.md（纯净导出稿，无导航）
├── cover-letter-en.md      # 可选，仅在 JD 或用户要求时创建
└── exports/                # 用户经 Obsidian 原生导出的 PDF
```

不往任何文件里插入 `parent-nav` 或按钮代码块；简历和求职信正文必须绝对干净。

## 1. `match-assessment.md`

```yaml
---
type: match-assessment
job: "[[Career/jobs/jobsdb-96061138]]"   # 按实际 Vault 相对路径
job_id: jobsdb-96061138
jd_hash: <current-jd-hash>
qualification_fit: moderate    # strong | moderate | weak | unknown
opportunity_fit: strong        # strong | moderate | weak | unknown
recommendation: apply          # apply | review | skip
stale: false
generated_at: "2026-12-04T11:00:00+08:00"
---
```

正文至少包含 3 部分：
1. **结论与建议**：值不值得投、核心优势、最大顾虑。
2. **逐项对照（JD 要求 → 个人经历）**：每条写清 `match | partial | gap | unknown`、引用至少一条真实经历笔记（`gap`/`unknown` 可留空）与简明理由。
3. **风险、未知条件与补充建议**：JD 没写清的条件，以及用户如果能补充核实会显著加分的 2～3 个问题。

## 2. `resume-<lang>.md`

```yaml
---
type: tailored-resume
language: en                   # en | zh
application_id: app-jobsdb-96061138
job: "[[Career/jobs/jobsdb-96061138]]"
jd_hash: <current-jd-hash>
source_experiences:
  - "[[Career/experiences/模型服务底座]]"
stale: false
generated_at: "2026-12-04T11:00:00+08:00"
cssclasses:
  - lapis-cv
  - resume-atelier-note
  # 中文简历额外加一行：- lapis-cv-zh
---
```

> 更新已有简历时，务必保留用户通过 Resume Atelier 写入的版式字段：`resume_style`、`resume_density`、`resume_layout`、`resume_sections`、`resume_paper` 等，不要在改内容时把版式重置。

## 3. `application.md`

```yaml
---
type: application
application_id: app-jobsdb-96061138
status: preparing              # preparing | ready | applied | interviewing | offer | rejected | withdrawn | closed
job: "[[Career/jobs/jobsdb-96061138]]"
company: China Mobile Hong Kong
role: Intelligent Agent & Model Development Manager
created_at: "2026-12-04T11:00:00+08:00"
resume: "[[Career/applications/app-jobsdb-96061138/resume-en]]"
cover_letter:                  # 未生成则省略或留空
source_experiences:
  - "[[Career/experiences/模型服务底座]]"
---
```

仅在用户完成原生 PDF 导出、亲自检查并明确要求记录时，追加冻结字段并更新 `status: ready`：

```yaml
frozen_at: "2026-12-04T14:20:00+08:00"
frozen_resume_markdown: "[[Career/applications/app-jobsdb-96061138/resume-en]]"
frozen_resume_markdown_sha256: <sha256>
frozen_resume_pdf: Career/applications/app-jobsdb-96061138/exports/resume.pdf
frozen_resume_pdf_sha256: <sha256>
```

仅在用户明确说明已完成外部提交后，再更新 `status: applied` 与 `applied_at: YYYY-MM-DD`。历史已冻结申请保持原样，不重写历史哈希。
