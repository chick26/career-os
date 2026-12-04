# Resume Atelier 排版语法参考

简历正文用纯 Markdown 写，视觉排版、纸张分页和原生 PDF 导出全部交给 Obsidian 插件 **Resume Atelier**。

## 1. Frontmatter 必填样式类

- **英文简历**：
  ```yaml
  language: en
  cssclasses:
    - lapis-cv
    - resume-atelier-note
  ```
- **中文简历**：
  ```yaml
  language: zh
  cssclasses:
    - lapis-cv
    - resume-atelier-note
    - lapis-cv-zh
  ```

如果文件里已经有用户在 Resume Atelier 调好的 `resume_style`、`resume_density`、`resume_layout`、`resume_sections` 等属性，修改内容时原样保留。

## 2. 正文结构约定

```markdown
# Alex Morgan

> Product Manager · Hong Kong · alex@example.com · +852 5555 0100

## Work Experience

### Senior Product Manager · Example Tech | Nov 2022 – Present

- **Core Delivery:** Describe a verified outcome with clear scope and impact.

## Projects

### AI Workflow Platform · Example Tech | 2024 – 2025

- **Architecture:** Summarize relevant hands-on delivery and verified results.

## Skills

- LLM Evaluation
- Product Strategy
- SQL & Python

## Education

### M.Sc. in Computer Science · Example University | Sep 2018 – Oct 2019
```

- **姓名与联系方式**：顶部 `# 姓名`，紧跟一行 `>` 引用放身份、城市和联系方式（只放用户提供过的信息）。
- **大栏目**：统一用二级标题 `##`（Resume Atelier 支持直接拖拽重排、隐藏栏目或把列表显示为技能标签）。
- **经历条目**：统一用三级标题 `### 职位或项目 · 公司或组织 | 起止日期`。**`·` 和 `|` 两侧都要留一个半角空格**，插件靠这两个分隔符做左右排版；缺日期时省略 `| 日期`。
- **要点列表**：用标准 `-` 列表，可用简短粗体词提炼每条重点。
- **手动分页**：只有在明确需要两页且想控制断页位置时，单独占一行写 `---`（上下空一行）。
- **保持纯净**：不写手写 HTML、行内 CSS、占位空行、Obsidian Callout 或任何返回导航。

## 3. 导出 PDF 提醒

提醒用户在 Obsidian 中用 Resume Atelier 打开该文件：
1. 挑选内置主题（经典衬线、轻时间线、现代无衬线、右对齐日期、黑白简约 ATS 友好）或自己的自定义 CSS 主题；
2. 略微溢出到第二页时，可点顶栏的「收紧至一页」一键微调；
3. 点右上角「导出 PDF」，插件会自动填好纸张、纵向、100% 缩放和无附加边距，确认保存到 `exports/` 后人工检查一遍即可。
