---
type: collection-home
title: Applications
cssclasses:
  - careeros-dashboard
  - collection-home
  - wide-page
  - table-100
tags:
  - career-os/application
  - career-os/index
---

> [!dashboard-eyebrow] CareerOS / APPLICATIONS

# `02` 申请首页

`COLLECTION` 材料、状态与投递记录

> [!dashboard-routes|compact route-applications]
> [[Home|`00` 首页]]
>
> [[jobs/Jobs|`01` 职位首页]]
>
> [[applications/Applications|`02` 申请首页]]
>
> [[experiences/Experiences|`03` 经历首页]]
>
> [[companies/Companies|`04` 公司首页]]

> [!dashboard-summary]
> Application 是围绕一个职位建立的申请过程。每个明细文件夹保存该职位的
> Match Assessment、定制 Resume、可选 Cover Letter、导出文件和状态记录。

> [!dashboard-policy] 状态边界
> `ready` 只表示用户已经检查本地材料；只有用户明确写入 `applied`，才表示实际投递。
> `alert-only` 职位不能生成最终申请材料。

> [!dashboard-section|step-01] 可准备申请
> ```dataview
> TABLE WITHOUT ID
>   link(file.path, title) AS "职位",
>   company AS "公司",
>   location AS "地点",
>   recommendation AS "建议",
>   evidence_level AS "证据"
> FROM "jobs/todo"
> WHERE type = "job-posting"
>   AND evidence_level != "alert-only"
>   AND decision_status != "skipped"
>   AND decision_status != "expired"
> SORT recommendation ASC, discovered_at DESC
> ```
>
> 1. 打开职位并确认 Job Note 内已有完整 `JD Snapshot`。
> 2. 要求 Codex“为当前职位准备申请”。
> 3. 检查 Match Assessment 与 Resume。
> 4. 使用 Obsidian 桌面端原生“导出为 PDF”，人工检查后再更新状态。

> [!dashboard-section|step-02] 申请明细
> ![[applications/Applications.base#申请中]]

> [!dashboard-section|step-03] 全部申请
> ![[applications/Applications.base#All]]
