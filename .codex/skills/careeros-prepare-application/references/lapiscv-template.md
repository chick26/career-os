# LapisCV Obsidian contract

CareerOS 使用
[BingyanStudio/LapisCV v2.0.1](https://github.com/BingyanStudio/LapisCV/releases/tag/v2.0.1)
Serif Obsidian 样式。可选的官方字体资产可单独放入
`.obsidian/snippets/lapiscv-fonts-v2.0.1.css`，不随公开仓库分发；版式规则由
`.obsidian/snippets/careeros-lapis-cv.css` 限定到 `lapis-cv` class，避免影响 CareerOS
其他笔记。该变体以 Source Han Serif 显示姓名和标题，以 Source Han Sans 显示正文，
链接使用 JetBrains Mono；不要改用 Classic。直接生成 Resume Markdown 时保留以下结构：

```markdown
# CANDIDATE NAME

> <span class="icon">&#xe60f;</span> `phone` <span>&emsp;</span> <span class="icon">&#xe7ca;</span> `email`

## <span>&#xe618;</span> Relevant Experience

<div alt="entry-title">
    <h3>Role | Company</h3>
    <p>Nov 2022 – Present</p>
</div>

- Evidence-backed achievement.

## <span>&#xe635;</span> Selected Projects

<div alt="entry-title">
    <h3>Project name</h3>
    <p>Optional date</p>
</div>
```

约束：

- 使用 `&#xe60f;` 电话、`&#xe7ca;` 邮箱、`&#xe618;` 工作经历、
  `&#xe635;` 项目、`&#xe80c;` 教育、`&#xecfa;` 技能/证书。
- 每个有日期的职位、项目或教育条目都用 `entry-title`，日期放右侧 `<p>`。
- 事实性成就仍使用 Markdown 项目符号，并逐项回看 `source_experiences` 中的来源内容。
- Frontmatter 由 Agent 直接写入，必须包含 `lapis-cv` 和 `careeros-resume` classes。
- 不在简历纸面内嵌导航或页面工具条；使用 Obsidian 文件菜单或命令面板导出。
- 不复制上游示例人物、头像、链接或占位内容。
- PDF 使用 Obsidian 原生命令 `workspace:export-pdf`；不要建立 CareerOS 导出脚本。
- PDF 设置使用 A4、Portrait、100% 和 LapisCV 官方 `margin: "1"`；不要用脚本重新排版。
