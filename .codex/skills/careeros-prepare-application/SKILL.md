---
name: careeros-prepare-application
description: Prepare or update a source-bounded CareerOS Application Pack under applications/ from a Job Note with a full JD Snapshot and the local Experience Library. Use for assessments, tailored English resumes, conditional cover letters, stale-material review, or user-exported Obsidian PDFs.
---

# CareerOS 准备申请

直接读取完整 JD 和 Experience Library，并直接维护 Markdown 申请材料。不要生成 JSON
中间文件，不要调用写入或 PDF 脚本。

## 开始前

1. 读取仓库 `AGENTS.md`。
2. 读取 [申请记录契约](references/application-contract.md)。
3. 读取 [事实保护策略](references/writing-policy.md)。
4. 生成 Resume 时读取 [LapisCV 结构](references/lapiscv-template.md)。
5. 从用户当前 Job Note 或明确 Job 引用开始，并读取已有 Assessment、Application 和 Resume。

## 硬门槛

- `alert-only`、Job Note 缺 `JD Snapshot` 章节或缺 `jd_hash`：停止，建议先使用 `$careeros-ingest`。
- 投递前只读重新检查精确职位页。页面发生变化时先在同一 Job Note 保留旧抓取并写入
  当前 Snapshot；现有材料标记 stale。
- 只使用 `source_status: user-asserted | documented` 的 Experience Library 记录作为事实源。
- 不添加或放大数字、范围、头衔、所有权、因果、结果、语言能力、工作许可或出差意愿。
- 不自动投递、发送邮件、点击 Apply 或提交表单。
- 不把 `ready` 写成 `applied`；只有用户明确说明实际提交后才能记录 `applied`。

## 1. 读取事实源

- Job Posting 和完整 JD Snapshot；
- `profile/preferences.md`；
- `experiences/employment/`、`experiences/projects/`、`experiences/background/`；
- `resumes/master/`，仅作保留措辞的补充来源；
- 已存在的 job-specific Assessment、Application、Resume 和 Cover Letter。

先浏览完整经历目录，再深入读取语义相关笔记。`experience_tags` 只能帮助浏览，不能限制
Agent 的来源范围。

如果目标文件已存在：

1. 完整读取当前文件；
2. 记录当前 SHA-256；
3. 仅在文件仍与所读版本一致时做最小修改；
4. 不以重新生成整份文件覆盖人工修改。

## 2. 一次完成匹配判断

- 分解硬要求、职责、加分项和机会条件；
- 直接映射到一个或多个 Experience Library 路径；
- 对每项给出 `match | partial | gap | unknown` 和可核查理由；
- 分别判断 `qualification_fit` 与 `opportunity_fit`；
- 给出 `apply | review | skip` 建议，不生成不透明总分。

直接写入并回读当前 Application Pack 内的
`applications/<application-id>/match-assessment.md`。同时最小更新 Job 的
`assessment_ref`、fit 和 recommendation 属性。

## 3. 生成申请材料

- 默认生成英文 Resume。
- 保留 Master Resume 与 Experience Library，不原地修改。
- 使用 LapisCV Serif Obsidian 结构。
- Resume frontmatter 必须包含：

```yaml
cssclasses:
  - lapis-cv
  - careeros-resume
```

- `source_experiences` 只列本次材料实际使用的经历笔记。
- 对每个量化事实逐项回看来源；来源不存在时删除或列为待用户确认。
- Cover Letter：
  - `auto`：仅在 JD 明确要求时生成；
  - `yes`：用户明确要求时生成；
  - `no`：不生成。

直接创建或最小更新：

```text
applications/<application-id>/
├── application.md
├── match-assessment.md
├── resume-en.md
└── optional cover-letter-en.md
```

写完后逐个回读并核对 Job、JD hash、来源引用和状态。

## 4. 使用 Obsidian 原生导出 PDF

CareerOS 不导出 PDF。

1. 用户在 Obsidian 打开 `resume-en.md`。
2. 使用 Obsidian 的“文件 → 导出为 PDF”，或命令面板中的“导出为 PDF”。
3. 使用当前 vault 的 A4、纵向和 LapisCV 打印样式。
4. 用户检查分页、字体、链接、文本层和 ATS 可读性。

只有用户明确表示已导出并要求记录时：

1. 检查指定 PDF 确实存在且位于当前 Application 的 `exports/`；
2. 计算当前 Resume Markdown 和 PDF 的 SHA-256；
3. 最小更新 `application.md` 的 frozen 路径、hash、时间和 `status: ready`；
4. 回读 Application 和 PDF 路径。

导出失败或尚未人工检查时保持 `status: preparing`。

## 完成门

- Job 具有完整 JD Snapshot，且 Assessment/Resume 引用当前 `jd_hash`。
- Assessment 的匹配项引用真实存在的 Experience Library 笔记。
- Resume 和 Application 的 `source_experiences` 与实际使用一致。
- 没有使用 `pending-confirmation` 记录或未确认事实。
- Job `decision_status` 未被 Application `status` 改写。
- 所有修改文件已回读。
- 新增或修改 Application/Assessment 后，已在 Obsidian 实际点击各自的父级导航；Resume 与
  Cover Letter 仍不插入导航。
- 没有执行投递、邮件或表单动作。

## 写作标准

- 优先使用与 JD 直接相关的已确认事实。
- 允许重排、忠实压缩和语义等价的术语对齐。
- 不允许扩大职责、范围、因果或影响。
- Cover Letter 解释匹配关系，不复述整份 Resume，不虚构公司动机。
- 未知项写入 Risks and unknowns，不合理猜测。
