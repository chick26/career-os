---
name: career-tailor
description: 对照 JD 和个人经历评估岗位匹配度、判断值不值得投、定制或修改中英文简历和求职信、复核经历变动影响的简历，或更新申请进度时使用。
---

# 评估匹配与定制简历

对照职位要求和用户的真实经历，给出实在的匹配判断，写出一份针对该岗位、自然得体、能直接用 Obsidian **Resume Atelier** 排版的简历。

- 写作分寸与文件约定：[写作与文件参考](references/writing-and-files.md)
- 写或改简历前先看：[Resume Atelier 排版语法](references/resume-atelier.md)

## 目录怎么找

1. 优先用用户指定的位置，再看工作区 `AGENTS.md` 或 `CLAUDE.md` 记录的求职目录。
2. 按文件名找带 `<!-- career-os-home -->` 的 `CareerOS.md`，也检查当前目录、一级子目录和 `2-Areas/Career/` 下已有的求职材料（`experiences/`、`jobs/`、`applications/`）。排除 Skill 安装目录、`CareerOS-Demo/` 和无关同名目录。复用已有位置，多个候选只问用哪一个。
3. 没有旧库时，空文件夹直接用当前目录（忽略工具配置、安装文件和演示）。已有日常笔记，首次写入前只确认一次是否放进 `Career/`。

## 先看用户想做什么

- 用户**只问“匹配吗、值不值得投”**时，对照 JD 和已有经历，在对话里说清有把握的点、缺口、1～2 个待确认问题和建议。材料不足就说明还缺什么。到此为止，不建目录、不写文件。
- 用户问**“经历改了，哪些简历要跟着改”**时，[按引用复核简历](references/writing-and-files.md#按引用复核简历)，列出受影响的未投递简历和差异，等用户选定再改。
- 用户**明确要准备申请或写简历**时，再按下面的步骤建稿。只更新进度时，仅按用户确认的事实改申请卡片。

## 准备申请前先看材料够不够

- **用户直接贴了完整 JD 想马上改简历**：不用拆成两轮，顺手按 `career-ingest` 存好职位笔记，接着评估和出简历。
- **职位只有几行摘要（`alert-only`）**：停下来提醒先补完整 JD，再定制简历。
- **还没有经历笔记**：如果用户同时给了旧简历或口述了经历，先帮他整理成经历再定制；什么都没有就提醒先用 `career-experience` 记一两条。

## 做事原则

- **只写站得住脚的事实**：只用经历库和原简历里确有依据的内容。可以按岗位重排顺序、精简压缩、换更地道的行业词，但不编造数字、不把“参与”拔高成“主导”、不补没考过的证。如果缺某个很加分的细节，在回复里提 2～3 个具体问题问用户，确认后再写进去。
- **不改写原稿和已投递的简历**，保留 `experiences/` 和 `resumes/master/` 原文。改旧稿先读同目录的 `application.md` 和简历全文。未投递的简历只做局部调整，保留用户手改措辞和 Resume Atelier 版式属性（`resume_style`、`resume_density`、`resume_layout`、`resume_sections` 等）。
- **不代为投递**：不发邮件、不点 Apply、不提交外部表单。`application.md` 里的状态由用户定——用户说材料检查好了再改 `ready`，用户说已经投完了再改 `applied` 并记上日期。

## 执行步骤

1. **读齐资料**：读职位里的完整 JD，浏览 `experiences/` 下的相关经历和 `preferences.md`（`resumes/master/` 可作措辞参考）。如果已有这个岗位的申请目录，先把旧稿读出来。
2. **写匹配评估**（`applications/app-<职位ID>/match-assessment.md`）：对照 JD 核心要求和用户的经历，直说哪几条稳、哪几条偏弱或缺失、值不值得投，不瞎编分数。
3. **写或改定制简历**（`applications/app-<职位ID>/resume-zh.md` 或 `resume-en.md`，按 JD 语言或用户要求定）：遵循 [Resume Atelier 排版语法](references/resume-atelier.md) 和 [写作与文件参考](references/writing-and-files.md)，同步记一张简短的 `application.md`。Cover Letter 默认只在 JD 要求或用户主动要时写。
4. **收尾提醒**：简短说明值不值得投、简历重点突出了什么、有没有值得补充确认的地方。需要导出 PDF 时，提醒用户在 Obsidian 用 **Resume Atelier** 打开调好分页，走原生导出 PDF 即可。
