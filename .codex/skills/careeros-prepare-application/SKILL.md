---
name: careeros-prepare-application
description: Prepare a source-bounded Match Assessment, English tailored resume, conditional cover letter, and Application Note from CareerOS narrative Experience Library records. Use when the user asks to assess a saved job, tailor a resume, write a cover letter, or prepare an application pack.
---

# CareerOS 准备申请

## 目标

从一个已有完整 JD 的 Job Posting 生成可回溯申请包。直接阅读完整 Experience
Library 笔记，在一次语义分析中完成“JD 要求 → 相关经历 → Resume”组合。不要先给
JD 和经历分别打标签，不要生成不透明总分或逐句 Claim Audit。

## 硬门槛

1. 从用户当前 Job Note 或明确 Job 引用开始。
2. 若 `evidence_level: alert-only`、缺 `jd_snapshot` 或缺 `jd_hash`，立即停止并建议先调用 `$careeros-ingest`。
3. 投递前只读重新验证精确职位页。JD 有变化时先更新 Snapshot；旧 Assessment 与 Resume 必须 stale。
4. 只把 `experiences/` 中 `source_status: user-asserted | documented` 的记录作为事实源。不要使用“来源与待确认”中的未确认陈述。
5. 不添加、放大或推断数字、范围、头衔、人员规模、预算、所有权、因果、结果、语言能力、工作许可或出差意愿。
6. 不自动投递、发送邮件、点击 Apply 或提交表单。

## 流程

### 1. 读取事实源

- Job Posting 与其完整 JD Snapshot。
- `profile/preferences.md`。
- `experiences/employment/`、`experiences/projects/` 和 `experiences/background/`。
- `resumes/master/` 只作为保留原始措辞的补充来源，不原地修改。
- 已存在的 job-specific resume。若存在，先记录 SHA-256，只提出最小文本补丁。

先浏览完整经历目录，再深入读取语义相关笔记。`experience_tags` 只作人工浏览提示，
不得限制 Agent 只读取标签命中的经历。

### 2. 一次完成匹配判断

在同一次分析中：

- 分解硬要求、职责、加分项和机会条件。
- 直接映射到一个或多个 Experience Library 笔记路径。
- 对每项给 `match | partial | gap | unknown` 和可核查理由。
- 分别判断 `qualification_fit` 与 `opportunity_fit`，再给 `apply | review | skip`。

按 `references/application-contract.md` 写 Assessment JSON，通过 Schema 后执行：

```bash
uv run careeros write-assessment --input runtime/<run-id>/assessment.json
```

回读 `match-assessment.md`，确认 `jd_hash`、`experience_revision` 与 Job 当前值一致。

### 3. 生成申请材料

- 默认生成英文 resume。
- 保留 Master Resume 与 Experience Library 原文，不原地修改。
- 香港申请默认英文；中文措辞另行生成，但共享 Experience Library。
- Resume 正文必须使用 `references/lapiscv-template.md` 中的 LapisCV Serif
  Obsidian 结构：可移植的联系人符号、普通文本二级标题，以及用
  `<div alt="entry-title">` 将职位/项目名称与日期并排。不要退化成只有普通
  Markdown 标题的简历。
- 保留 `cssclasses: [lapis-cv, careeros-resume]`；该 frontmatter 由写入脚本生成，
  不要把它写进 `resume_markdown`。
- Cover Letter：
  - `auto`：仅当 JD 明确要求时生成；
  - `yes`：用户明确要求时生成；
  - `no`：不生成。
- 在 `source_experiences` 中列出本次 Resume 实际使用的 Experience Library 笔记。
- 对每个量化事实逐项回看来源笔记；来源中没有的数字必须删除或列为待用户确认。
- 已存在 resume 时，提供读前 SHA-256；脚本只在哈希未变化时允许最小更新。

按 Schema 写 ApplicationPack JSON并执行：

```bash
uv run careeros write-application-pack --input runtime/<run-id>/application-pack.json
```

### 4. 验证

- 回读 Application、Resume、可选 Cover Letter 和 Match Assessment。
- 确认 Application 与 Resume 的 `source_experiences` 都能打开且与实际使用一致。
- 执行 `uv run careeros validate`。
- 确认 Job `decision_status` 未被 Application `status` 改写。
- 用户手动在 Obsidian 导出 PDF。视觉和 ATS 文本层检查通过后，用
  `schemas/freeze-application.schema.json` 生成输入并执行：

```bash
uv run careeros freeze-application --input runtime/<run-id>/freeze-application.json
```

- 该命令把最终 Markdown/PDF 路径及 SHA-256 写回 Application，并将状态设为
  `ready`。它不会写入 `applied`，Skill 也不得伪称已提交。

## 写作标准

- Resume 优先对应 JD 的直接证据，使用清楚、具体、ATS 可读的措辞。
- 允许重排和压缩已确认事实；不允许美化成更高范围、更强因果或未经证明的影响。
- Cover Letter 必须解释为何该岗位与现有经历相符，不复述整份简历，不虚构公司动机。
- 未知项明确写入 Risks and unknowns，不用合理猜测填空。

## 参考

- JSON 契约与轻量来源引用：`references/application-contract.md`
- Resume 与 Cover Letter 事实保护：`references/writing-policy.md`
- LapisCV Serif Obsidian 正文结构：`references/lapiscv-template.md`
