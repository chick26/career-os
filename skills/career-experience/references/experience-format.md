# 经历笔记与偏好格式

尽量简单，给人看为主。

## 经历笔记

这里保存可复用的事实、个人分工和待核对项，各岗位的侧重写法留在对应的定制简历里。没有 `sources` 也可能是本人已确认的口述，有原稿链接也要逐项核实哪些内容可以写进简历。

位置：`<CAREER_ROOT>/experiences/<好懂的文件名>.md`（原本有 `projects/`、`employment/` 之类分层就顺着放）。

```yaml
---
type: experience
kind: project          # project | role | background
title: 校园活动报名工具
organization: 某某大学学生会
period: 2025-03 – 2025-06
sources:               # 有原稿时再写（在子目录里按库内相对路径写），纯口述可省
  - "[[experiences/sources/旧简历]]"
---
```

> 读取旧笔记时，照样兼容 `project-experience`、`employment-record`、`background-profile`、`source_refs` 和 `source_status` 等历史字段，不用重写旧文件。

正文只写有真实内容的段落，常见结构：
- **背景与做了什么**：主要负责哪块、怎么做的、用了什么工具。
- **结果与数据**：明确的产出或规模（估算数由用户决定写模糊口径还是先标待核对）。
- **分工或边界**（需要时再写）：哪些算团队或平台工作，哪些不适合写进简历，或留作面试口头补充的细节。
- **英文表达**（投英文岗时再写）：项目英文名与常用术语。
- **待核对**（有缺口时再写）：暂时记不清的数字、时间或细节。

## 求职偏好（`experiences/preferences.md`）

只在用户提到目标岗位、城市、远程/线下、语言、可到岗时间或底线条件时再建，用普通列表记清楚就行，没提的不写。
