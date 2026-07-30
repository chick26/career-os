# CareerOS

CareerOS 是一个以 Obsidian 为工作台、Codex 为语义 Agent 的本地求职系统。它把职位、
经历和申请材料保存在人可读的 Markdown/YAML 中，并用一层小型 Python 内核处理
Schema 校验、去重、哈希和原子写入。

它只保留两个业务工作流：

1. **收录职位**：把 Gmail 提醒、公司/地点 Watch 或手动链接变成可追踪的 Job Posting。
2. **准备申请**：基于完整 JD Snapshot 和 Experience Library，生成 Match Assessment、
   英文定制 Resume，以及条件式 Cover Letter。

CareerOS 不自动投递、不发送邮件、不点击 Apply，也不使用 SQLite 维护隐藏的第二份状态。

## 五分钟开始

前置条件：macOS、Python 3.11+、[`uv`](https://docs.astral.sh/uv/)、Obsidian 和
Codex CLI。

```bash
git clone https://github.com/chick26/career-os.git
cd career-os
uv sync
uv run careeros init
uv run careeros validate
```

然后把仓库目录作为 Obsidian Vault 打开。`careeros init` 只创建缺失的私有数据目录和
三个起始笔记，重复运行不会覆盖已有内容。

完整安装、四个 Obsidian 社区插件和首次收录流程见
[安装与首次使用](./docs/getting-started.md)。

## 依赖边界

Python 运行时只依赖：

- `pydantic`：模型与 JSON Schema 校验；
- `PyYAML`：可靠读写 Obsidian Frontmatter。

Obsidian 工作台使用原生 Bases，并把社区插件收敛为四个：Meta Bind、Shell Commands、
Note Toolbar 与 Templater。Dataview、图表插件、第三方主题和 45 MB 字体包都不是必需项。

## 日常使用

在 Obsidian 打开 [Home.md](./Home.md)：

- 点击“收录职位”输入一个职位链接；
- 点击“选择申请职位”进入可准备职位清单；
- 点击“新增项目经历”创建完整项目笔记；
- 在 Job、Application 和 Experience Base 中维护状态与内容。

准备申请前必须取得完整 JD Snapshot。`alert-only` 只证明收到了一条职位线索，不能生成
最终申请材料。

## 系统边界

```text
Obsidian
  ├─ Home / Native Bases / Templater / CSS
  └─ 人工编辑 Markdown 与状态

Codex Skills
  ├─ careeros-ingest
  └─ careeros-prepare-application

Shared deterministic kernel
  └─ src/careeros + schemas
```

两个 Skill 负责语义工作；共享 Python 内核负责 URL 清洗、ID、去重、Schema 校验、
原子写入、哈希、stale 检测和文件冻结。模型输出必须先通过 [schemas](./schemas) 中的
契约，再由 CLI 写入 Markdown。

## CLI

```bash
uv run careeros init
uv run careeros validate
uv run careeros export-schemas
uv run careeros write-job --input candidate.json
uv run careeros write-assessment --input assessment.json
uv run careeros write-application-pack --input pack.json
uv run careeros freeze-application --input freeze.json
```

## 隐私与公开仓库

`.gitignore` 默认排除 `profile/`、`experiences/`、`jobs/`、`applications/` 等个人业务
数据，以及 Gmail token、运行日志、PDF 和 Obsidian 本机状态。公开仓库只发布 starter
代码、契约、模板和配置；如需备份个人资料，请使用私有且加密的存储，不要直接放宽
公开仓库的忽略规则。

## 关键文档

- [安装与首次使用](./docs/getting-started.md)
- [领域语言](./CONTEXT.md)
- [Gmail / Chrome 收录运行手册](./automations/gmail-job-ingestion.md)
- [Scheduled Task 启用门](./automations/gmail-weekly-task.md)

当前实现为 macOS-first：Obsidian 的 Shell Commands wrapper 使用 `zsh` 和 `open`。
Python 内核可在其他平台运行，但 UI 自动化脚本需要适配。
