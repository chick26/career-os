# Resume Atelier 排版语法

简历正文用纯 Markdown 写，视觉主题、分页微调和原生 PDF 导出交给 Obsidian 插件 **Resume Atelier**。

## 必填样式类

- **中文简历**：`language: zh`，`cssclasses: [lapis-cv, resume-atelier-note, lapis-cv-zh]`
- **英文简历**：`language: en`，`cssclasses: [lapis-cv, resume-atelier-note]`

文件里若已有用户在插件中调好的 `resume_style`、`resume_density`、`resume_layout`、`resume_sections` 等属性，修改正文时保持不动。

## 正文结构

```markdown
# Alex Morgan

> Product Manager · Hong Kong · alex@example.com

## Work Experience

### Senior Product Manager · Example Tech | Nov 2022 – Present

- **Core Delivery:** Describe a verified outcome with clear scope and impact.

## Skills

- LLM Evaluation
- Product Strategy

## Education

### M.Sc. in Computer Science · Example University | Sep 2018 – Oct 2019
```

- **顶部信息**：`# 姓名` 后紧跟一行 `>` 引用放身份、城市或联系方式（没提供姓名先写 `# 姓名（待补充）`，只写用户给过的信息，别编假邮箱或电话）。
- **栏目与条目**：大栏目用 `##`，具体经历用 `### 职位或项目 · 公司或组织 | 起止日期`（`·` 和 `|` 两侧各留一个半角空格；没有日期就省去 `| 日期`）。
- **正文保持干净**：用标准 `-` 列表，需要手动断页时单独一行写 `---`（上下空一行）。不要插 HTML、行内样式、Obsidian Callout 或导航链接。
- **导出 PDF**：用户在 Obsidian 用 Resume Atelier 打开这份笔记，选好主题（略超一页可用「收紧至一页」），点「导出 PDF」走原生对话框保存并检查分页即可。
