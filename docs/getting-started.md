---
type: guide
status: active
tags:
  - career-os/guide
---

# 安装与首次使用

CareerOS Public 是一个可直接作为 Obsidian Vault 打开的 Starter。它不需要 Python、
Node.js、数据库或初始化脚本；业务记录由 Codex 直接维护为 Markdown。

## 1. 打开 Vault

```bash
git clone https://github.com/chick26/career-os.git
cd career-os
```

在 Obsidian 桌面端选择 “Open folder as vault”，打开仓库根目录，并启用内置 Bases。
仓库不会提交插件二进制或机器本地 workspace，首次打开时需要自行安装社区插件。

完整工作台建议启用：

1. Dataview 与 Bases Chart Views：列表、计数和图表；
2. Meta Bind 与 RealClaudian：从 Home 打开仓库内 Agent 对话；
3. Templater：从 Home 创建 Project Experience。

Minimal、Minimal Theme Settings、Style Settings 和 Notebook Navigator 只影响外观与侧栏，
不改变业务事实。

## 2. 启用样式

在 “Settings → Appearance → CSS snippets” 启用：

- `careeros-dashboard`
- `careeros-lapis-cv`

Resume 样式自带系统字体 fallback。若需要 LapisCV 的完整字体与图标，可从
[LapisCV Release](https://github.com/BingyanStudio/LapisCV/releases/latest) 下载对应字体
snippet，放入 `.obsidian/snippets/` 后手动启用。大型字体文件默认被 Git 忽略。

## 3. 初始化个人资料

公开仓库只提交领域首页、Bases、空目录和说明，不包含任何真实职位、公司、经历、申请、
邮箱内容或简历。可以直接让 Codex 完成首次初始化：

```text
请阅读 AGENTS.md、CONTEXT.md 和 docs/getting-started.md，
帮我初始化 CareerOS 的求职偏好、Master Resume 入口和第一条 Project Experience。
所有个人资料只保存在本地，不要修改公开 Starter 的结构文件。
```

至少先维护：

- `profile/preferences.md`：目标地点、职位方向和公司关注；
- `resumes/master/`：未经职位定制的原始简历；
- `experiences/`：任职、项目和背景事实。

## 4. 收录第一个职位

在 Home 点击“打开 Codex 收录职位”，或在当前仓库中直接告诉 Codex：

```text
使用 $careeros-ingest 收录这个职位：<公开职位 URL>
```

Agent 会根据页面实际状态选择直接读取、`curl` 或本地浏览器，并在写入前搜索明确职位
ID、canonical URL 和来源引用。无法取得完整 JD 时必须保持 `alert-only`；这类职位不能
生成最终 Resume、Cover Letter 或面试材料。

完成后应回读 `jobs/todo/` 或 `jobs/archive/` 中的实际 Job Note，而不是只相信工具返回。

## 5. 配置 Gmail 周同步

1. 在 Gmail 建立专用标签 `CareerOS/JobAlerts`；
2. 为 Codex 连接 Gmail，并保持邮箱访问只读；
3. 按 [[docs/gmail-weekly-automation]] 完整手动运行一次；
4. 回读本轮 Job 与 Weekly Brief；
5. 只有手动验证通过后，才自行创建或启用 Scheduled Task。

共享仓库不包含 OAuth token、Cookie、完整邮箱导出或任何邮箱验证状态。

## 6. 准备申请与导出 PDF

只有 Job Note 已保存完整 `JD Snapshot` 和 `jd_hash` 时，才要求 Codex：

```text
使用 $careeros-prepare-application 为当前职位准备申请。
```

检查 Match Assessment 和 Resume 后，在 Obsidian 桌面端执行原生“导出为 PDF”。CareerOS
不包含 PDF 导出脚本。`ready` 只表示本地材料已由用户检查；`applied` 只能由用户在实际
投递后明确写入。
