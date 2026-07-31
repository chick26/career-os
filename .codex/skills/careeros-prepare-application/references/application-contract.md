# Application Markdown contract

直接维护 Markdown；不要生成平行 JSON 或依赖业务写入 CLI。

## 页面导航

- `application.md` 在 frontmatter 后只放一个 `parent-nav`，返回
  `[[applications/Applications|← 返回申请首页]]`。
- `match-assessment.md` 返回同目录的 `application.md`。
- Resume 与 Cover Letter 不插入路由、callout 或页面工具条，避免污染原生 PDF。
- 新建或修改 Application Pack 后，在 Obsidian 实际点击 Application 的 `parent-nav`，并从
  Match Assessment 点击回 Application；不要只检查 Markdown 文本。

## Match Assessment

路径：

```text
applications/<application-id>/match-assessment.md
```

Frontmatter：

```yaml
---
type: match-assessment
job: "[[<current Job Note path>]]"
job_id: <job-id>
jd_hash: <current JD hash>
qualification_fit: strong | moderate | weak | unknown
opportunity_fit: strong | moderate | weak | unknown
recommendation: apply | review | skip
stale: false
generated_at: <ISO 8601 with timezone>
tags:
  - career-os/assessment
---
```

正文至少包含 Conclusion、逐项 `JD requirement → Experience Library`、Risks and
unknowns。`match` 和 `partial` 必须引用至少一个真实经历路径；`gap` 和 `unknown`
可以为空。

## Tailored Resume

路径：

```text
applications/<application-id>/resume-en.md
```

Frontmatter：

```yaml
---
type: tailored-resume
application_id: <application-id>
job: "[[<current Job Note path>]]"
jd_hash: <current JD hash>
source_experiences:
  - "[[experiences/...]]"
stale: false
generated_at: <ISO 8601 with timezone>
cssclasses:
  - lapis-cv
  - careeros-resume
tags:
  - career-os/resume
---
```

`source_experiences` 只列实际使用的 Experience Library 笔记。整条
`source_status: pending-confirmation` 的记录不得用于 Resume。准备或复核材料时重新读取
这些来源；不维护需要代码生成的合成 revision。

## Application

路径：

```text
applications/<application-id>/application.md
```

Frontmatter 至少保存：

- `type: application`
- `application_id`
- `status`
- `job`
- `company`
- `role`
- `created_at`
- `resume`
- optional `cover_letter`
- `source_experiences`
- frozen Markdown/PDF 路径和 hash（只有用户完成原生导出并要求记录时）

`status: preparing` 表示材料仍在生成或人工检查。`status: ready` 表示本地材料已经由用户
检查并记录。它不证明投递。`applied` 只能来自用户的明确实际提交说明。

## Existing files

修改前完整读取文件。若文件在读取后被人工修改，停止并重新读取；不要以重新生成覆盖。
优先做局部补丁。

## Native PDF export

Obsidian 桌面端负责 PDF 导出。CareerOS 只在用户明确要求后记录：

```yaml
frozen_at: <ISO 8601 with timezone>
frozen_resume_markdown: "[[applications/.../resume-en]]"
frozen_resume_markdown_sha256: <hash>
frozen_resume_pdf: applications/<application-id>/exports/<file>.pdf
frozen_resume_pdf_sha256: <hash>
```

PDF 必须位于当前 Application 的 `exports/`，并由用户检查版式和文本层后再设置
`status: ready`。
