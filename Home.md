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

# `01` 今日求职工作台

职位、经历与申请都保存在本地 Markdown 中。`ready` 只表示材料已经准备好，不证明已经投递。

> [!dashboard-actions]
> ```meta-bind-button
> style: primary
> label: 收录职位
> icon: inbox
> id: careeros-collect-job
> tooltip: 输入一个职位链接并收录到 CareerOS
> action:
>   type: command
>   command: obsidian-shellcommands:shell-command-careeros-collect-job
> ```
>
> ```meta-bind-button
> style: default
> label: 选择申请职位
> icon: file-check-2
> id: careeros-prepare-application
> tooltip: 进入可准备职位清单
> action:
>   type: open
>   link: "[[Prepare Application]]"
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
> > [!dashboard-main|dw2 step-02] 今天先处理
> > 最多先推进一个决定；完整职位仍以 Job Note 和 JD Snapshot 为准。
> >
> > ![[bases/Jobs.base#今日处理]]
>
> > [!dashboard-side|dw1 step-03] 申请中的职位
> > `ready` 只表示材料已经准备好，不证明已经投递。
> >
> > ![[bases/Applications.base#申请中]]

> [!multi-column|careeros-cards]
> > [!dashboard-card|step-04] 值得关注的新职位
> >
> > ![[bases/Jobs.base#值得关注]]
>
> > [!dashboard-card|step-05] 待人工复核
> >
> > ![[bases/Ingestion Review.base#Needs review]]

> [!dashboard-progress|step-06] 全部申请
>
> ![[bases/Applications.base#All]]

> [!dashboard-secondary|step-07]- 资料与维护
> - [[bases/Experiences.base#Project Experience Library|项目经历库]]
> - [[bases/Experiences.base#Employment Timeline|任职时间线]]
> - [[bases/Experiences.base#Background Profile|教育、证书与荣誉]]
> - [[experiences/projects/README|如何维护项目经历]]
> - [[profile/preferences|求职偏好]]
> - [[resumes/master/README|Master Resume]]
> - [[bases/Companies.base#Strategic Companies|目标公司]]
> - [[bases/Location Watches.base#Active Watches|地点关注]]
> - [[automations/gmail-weekly-task|Gmail 自动收录]]
> - [[docs/getting-started|安装与首次使用]]
