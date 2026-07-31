---
type: collection-home
title: Jobs
cssclasses:
  - careeros-dashboard
  - collection-home
  - wide-page
  - table-100
tags:
  - career-os/job
  - career-os/index
---

> [!dashboard-eyebrow] CareerOS / JOBS

# `01` 职位首页

`COLLECTION` 线索、判断与归档

> [!dashboard-routes|compact route-jobs]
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
> 一个职位只对应一份 Job Note。邮件提醒、公开页面、完整 JD 和后续复核都更新同一份
> 记录；证据边界由 `evidence_level` 表示，完整 JD 保存在 Job Note 的 `JD Snapshot` 章节。

> [!dashboard-section|step-01] 待办职位
> ![[jobs/Jobs.base#待办]]
>
> `jobs/todo/` 只保存仍需要补全、判断、准备申请或跟进的职位。

> [!dashboard-section|step-02] 已归档职位
> ![[jobs/Jobs.base#归档]]
>
> `jobs/archive/` 保存不再需要当前行动的职位，以及历史采集简报。归档不会改变既有
> Application 的状态或冻结材料。

> [!dashboard-section|step-03 align-base] 最近采集记录
> ```dataview
> LIST WITHOUT ID link(file.path, file.name)
> FROM "jobs/archive"
> WHERE type != "job-posting"
> SORT file.name DESC
> LIMIT 5
> ```
>
> Weekly Brief 与无法建立最低职位身份的输入统一保存在 `jobs/archive/`。

> [!dashboard-policy] 证据边界
> Gmail 提醒只证明收到职位线索。没有完整 JD 时必须保持 `alert-only`，不能生成最终
> Resume、Cover Letter 或面试材料。
