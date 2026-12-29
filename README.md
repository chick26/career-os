# CareerOS

一套装进 AI 助手的求职 Skills：整理经历、收藏职位、对照 JD 改简历。所有记录都是本地 Markdown，不绑定特定笔记软件。

## 安装

推荐用命令行直接装，不用 clone 整个仓库：

```sh
# 跨助手全局安装（支持 Codex / Claude Code / Cursor / Antigravity / Windsurf 等）
npx skills add chick26/career-os --all -g
```

如果你用 Claude Code，也可以通过插件安装：

```sh
/plugin marketplace add chick26/career-os
/plugin install career-os@career-os
```

<details>
<summary>手动复制、单项目安装或从老版本升级</summary>

没有 Node.js 时，下载本仓后把 `skills/career-*` 复制到助手的 Skills 目录即可：

```sh
# 全局（Codex / Antigravity / Cursor）
mkdir -p ~/.agents/skills
cp -R skills/career-* ~/.agents/skills/

# 单项目
project="/path/to/your/project"
mkdir -p "$project/.agents/skills"
cp -R skills/career-* "$project/.agents/skills/"
```

- Claude Code 手动路径：`~/.claude/skills/` 或 `<项目>/.claude/skills/`；Codex 旧路径：`~/.codex/skills/`。
- 老版本升级：重跑一次 `npx skills add chick26/career-os --all -g` 或重新复制即可；此前用软链逐个挂接的，按需补一条 `career-start` 软链就行（不补也不影响原有三个 Skill）。

</details>

装完如果助手开着，新开一个对话即可生效。

## 怎么开始

装好后，**用 AI 助手打开你平时记笔记的文件夹，或新建一个空文件夹**（不用在 CareerOS 源码仓里写个人资料）。如果目录里已有日常笔记，助手写入前会先确认，把求职资料统一放进一个子目录（默认 `Career/`），不会散在根目录。

不知道从哪句开始，直接发：

> 我刚装好 CareerOS，带我开始。

手头已经有材料，也可以直接说：

- **有段经历，还没简历**：“我给学院活动做过报名工具，负责表单和测试，帮我记下来。”
- **有份旧简历**：“别改这份原稿，列一下能拆成哪几段经历，我们先整理最近一段。”
- **有职位链接或 JD**：“帮我收下这个岗位，描述贴在下面。”
- **还在考虑**时可以问“这个岗位值得投吗？”助手会在对话里说明匹配点和缺口，等你决定准备申请再建稿。
- **有经历也有 JD，准备投**：“对照这个职位看看匹配度，帮我出一份中文简历草稿。”

> Obsidian 排版、表格视图和 Gmail 同步都是按需使用的，现在不配也能跑完整个流程。能否读 Gmail 看当前助手会话本身有没有连邮箱工具；连不上时，直接把链接或 JD 贴进对话就行。

<details>
<summary>发了“带我开始”但助手没按 CareerOS 规则来？</summary>

- Codex 可直接点名：`$career-start 带我开始`。
- 其他助手可以说：`请先读名为 career-start 的 Skill，带我开始使用 CareerOS`。
- 如果提示找不到，检查安装目录里放的是不是 `career-*` 子文件夹本身（里面直接有 `SKILL.md`），而不是多套了一层 `skills/`，放好后重开一个对话。

</details>

## 这 4 个 Skill 都需要装吗？

新手直接 `--all` 全装最省事；熟悉后也可以按需单装（`npx skills add chick26/career-os --skill <名称> -g`）：

| Skill | 说明 | 能否单独用 |
| --- | --- | --- |
| `career-experience` | 把口述、项目、旧简历整理成经历库和求职偏好 | 可以，单独攒经历素材 |
| `career-ingest` | 收职位链接或贴过来的 JD，去重并保存完整描述 | 可以，单独管职位库 |
| `career-tailor` | 对照 JD 和经历库做匹配判断、改中英文简历 | 配合已有经历和完整 JD 使用 |
| `career-start`（可选） | 刚装好不知道怎么开口，或隔一阵回来想接着做时用 | 可选，熟悉后不装也不影响上面三个 |

## 排版与导出 PDF（可选）

简历用标准 Markdown 写，需要调版式或导出 PDF 时，在 Obsidian 社区插件安装 [Resume Atelier](https://community.obsidian.md/plugins/resume-atelier)：选主题、检查分页（略超一页可用「收紧至一页」），再用 Obsidian 原生对话框导出 PDF。

## 文件夹长什么样

只在用到时才建对应目录，在现有笔记库里会整体放在 `Career/`（或你指定的路径）下：

```text
experiences/                 经历笔记（旧简历等原稿放 sources/，偏好放 preferences.md）
jobs/                        职位笔记与完整 JD（归档和周报放 archive/）
applications/app-<职位ID>/   该岗位的匹配判断、定制简历、申请卡片和 exports/
resumes/                     通用母版放 master/，试排副本放 drafts/
```

## 其他可选配件

- 使用 **Obsidian 原生表格**时，开启内置「数据库（Bases）」，把 [extras/obsidian/](extras/obsidian/) 里的三个 `.base` 直接复制到求职目录，与 `experiences/`、`jobs/`、`applications/` 同级。库根、`Career/` 和 `2-Areas/Career/` 都可以。
  - [Experiences.base](extras/obsidian/Experiences.base) 里可以双击修改组织和时间，点经历名编辑正文，点「关联简历」里的岗位名打开对应简历。大库可切到「快速浏览」隐藏关联列。
  - [Jobs.base](extras/obsidian/Jobs.base) 可查看待处理、候选、待补 JD 和已归档的职位。
  - [Applications.base](extras/obsidian/Applications.base) 可直接修改申请状态、打开定制简历。

  手动改完经历后，可以问助手“哪些还没投的简历需要跟着改？”助手会先列出差异，等你选定后再改稿。

- **合成示例**：想先看产出长什么样，可以直接翻 [extras/examples/](extras/examples/)。
- **自定义 Obsidian 看板或 CSS**：主题和样式完全交给个人，如果想让助手帮你搭看板或调 CSS，可另装官方 [Obsidian Skills](https://github.com/obsidianmd/obsidian-skills)。

## 开发与测试

本仓维护 Skills、Claude 插件市场清单、原生表格和示例；排版插件在独立仓库 [resume-atelier](https://github.com/chick26/resume-atelier) 维护。改动 Skills 时先在独立 Git 工作树和空目录里走一遍经历录入、职位去重和定制简历，确认没问题再合入主工作树。
