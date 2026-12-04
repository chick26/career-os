---
name: career-tailor
description: 基于完整 JD 和个人经历库做岗位匹配评估、定制中英文简历与求职信、复核过时材料，或在用户确认后记录已核对的 PDF 与手动投递状态。当用户要求评估某个职位的匹配度、为特定岗位改写简历、准备申请材料、调整已有定制简历或记录导出与投递结果时触发。
---

# 评估岗位匹配并定制申请材料

对照真实 JD 和你的个人经历库，产出**不掺水、经得起面试追问**的匹配评估和定制简历，并直接适配 Obsidian 的 **Resume Atelier** 排版与原生 PDF 导出。

按实际需要的阶段读取参考：
- 申请包结构与核心字段：[申请包格式](references/application-format.md)
- 防编造与简历写作规范：[事实与写作规范](references/writing-discipline.md)
- 写或改简历前必读：[Resume Atelier 排版语法](references/resume-atelier.md)

## 1. 先找到求职目录（`CAREER_ROOT`）

1. 用户明确指定了路径，或当前工作区 `AGENTS.md` 写了求职目录 → 用该路径。
2. 当前目录或一级子目录已存在 `experiences/`、`jobs/`、`applications/` 任一文件夹 → 复用它的父目录。
3. 未找到时先和用户确认求职目录位置；不要在不确定的目录里盲写文件。

## 2. 硬门槛（不满足就先停，用人话说明原因）

- **必须先有完整 JD**：目标职位仍是 `alert-only`、缺少 `## JD Snapshot` 或缺 `jd_hash` 时，停止生成简历，直接提醒用户先用 `career-ingest` 补齐（或直接把完整 JD 贴过来）。
- **必须有已确认的经历**：只使用已确认的经历笔记（`status: confirmed`，兼容旧字段 `source_status: user-asserted | documented`）。经历库为空时，建议先用 `career-experience` 整理至少一条经历；笔记里标为 `draft`、`pending-confirmation` 或「待确认」的内容绝不能当成简历事实。
- **绝不改写原始资料**：绝不原地修改 `experiences/` 和 `resumes/master/`。
- **绝不覆盖人工改稿**：修改已有评估、简历或申请笔记前先全文读取，只做局部最小修改，完整保留用户在 Resume Atelier 里调好的版式属性。
- **绝不代替用户投递**：不发邮件、不点 Apply、不提交外部表单。`ready` 只代表本地材料用户已检查；`applied` 只能由用户明确说“我已经投完了”之后才能写。

## 3. 执行流程

### 第 1 步：读齐事实并确认 JD 没变

1. 读取目标职位笔记（完整 `JD Snapshot`、`jd_hash` 和 `canonical_url`）。
   - 如果用户准备正式投递，且链接是公开可访问的，建议先做一次只读页面复核（或提醒用户确认原页是否更新）；若页面内容已变，先在职位笔记保留旧快照再写新快照，并把已有旧材料标 `stale: true`。
2. 递归扫描并阅读 `<CAREER_ROOT>/experiences/` 下所有相关经历笔记和 `preferences.md`（不跳过任何相关项目；`sources/` 仅在核对原句出处时查阅；`<CAREER_ROOT>/resumes/master/` 仅作保留措辞参考）。
3. 如果 `<CAREER_ROOT>/applications/<app-id>/` 下已有申请材料，全文读取现有文件与哈希，准备增量更新。

### 第 2 步：写匹配评估（`match-assessment.md`）

1. 把 JD 拆成硬门槛、核心职责、加分项和机会条件（地点/语言/工作模式等）。
2. 逐项映射到具体经历笔记路径，标出 `match | partial | gap | unknown` 和简明理由——**不编造一个模糊总分**。
3. 分别判断「能力匹配度（`qualification_fit`）」和「机会匹配度（`opportunity_fit`）」，给出 `apply | review | skip` 建议，并把缺口与未知条件诚实列在「风险与待确认」。
4. 写入 `<CAREER_ROOT>/applications/<app-id>/match-assessment.md`，同时最小更新职位笔记里的 `recommendation`（以及必要时的评估链接）。

**完成条件**：每条 `match`/`partial` 都指向真实存在的经历笔记；没有忽略明显硬门槛或把未知条件当成满足。

### 第 3 步：生成或微调简历与申请包

先读 [事实与写作规范](references/writing-discipline.md) 和 [Resume Atelier 排版语法](references/resume-atelier.md)：

1. **简历语言**：按 JD 语言或用户明确要求选择中文（`resume-zh.md`）或英文（`resume-en.md`），不强行只写单一语言。
2. **严守事实边界**：
   - 围绕该岗位相关性重新排序、精简压缩、对齐行业通用术语；
   - 逐项核对数字、头衔、职责范围、因果关系和奖项，找不到原出处的删掉，或整理成 2～3 条「补充问题」交由用户确认后再加；
   - 简历里只写用户能讲深讲透的成果，绝不泄露内部审计怪话，也不插任何导航或按钮。
3. **Cover Letter**：
   - 默认仅在 JD 明确要求或用户主动提出时生成（`cover-letter-en.md` / `cover-letter-zh.md`）；
   - 解释“为什么你的经历刚好能解决这个岗位的问题”，不把整份简历复述一遍，不虚构对公司的肉麻情怀。
4. 写入或最小更新：
   - `<CAREER_ROOT>/applications/<app-id>/application.md`
   - `<CAREER_ROOT>/applications/<app-id>/match-assessment.md`
   - `<CAREER_ROOT>/applications/<app-id>/resume-<lang>.md`（以及按需的 `cover-letter-<lang>.md`）
   - 在 `source_experiences` 中准确列出本次实际引用到的经历笔记。

**完成条件**：所有生成/修改的文件均已回读；`jd_hash` 与当前职位一致；原经历与母版零改动；简历语法完全符合 Resume Atelier 规范且无导航杂质。

### 第 4 步：排版导出与状态记录（由用户主导）

- **导出 PDF（不写脚本代劳）**：生成简历后，直接告诉用户：
  1. 在 Obsidian 打开刚生成的 `resume-<lang>.md`；
  2. 用 **Resume Atelier** 选主题、调整栏目顺序，略微超出单页时可用「收紧至一页」；
  3. 点「导出 PDF」通过 Obsidian 原生对话框保存到该申请目录的 `exports/`，自己检查分页、文字可选中与链接可点击。
- **记录材料已核对（`status: ready`）**：仅在用户明确说已导出并检查完 PDF、要求记录时，确认该 PDF 真实存在于 `exports/`，计算 Markdown 与 PDF 的 SHA-256，最小更新 `application.md` 并回读。
- **记录已投递（`status: applied`）**：仅在用户明确说已在外部完成提交后，最小更新 `status: applied` 和 `applied_at` 日期并回读。

## 4. 汇报风格

用简洁自然的人话告诉用户：
1. **值不值得投**：核心匹配点、主要短板和一两句坦诚建议；
2. **改了哪些重点**：这份简历相对你的通用底稿重点突出了哪几段；
3. **如果有值得补的加分项**：列出 2～3 个具体的确认问题（没确认前先不写进简历）；
4. **下一步**：引导用 Resume Atelier 打开排版并导出 PDF。
