# 经历笔记与偏好格式参考

保持轻量、易读。核心字段给 Agent 和可选视图（如 Obsidian Bases）用，正文写给人看。

## 1. 经历笔记

默认位置：`<CAREER_ROOT>/experiences/<好懂的文件名>.md`（若用户已有 `employment/`、`projects/`、`background/` 子目录，顺从现有目录即可）。

### Frontmatter（保持精简）

```yaml
---
type: experience
kind: project          # project | role | background
title: 校园活动报名工具
organization: 某某大学学生会   # 没有就省略
period: 2025-03 – 2025-06     # 不确定就省略，不要乱填
status: confirmed      # confirmed（用户已确认） | draft（草稿/待核实）
sources:
  - "[[Career/experiences/sources/旧简历]]"  # 按实际 Vault 相对路径；纯口述可省略
---
```

> 读取旧库时，同样兼容历史字段 `type: project-experience | employment-record | background-profile` 与 `source_status: user-asserted | documented | pending-confirmation`，不必为了统一字段去重写老笔记。

### 正文按需组合（只写有内容的段落）

```markdown
# 校园活动报名工具

## 背景与目标
用一两句话说明为什么做这件事、当时面对什么问题。

## 我的角色与行动
- 写清本人主导、独立完成还是协作，以及具体做了什么。

## 成果与数据
- 只写用户明确确认的产出、规模或结果，并标清归属（个人产出还是团队/平台整体）。

## 面试备查（可选）
- 适合口头补充、但不必主动塞进简历的细节（如过程指标、方案取舍、30 秒讲法）。

## 口径边界（可选）
- 哪些工作属于其他团队或上游平台，不能写成个人主导；
- 哪些内部信息或敏感数据不对外写。

## 英文表达与术语（可选，需投英文岗时再写）
- 项目英文名、常用专业术语、核对过的英文表达。

## 待确认（有缺口时才写）
- 还没核实清楚的数字、时间、归属或证明材料。
```

## 2. 求职偏好（`experiences/preferences.md`）

只在用户提到求职方向、地点或底线条件时创建，不提前建空文件。

```yaml
---
type: career-preferences
updated_at: 2026-12-04
---
```

正文用自然列表记录用户明确说过的事实，例如：
- **目标方向**：想找哪些岗位类型、不考虑哪些方向
- **地点与办公方式**：目标城市/园区、是否接受远程或混合办公
- **工作条件与底线**：可到岗时间、薪资预期、工作许可/签证说明（只写用户明说的）
- **简历语言**：中文、英文，或按岗位决定
