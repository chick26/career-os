# CareerOS

CareerOS 管理从发现职位机会到完成申请和复盘的个人求职过程。职位线索和完整职位
不是两个业务实体，而是同一条 Job Posting 在不同证据等级下的状态。

## Language

**Job Alert**:
招聘平台或公司发送的通知，一封通知可以包含一个或多个职位线索。
_Avoid_: Job, JD

**Job Posting**:
具有最低可识别信息和稳定身份的职位记录；它可以从 `alert-only` 开始，并在取得
完整职位页后原地升级为 `jd-snapshot` 或 `page-reverified`。
_Avoid_: Job Lead, Email

**Active Job**:
仍需要补全、判断、准备申请或跟进的 Job Posting。
_Avoid_: Record, Snapshot, Brief

**Archived Job**:
已经明确不再需要当前行动的 Job Posting；归档不等于投递、拒绝或关闭 Application。
_Avoid_: Deleted Job, Applied Job

**Needs Review View**:
对信息不完整、页面不可读或需要人工判断的 Job Posting 进行过滤后形成的视图，
不是独立业务实体，也不拥有第二份职位记录。
_Avoid_: Needs Review Record, Review Queue Entity

**User Workflow**:
用户为得到一个业务结果而主动进入的完整流程。CareerOS 只保留 `收录职位` 和
`准备申请` 两个 User Workflow；定时触发、直接编辑属性和维护经历不另算工作流。
_Avoid_: Button, Scheduled Task, Property Edit

**JD Snapshot**:
在特定时间保存的完整职位描述证据，用于筛选、材料定制和后续审计。
_Avoid_: Live JD, Email Summary

**Job Property**:
Job Posting 上用于过滤、排序和状态管理的规范化事实，例如时间、类型、地点和
decision status；它是对应信息的唯一事实来源。
_Avoid_: Job Tag, Display Label

**Job Tag**:
从 Job Property 自动派生或由用户补充的浏览分类；它不能承载可变状态，也不能成为
时间、类型或地点的第二事实来源。
_Avoid_: Job Property, Status

**Experience Library**:
求职者持续维护的职业经历集合，由 Employment Record、Project Experience 和
Background Profile 组成。
_Avoid_: Career Profile, Evidence Database

**Employment Record**:
一段任职关系的时间线记录，描述公司、职位、期间和职责主题，并关联该阶段的
Project Experience。
_Avoid_: Project Experience, Resume

**Project Experience**:
对一个完整项目、专项或持续性工作主题的丰富叙事，可以逐步补充背景、本人角色、
行动、成果、荣誉和量化信息；一条职责或成果 bullet 不是 Project Experience。
_Avoid_: Evidence Block, Resume Bullet, Experience Fragment

**Background Profile**:
不属于具体项目的稳定个人背景资料，包括教育、证书、荣誉、语言和其他基础信息。
_Avoid_: Career Profile, Project Experience

**Experience Tag**:
附加在 Project Experience 上、用于人工浏览和筛选的宽松分类；它不是 Agent
理解经历或匹配 JD 的规则契约。
_Avoid_: Matching Rule, Skill Ontology

**Source Experience**:
某次 Assessment 或 Resume 实际引用的 Experience Library 笔记。它用于回看来源和
版本失效判断，不是逐句事实证明，也不要求用户维护原子 Claim。
_Avoid_: Evidence Database, Matching Rule

**Resume Draft**:
Agent 根据具体 JD 对相关 Project Experience 进行选择、理解、改写和组合后形成的
可编辑简历内容。
_Avoid_: Master Resume, Evidence Report

**Resume Output**:
Resume Draft 应用指定样式后得到的 Markdown 或 PDF 交付文件。
_Avoid_: Project Experience, Template

**Match Assessment**:
基于某个 JD Snapshot 和当时 Experience Library 生成的匹配判断。
_Avoid_: Fit, Score

**Weekly Ingestion Brief**:
某一周采集周期内新增职位、重复项、待复核项和优先候选的汇总。
_Avoid_: Job List, Inbox

**Application**:
围绕一个 Job Posting 建立的申请过程记录，可以从 `preparing` 和 `ready`
开始；只有 `applied` 及后续状态证明用户已确认实际提交。
_Avoid_: Job Posting, Draft

**Application Pack**:
为一次 Application 准备的职位定制简历、Cover Letter 和相关附件集合。
_Avoid_: Master CV, Template
