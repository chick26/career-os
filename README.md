# CareerOS

用三个 Skills 整理求职材料：记下自己做过的事，收藏职位，对照职位描述（JD）准备申请。把它们装进常用的 AI 助手，在一个空文件夹或现有 Obsidian 笔记库的 `Career/` 子目录里工作即可。个人材料存在你选择的目录。需要排版时，再使用独立插件 Resume Atelier。

## 两步上手

**1. 安装三个 Skills。** 下载本套件，把 `skills/` 下的三个 `career-*` 文件夹连同里面的文件一起装进助手。以 macOS 或 Linux 上的 Codex 为例，在解压后的套件目录运行下面一组命令。

全局安装，在任意项目都能用：

```sh
mkdir -p ~/.agents/skills
cp -R skills/career-* ~/.agents/skills/
```

只在一个项目使用时，把下例路径换成你的工作目录：

```sh
project="/path/to/your/project"
mkdir -p "$project/.agents/skills"
cp -R skills/career-* "$project/.agents/skills/"
```

Antigravity 和 Cursor 也支持项目内的 `.agents/skills/`。Claude Code 使用 `~/.claude/skills/` 或项目内的 `.claude/skills/`。在助手里打开存放个人材料的目录，告诉它“求职材料都放这里”或“放在当前笔记库的 Career/”。也可以把这个选择记进项目的 AGENTS.md。[Codex](https://developers.openai.com/codex/skills/) · [Claude Code](https://code.claude.com/docs/en/skills) · [Antigravity](https://antigravity.google/docs/skills) · [Cursor](https://cursor.com/docs/context/skills)

**2. 想排版时再安装 Resume Atelier。** 在 Obsidian 桌面端的「设置 → 第三方插件」安装并启用它。打开简历草稿，选择主题、检查分页，再用 Obsidian 原生对话框导出 PDF。[Resume Atelier 社区插件](https://community.obsidian.md/plugins/resume-atelier)

## 从手上已有的材料开始

| 你手上有什么 | 可以直接这样说 |
| --- | --- |
| 一段课程项目或实习经历 | “我给学院活动做过报名工具，负责表单和测试。帮我把自己做的部分记下来。” `career-experience` 会询问缺少的细节，整理成一篇经历。 |
| 一份旧简历 | “保留这份原稿，列出可以拆成哪些经历。我们先整理最近的一段。” `career-experience` 会保留来源，方便以后核对。 |
| 一个职位链接或一段 JD | “帮我收下这个岗位，完整描述贴在下面。” `career-ingest` 保存职位。有完整 JD 和个人经历后，再说“哪些要求我符合？帮我准备一份中文简历草稿”，交给 `career-tailor`。 |

## 你的材料放在哪里

下面是使用一段时间后的样子。第一次只会创建用到的目录。在已有笔记库里，这四项都可以放进同一个 `Career/`。经历笔记的名字由你决定，职位和申请目录由助手创建。

```text
experiences/                 自己做过的事，如 校园活动报名工具.md
  sources/                   旧简历、证明材料等原稿
  preferences.md             提到目标岗位、地区等偏好时创建
jobs/                        一份职位一篇笔记，附已取得的 JD
  archive/                   已归档职位和收录简报
applications/app-<职位ID>/   该职位的匹配判断、定制简历与申请记录
resumes/                     通用母版放 master/，试排副本放 drafts/
```

## 可选增强

- 想筛选职位或申请时，把两个 `.base` 文件复制到求职目录，在 Obsidian 启用内置的「数据库（Bases）」并打开。两个表可独立使用。[原生表格](extras/obsidian/)
- 想先看成品，可以阅读同一个虚构校园项目的经历、职位、匹配判断和简历。[四份合成示例](extras/examples/)
- 想让助手编排个人看板或调整 CSS，可以另装 Obsidian 官方 Skills（原 `kepano/obsidian-skills`）。主题与样式由你选择。[Obsidian Skills](https://github.com/obsidianmd/obsidian-skills)

## 开发与测试

CareerOS 在这个 Git 仓库维护三个 Skills、原生表格和合成示例。Resume Atelier 的插件源码、构建和发布在独立仓库维护。[Resume Atelier 源码](https://github.com/chick26/resume-atelier)

如果全局 Skills 通过软链指向本仓的主工作树，可在独立 Git 工作树开发，并让测试会话按候选工作树中的 SKILL.md 执行。验证通过后再合入主工作树，日常使用便能读到新版本。

改动 Skills 时，在空目录用合成经历和职位描述走一次收录、去重和定制流程。涉及 Obsidian 的链接、表格或排版时，再到专用测试库验证；插件改动也先装到测试库。日常求职在自己的主库进行，那里保存真实经历、正式母版和申请记录。
