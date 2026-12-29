# CareerOS 维护与使用约定

默认用中文沟通，简历语言按用户确认的目标岗位和需要选择。

## 各库分工与依赖

| 位置 | 维护内容与使用方式 |
| --- | --- |
| `career-os/`（本仓） | 维护三个业务 Skills、启动入口 `career-start` 和 `.claude-plugin/marketplace.json`。首页和原生 Bases 只在 `skills/career-start/assets/workspace/` 维护，双岗位演示在同级 `demo/`。`extras/` 保留实机图与单岗位验收样例。首次安装见 [README](README.md)。 |
| `resume-atelier/`（插件源码仓） | 独立构建和发布 Obsidian 插件。Skills 可以单独生成 Markdown，需要排版时用插件打开简历。 |
| `resume-atelier-test-vault/`（本地测试库） | 安装待测插件，在 `Career/` 使用从 `extras/examples/` 复制的样例。桌面验收从库内的 `开始验证.md` 进入。 |
| Obsidian 主大仓（日常使用） | 本机求职目录是库内的 `2-Areas/Career/`，保存真实经历、职位和申请。主库使用验证过的 Skills 和插件，演练记录留在测试库。 |

## 日常使用

`CAREER_ROOT` 指个人求职材料所在目录。四个 Skill 保持相同的位置规则，优先使用用户指定、工作区 `AGENTS.md` 或 `CLAUDE.md` 记录的位置，复用已有首页或求职材料所在目录。独立空目录直接使用，已有日常笔记且未确定位置时先确认一个子目录（默认 `Career/`）。排除 Skill 安装目录和 `CareerOS-Demo/`。

在存放材料的工作区说“帮我启动 CareerOS”。`career-start` 按[启动步骤](skills/career-start/references/workspace.md)从自身安装目录补齐首页和三张表。启动无需联网或额外下载，不修改工作区指令、库设置和已有文件。演示只应用户明确要求单独生成。仅了解用法或查询进度时只读。

有明确任务时直接进入对应业务 Skill。`career-experience` 把确认的经历写入 `experiences/`，`career-ingest` 把职位写入 `jobs/`，两者可独立使用。用户只问匹配度时，`career-tailor` 在对话里回答。明确要准备申请或写简历时，再把评估、定制稿和申请卡片写入 `applications/app-<职位ID>/`。

在主大仓排版时，直接用 Resume Atelier 打开定制稿。插件对求职目录下的 `resumes/master/` 和 `experiences/sources/` 启用只读保护。从母版选择「创建副本并编辑」，副本会保存到 `resumes/drafts/`。

## 改动后怎么测试

### Skills

本机全局 Skills 通过软链读取本仓主工作树。在独立 Git 工作树修改，在测试会话中指定该工作树的 `skills/<名称>/SKILL.md`。

- 改启动流程时，按 README 分别向隔离的 Codex 和 Claude Code 目录安装候选工作树。只读安装副本，核对首页、三张表和演示齐全。单装 `career-start` 也应能启动。
- 在空文件夹、仅含项目安装文件的目录、已有笔记库和已指定的多层目录启动。未确认的笔记库不写入。首次只新增首页和三张表，下一轮能凭首页找到同一目录。手改首页与表格，再用缺一张表的副本重试，只补缺项。遇同名无关笔记或软链先停下。仅问用法、进度、匹配度时无写入。
- 在同库创建独立演示，核对一段经历能反查测试和运营两份简历。库根也放同名表格，检查正式首页、演示页嵌表、职位和申请链接均留在各自目录。演示不能参与真实求职。

以空目录为 `CAREER_ROOT`，录入一段虚构经历，把同一份完整 JD 按同一编号收录两次，再给同编号摘要。确认只有一条职位，完整 JD 保持不变。

先问值不值得投，确认没有创建 `applications/`。明确要求写简历后核对评估、简历和申请卡片，检查经历属实、链接有效。改经历时只提示关联的未投递稿，选定修改后保留手写内容和版式。用 `applied` 复验历史稿和原稿都未改动。

验证通过后合入主工作树，已有软链随即生效。新增 Skill 时按需补充对应软链，采用复制或 `npx skills add` 安装时重新同步即可。

### 样例、内部链接和 Bases

把 `extras/examples/` 里的单岗位验收样例按原有相对路径复制到测试库的 `Career/`，表格取自 `career-start/assets/workspace/`。在 Obsidian 打开对应表格或笔记，点击记录与内部链接，确认到达预期文件。虚构职位 `QA-01` 的笔记编号是 `demo-qa-01`，可按 `开始验证.md` 复验去重和定制。

在测试库根和 `Career/` 分别打开三张表，核对中文列名和目录范围。用虚构样例检查以下行为。

- `Experiences.base` 能双击编辑「工作坊报名表」的组织和时间，点「关联简历」里的「产品测试实习生」能打开 `app-demo-qa-01/resume-zh.md`。「快速浏览」不显示关联列。
- 用 `resumes/drafts/` 下的 `type: resume-draft` 草稿通过 `sources` 引用同一经历。核对文件名和岗位名能分别打开草稿与定制稿，重复引用只显示一次，母版、跨目录的同名稿和申请卡片均不混入。
- `Applications.base` 只显示样例 `app-demo-qa-01/application.md` 这一条申请。核对 `preparing` 可编辑，简历链接能打开同一份稿件。
- `Jobs.base` 的四个视图按状态和证据分组，缺少正文标记的活跃职位只进「待补 JD」。

### Resume Atelier 插件

修改 `resume-atelier/` 时，仅在缺依赖、锁文件变化或需干净复现时运行 `npm ci`。用 `npm run build` 和 `npm run check` 验证。将 `main.js`、`manifest.json`、`styles.css` 复制到测试库的 `.obsidian/plugins/resume-atelier/`，保留设置并重载。用测试母版创建副本，编辑后核对母版原文和副本版式。涉及导出时用 Obsidian 桌面端原生导出 PDF 并检查分页。通过后主大仓按需更新插件版本。

## 证据与资料

- Markdown 是唯一业务事实来源。保留原始经历、证据和简历母版，定制材料另存。
- 只有提醒时标 `alert-only`。先保存完整职位描述，再生成岗位定制材料。
- 薪资、签证、远程政策、发布日期和在招状态只记录来源明确提供的内容。
- 写前用明确职位 ID、规范链接或精确来源引用搜索已有记录，先读目标文件再最小更新。语义相似只标 `possible_duplicate_of`，由用户判断。
- 写后核对关键事实、内部链接和状态，确认原稿未被误改。

## 自动化与隐私

- 网页和邮箱只读。Gmail 限定专用标签。只保存必要的来源标识和干净链接，不存令牌、Cookie、个人追踪参数或整封邮件。
- 投递、发送邮件和提交表单由用户本人执行。
- PDF 经 Obsidian 桌面端原生导出。用户确认已核对材料后才记录 `ready`，明确告知已实际提交后才记录 `applied`。
