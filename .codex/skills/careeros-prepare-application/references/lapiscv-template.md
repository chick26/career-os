# LapisCV Obsidian contract

CareerOS 使用基于
[BingyanStudio/LapisCV](https://github.com/BingyanStudio/LapisCV) Serif
的作用域 Obsidian 样式。公开 starter 使用系统字体，不要求下载外置字体包。
生成 `resume_markdown` 时保留以下结构：

```markdown
# Candidate Name

> <span class="icon">☎</span> `phone` <span>&emsp;</span> <span class="icon">✉</span> `email`

## Relevant Experience

<div alt="entry-title">
    <h3>Role | Company</h3>
    <p>Nov 2022 – Present</p>
</div>

- Evidence-backed achievement.

## Selected Projects

<div alt="entry-title">
    <h3>Project name</h3>
    <p>Optional date</p>
</div>
```

约束：

- 联系方式只使用系统字体可显示的 `☎` 与 `✉`；章节标题使用普通文本，避免私用区
  icon 字体造成方框字符。
- 每个有日期的职位、项目或教育条目都用 `entry-title`，日期放右侧 `<p>`。
- 事实性成就仍使用 Markdown 项目符号，并逐项回看 `source_experiences` 中的来源内容。
- 不在正文中插入 YAML；写入脚本统一生成 `lapis-cv` 和
  `careeros-resume` classes。
- 不复制上游示例人物、头像、链接或占位内容。
