# 写作分寸与申请文件

## 1. 怎么改才像真人写的好简历

- **贴着岗位重排和精简**：把和目标岗位最相关的项目和成果提到前面，不相关的细节删掉；内部叫法换成行业通行说法（比如把 `FT/SFT` 写成 `supervised fine-tuning (SFT)`，测的是总耗时就写 `reduced latency`）。
- **只放面试讲得透的指标**：优先突出用户亲自推动或能讲清细节的成果。不是自己负责的平台自带监控数字（如上游网关缓存命中率、整体可用性）适合留作面试口头补充，不必硬塞进简历招来连环追问。
- **别带内部核对腔**：不要把内部核对备注带进对外简历正文（比如 `separately benchmarked`、在已写明公司名的奖项后多加 `internal award`，或生硬的免责括号说明），用自然得体的简历语言把范围说清即可。
- **筛选证书与杂活**：投递资深或管理岗时，省去过期证书、低含金量培训证和琐碎初级工作，把单页篇幅留给核心产出。
- **Cover Letter**（仅在 JD 要求或用户想要时写）：重点说明“为什么用户的经历刚好能解决这个岗位的问题”，别把简历重写一遍，也别写空洞的套话。

## 2. 申请目录结构

只问匹配度时在对话里回答，不创建申请目录或文件。用户明确要准备申请或写简历时，再保存评估、定制简历和申请卡片。

```text
applications/app-<职位ID>/
├── application.md         # 申请卡片（状态与链接）
├── match-assessment.md    # 匹配判断
├── resume-zh.md           # 或 resume-en.md（纯净排版稿）
├── cover-letter-zh.md     # 可选
└── exports/               # 用户导出的 PDF（可放这里方便整理）
```

### `match-assessment.md`

```yaml
---
type: match-assessment
job: "[[demo-qa-01]]"
recommendation: apply      # apply | review | skip
updated: 2026-12-09
---
```

正文简明写清三块：**结论与建议**、**关键要求对照**（标出哪些稳、哪些偏弱或未知，附上对应经历链接）、**想跟用户确认的 2～3 个问题或风险**。

### `resume-<lang>.md`

```yaml
---
type: tailored-resume
language: zh               # zh | en
job: "[[demo-qa-01]]"
sources:
  - "[[demo-workshop-signup]]"
cssclasses:
  - lapis-cv
  - resume-atelier-note
  - lapis-cv-zh            # 英文简历去掉这一行
---
```

`job` 指向职位笔记，`sources` 逐条指向实际采用的经历笔记。两者都用带引号的 Obsidian `[[内部链接]]`，按真实文件名写，重名时补足路径。写后逐条核对目标，让 `Experiences.base` 能从经历反查到这份简历。

### `application.md`

```yaml
---
type: application
role: 产品测试实习生
company: 纸灯练习社（虚构）
status: preparing          # preparing | ready | applied | interviewing | offer | closed
job: "[[demo-qa-01]]"
resume: "[[app-demo-qa-01/resume-zh]]"
---
```

用户确认已实际投递后，将 `status` 改为 `applied` 并补上 `applied_at: YYYY-MM-DD`。

## 按引用复核简历

1. 在 `applications/` 下查 `type: tailored-resume` 的 `sources`、旧字段 `source_experiences` 和正文链接。核对链接实际指向的经历路径，避免混入同名笔记。同一份简历引用多次只列一次。
2. 读每份稿件同目录的 `application.md`，只列 `status` 为 `preparing` 或 `ready` 的简历。对照经历和现稿，逐份说明岗位、文件和差异。已一致的说明无需改动。缺卡片或状态不明时不推定为未投，`applied` 及后续状态的历史稿只读留档。
3. 等用户选定稿件，动笔前再核对状态。只改选中的差异，不重建评估或卡片。保留用户手改措辞和 `resume_style`、`resume_density`、`resume_layout`、`resume_sections`、`resume_paper` 等全部版式属性。
