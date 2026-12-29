# CareerOS

给 Codex 和 Claude Code 用的一套求职 Skills：把个人经历存成本地 Markdown，按不同 JD 判断值不值得投、写定制简历。不编造数据，不覆盖原稿和已投递版本。

[![左侧在 Obsidian 里从「工作坊报名表」反查两份简历，右侧用 Resume Atelier 预览测试岗和运营岗的不同写法](extras/careeros-demo.png)](extras/careeros-demo.png)

同一段「工作坊报名表」经历，投测试岗先写异常复现，投运营岗先写跨岗位交接。右侧是可选插件 [Resume Atelier](https://community.obsidian.md/plugins/resume-atelier) 的排版预览（点击查看大图）。

## 安装

装一次就行，首页、三张 Obsidian 表格和演示文件都随 Skill 一起带走，启动时不需要额外下载。

Codex：

```sh
npx skills add chick26/career-os --skill '*' --agent codex -g -y
```

Claude Code：

```sh
npx skills add chick26/career-os --skill '*' --agent claude-code -g -y
```

装完新开一个对话即可生效。

## 怎么用

用助手打开一个空文件夹，或者你平时用 Obsidian 的笔记库，说一句：

> 帮我启动 CareerOS。

空目录会直接生成首页 `CareerOS.md` 和三张表；已有笔记库会先确认放进 `Career/` 子目录，不弄乱根目录。重复启动只补缺项，保留你的修改。

如果只想先看图里的效果，不用先初始化正式目录，直接说：

> 帮我创建一份 CareerOS 演示，看看同一段经历投两个岗位怎么写。

这会建一个独立的 `CareerOS-Demo/`（日常求职会自动跳过），打开里面的「00 从这里开始」就能点开对比两份简历。

开始用自己的材料时，把旧简历（或直接口述一段做过的事）和完整 JD 发给助手就行：

- **还在犹豫**：问「这个岗位值得投吗？哪些要求能用我做过的事证明，哪些还缺证据？」。只问匹配度时，助手只在对话里回答，不建文件。
- **确定要投**：说「保留原稿，先整理相关经历，记下这个职位，帮我写一份中文简历草稿」。这时再生成匹配判断、定制简历和申请卡片。
- **后来改了经历**：问「我更新了这段经历，哪些还没投的简历需要跟着改？」。助手只列出未投草稿的差异，等你选好再局部修改，保留手改措辞和排版，已投递版本不动。

## 搭配 Obsidian（可选）

纯文本编辑器也能跑完整个流程。如果你平时用 Obsidian，打开同一个文件夹并启用内置核心插件「数据库 / Bases」，点开 `CareerOS.md` 就能用三张表：

- **经历**（`Experiences.base`）：双击改组织和时间，点标题编辑正文。「关联简历」列能打开引用这段经历的通用草稿和岗位定制稿，分别显示文件名和岗位名。记录多时可切「快速浏览」。
- **职位**（`Jobs.base`）：按待处理、候选、待补 JD、已归档分组。只有几行提醒的职位会等你补全正文再定制简历。
- **申请**（`Applications.base`）：修改投递进度，直接点开对应的定制简历。

已有通用草稿时，可以说「只把这份草稿和用到的经历关联起来，保留正文和母版」。只要 `resumes/drafts/` 下的 `type: resume-draft` 草稿用 `sources` 链接经历，就能从经历表找到它，无需创建职位或申请。

需要图中右侧的排版预览和 PDF 导出时，在社区插件安装 [Resume Atelier](https://community.obsidian.md/plugins/resume-atelier)：打开定制稿选主题、检查分页（略超一页可用「收紧至一页」），再用 Obsidian 原生对话框导出 PDF。

<details>
<summary>更多安装方式、手动复制与排查</summary>

- **命令行选项**：两个助手都装可写 `--agent codex claude-code`；只装当前项目去掉 `-g`；希望逐项确认去掉 `-y`。其他支持 Agent Skills 的助手运行 `npx skills add chick26/career-os --skill '*' -g` 按提示选择。
- **Claude Code 插件安装**：

  ```text
  /plugin marketplace add chick26/career-os
  /plugin install career-os@career-os
  ```

- **无 Node.js 手动安装**（macOS / Linux，下载本仓后在根目录执行，须保留各 Skill 内的 `references/` 和 `assets/`）：

  Codex：

  ```sh
  mkdir -p "$HOME/.agents/skills" && cp -Rn skills/career-* "$HOME/.agents/skills/"
  ```

  Claude Code：

  ```sh
  mkdir -p "$HOME/.claude/skills" && cp -Rn skills/career-* "$HOME/.claude/skills/"
  ```

  以上命令会跳过已有文件；手动升级前请先备份自改内容，再替换为新版完整目录，装完重开对话。
- **升级**：`npx` 安装的用户重跑安装命令、新开对话再说“帮我启动 CareerOS”即可。已有工作区的首页、表格和笔记都会保留。
- **指定多层目录**：直接说“在 `2-Areas/Career/` 启动 CareerOS”，后续会自动复用首页所在目录。
- **没触发时**：Codex 可说 `$career-start 帮我启动 CareerOS`；Claude Code 可说“请使用 career-start 在这里启动 CareerOS”。

</details>

<details>
<summary>四个 Skill 与目录结构</summary>

| Skill | 作用 |
| --- | --- |
| `career-start` | 初始化或补齐首页和三张表、生成演示、查看进度（可单装） |
| `career-experience` | 把口述、项目和旧简历整理成经历笔记与偏好 |
| `career-ingest` | 收录职位链接或粘贴的 JD，查重并保存完整原文 |
| `career-tailor` | 评估匹配度、写中英文定制简历、按经历改动复核未投稿、跟进申请 |

有明确任务直接说就行，不用每次启动；业务 Skill 可单独使用、按需建目录。读取 Gmail 仅在当前助手本身连了邮箱且由你明确要求时执行。

```text
CareerOS.md                  工作区首页
Experiences.base             经历与关联简历
Jobs.base                    职位
Applications.base            申请记录
experiences/                 经历笔记、原稿 sources/、偏好 preferences.md
jobs/                        职位与完整 JD，归档放 archive/
applications/app-<职位ID>/   匹配判断、定制简历、申请卡片、exports/
resumes/                     母版放 master/，试排副本放 drafts/
```

</details>

## 开发与测试

本仓维护 Skills、Claude 插件清单、[启动模板](skills/career-start/assets/workspace/)和虚构样例，验证方法见 [AGENTS.md](AGENTS.md)。排版插件在 [resume-atelier](https://github.com/chick26/resume-atelier) 独立维护。
