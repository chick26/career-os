---
type: dashboard
title: CareerOS
cssclasses:
  - careeros-dashboard
  - wide-page
  - table-100
tags:
  - career-os/dashboard
---

> [!dashboard-eyebrow] CareerOS / CAREER CONTROL

# `00` CareerOS 首页

`DASHBOARD` 今日求职工作台 · `DATE` `= dateformat(date(today), "yyyy-MM-dd")` · `TZ` 香港时间

> [!dashboard-routes|compact route-home]
> [[Home|`00` 首页]]
>
> [[jobs/Jobs|`01` 职位首页]]
>
> [[applications/Applications|`02` 申请首页]]
>
> [[experiences/Experiences|`03` 经历首页]]
>
> [[companies/Companies|`04` 公司首页]]

```dataviewjs
const jobs = dv.pages('"jobs/todo"').where(p => p.type === "job-posting");
const review = jobs.where(p => p.decision_status === "review");
const apply = review.where(p => p.recommendation === "apply");
const applications = dv.pages('"applications"').where(p => p.type === "application");
const ready = applications.where(p => p.status === "ready");
const metrics = [
  { label: "待决定职位", value: review.length, tone: "cyan" },
  { label: "建议申请", value: apply.length, tone: "violet" },
  { label: "材料已就绪", value: ready.length, tone: "neutral" },
];
const strip = dv.container.createDiv({ cls: "dashboard-kpi-strip" });
for (const metric of metrics) {
  const item = strip.createDiv({ cls: `dashboard-kpi dashboard-kpi-${metric.tone}` });
  item.setAttr("aria-label", `${metric.label}：${metric.value}`);
  item.createDiv({ cls: "dashboard-kpi-value", text: String(metric.value) });
  item.createDiv({ cls: "dashboard-kpi-label", text: metric.label });
}
```

> [!dashboard-actions]
> ```meta-bind-button
> style: primary
> label: 打开 Codex 收录职位
> icon: bot
> id: careeros-collect-job
> tooltip: 打开 Codex/Claudian，对它说“收录这个职位”并提供链接，或要求同步 Gmail
> action:
>   type: command
>   command: realclaudian:open-view
> ```
>
> ```meta-bind-button
> style: default
> label: 新增项目经历
> icon: folder-kanban
> id: careeros-new-project-experience
> tooltip: 创建一个完整项目、专项或持续性工作主题
> action:
>   type: command
>   command: "templater-obsidian:create-templates/Project Experience.md"
> ```

> [!multi-column|careeros-top]
> > [!dashboard-main|dw2 step-02] [[jobs/Jobs|今天先处理]]
> > 最多先推进一个决定；完整职位仍以 Job Note 和 JD Snapshot 为准。
> >
> > ```dataview
> > TABLE WITHOUT ID
> >   link(file.path, title) AS "职位",
> >   company AS "公司",
> >   choice(recommendation = "apply", link(file.path, "建议申请"), choice(evidence_level = "alert-only", "线索待补全", "待判断")) AS "判断",
> >   choice(evidence_level = "alert-only", "补完整 JD", choice(recommendation = "apply", "准备申请", "决定去留")) AS "下一步"
> > FROM "jobs/todo"
> > WHERE type = "job-posting" AND decision_status = "review"
> > SORT recommendation ASC, discovered_at DESC
> > LIMIT 5
> > ```
> >
>
> > [!dashboard-side|dw1 step-03] [[applications/Applications|申请中的职位]]
> > `ready` 只表示材料已经准备好，不证明已经投递。
> >
> > ```dataview
> > LIST WITHOUT ID
> >   link(file.path, role) + " · " + company + " · " + choice(status = "ready", "材料就绪", choice(status = "preparing", "准备中", status))
> > FROM "applications"
> > WHERE type = "application" AND status != "rejected" AND status != "withdrawn" AND status != "closed"
> > SORT next_action_at ASC, file.mtime DESC
> > LIMIT 4
> > ```
> >

> [!multi-column|careeros-cards]
> > [!dashboard-card|step-04] [[jobs/Jobs|值得关注的新职位]]
> > ```dataview
> > TABLE WITHOUT ID
> >   link(file.path, title) AS "职位",
> >   company AS "公司",
> >   location AS "地点"
> > FROM "jobs/todo"
> > WHERE type = "job-posting" AND (recommendation = "apply" OR decision_status = "shortlisted")
> > SORT discovered_at DESC
> > LIMIT 4
> > ```
> >
>
> > [!dashboard-card|step-05] [[jobs/Jobs|地点偏好命中]]
> > ```dataviewjs
> > const hits = dv.pages('"jobs/todo"')
> >   .where(p => p.type === "job-posting")
> >   .where(p => Array.from(p.matched_location_preferences ?? []).length > 0);
> > if (hits.length) {
> >   dv.table(
> >     ["职位", "公司", "匹配偏好"],
> >     hits.map(p => [
> >       p.file.link,
> >       p.company,
> >       Array.from(p.matched_location_preferences ?? []).join(", "),
> >     ])
> >   );
> > } else {
> >   dv.paragraph("目前没有办公地点已确认匹配的职位。");
> > }
> > ```
> >

> [!dashboard-progress|step-06] [[Home.base#Application Funnel|本周申请进展]]
> ```dataviewjs
> const apps = dv.pages('"applications"').where(p => p.type === "application");
> const count = state => apps.where(p => p.status === state).length;
> dv.table(
>   ["准备中", "材料就绪", "已投递", "面试中"],
>   [[count("preparing"), count("ready"), count("applied"), count("interviewing")]]
> );
> ```
>
> ![[Home.base#Application Funnel]]

> [!dashboard-secondary|step-07]- 资料与维护
> - [[docs/getting-started|安装与首次使用]]
> - [[docs/gmail-weekly-automation|Gmail 周同步]]
> - [[docs/product-design|产品设计基线]]
> - [[docs/architecture|Prompt-native 技术架构]]
